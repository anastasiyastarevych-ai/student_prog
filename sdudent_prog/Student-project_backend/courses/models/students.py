from django.db import models
from .infrastructure import Branch
from .academic import Lesson, StudentGroup

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=30, null=True, blank=True)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    
    groups = models.ManyToManyField(StudentGroup, related_name='students')
    status = models.CharField(max_length=50, default='active')

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
class Attendance(models.Model):
    ATTENDANCE_STATUS = (('present', 'Присутній'), ('absent', 'Відсутній'))
    
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='attendance')
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=ATTENDANCE_STATUS, default='present')    
    notes = models.TextField(null=True, blank=True) 

    class Meta:
        unique_together = ('lesson', 'student')