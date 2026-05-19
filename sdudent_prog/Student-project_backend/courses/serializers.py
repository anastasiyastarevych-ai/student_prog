from rest_framework import serializers
from .models import (
    Branch, Subject, Student, StudentGroup, 
    Lesson, Attendance, SubscriptionPlan, StudentSubscription
)

class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = '__all__'

class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class StudentGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentGroup
        fields = '__all__'

class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = '__all__'

    def validate(self, data):
        teacher = data.get('teacher')
        start = data.get('start_time')
        end = data.get('end_time')
        instance_id = self.instance.id if self.instance else None

        if Lesson.has_conflict(teacher, start, end, exclude_id=instance_id):
            raise serializers.ValidationError({
                "conflict": "У цього вчителя вже є заняття в цей проміжок часу! (Conflict Rule)"
            })
        
        if start >= end:
            raise serializers.ValidationError({"time": "Час початку не може бути пізнішим за час закінчення."})
            
        return data

class AttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = '__all__'

class SubscriptionPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubscriptionPlan
        fields = '__all__'

class StudentSubscriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentSubscription
        fields = '__all__'