from django.db import models
from .infrastructure import Branch, Subject
from .students import Student

class SubscriptionPlan(models.Model):
    name = models.CharField(max_length=150)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    total_lessons = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

class StudentSubscription(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE) 
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, null=True, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    lessons_left = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=50, default='active')