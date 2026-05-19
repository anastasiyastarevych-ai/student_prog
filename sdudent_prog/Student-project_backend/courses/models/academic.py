from django.db import models
from django.conf import settings
from django.utils import timezone
from .infrastructure import Subject, Branch

class StudentGroup(models.Model):
    name = models.CharField(max_length=150)
    
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, null=True, blank=True)
    
    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.PROTECT, 
        null=True, 
        blank=True,
        related_name='teaching_groups'
    )
    status = models.CharField(max_length=50, default='active')

    def __str__(self):
        return self.name

class Lesson(models.Model):
    LESSON_TYPES = (('individual', 'Індивідуальний'), ('group', 'Груповий'))
    
    type = models.CharField(max_length=20, choices=LESSON_TYPES, default='group')
    
    group = models.ForeignKey(StudentGroup, on_delete=models.CASCADE, related_name='lessons', null=True, blank=True)
    teacher = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    
    start_time = models.DateTimeField(default=timezone.now, verbose_name="Початок")
    end_time = models.DateTimeField(default=timezone.now, verbose_name="Кінець")

    status = models.CharField(max_length=50, default='scheduled')

    def __str__(self):
        return f"{self.type} - {self.start_time.strftime('%d.%m %H:%M')}"

    @staticmethod
    def has_conflict(teacher, start, end, exclude_id=None):
        if not teacher: 
            return False
        conflicts = Lesson.objects.filter(
            teacher=teacher,
            start_time__lt=end,
            end_time__gt=start
        )
        if exclude_id:
            conflicts = conflicts.exclude(id=exclude_id)
        return conflicts.exists()
    
