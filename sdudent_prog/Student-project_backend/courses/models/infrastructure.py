from django.db import models

class Branch(models.Model):
    name = models.CharField(max_length=150, verbose_name="Назва філії")
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    status = models.CharField(max_length=50, default='active') 

    def __str__(self):
        return self.name

class Subject(models.Model):
    name = models.CharField(max_length=150)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='subjects')
    status = models.CharField(max_length=50, default='active')

    def __str__(self):
        return f"{self.name} ({self.branch.name})"