from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from .permissions import IsAdminOrTeacher
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import (
    Branch, Subject, Student, StudentGroup, 
    Lesson, Attendance, SubscriptionPlan, StudentSubscription
)
from .serializers import (
    BranchSerializer, SubjectSerializer, StudentSerializer, 
    StudentGroupSerializer, LessonSerializer, AttendanceSerializer,
    SubscriptionPlanSerializer, StudentSubscriptionSerializer
)


class BranchViewSet(viewsets.ModelViewSet):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer
    permission_classes = [IsAdminOrTeacher]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['city', 'status']
    search_fields = ['name', 'address']

    @action(detail=False, methods=['get'] )
    def summary(self, request, pk=None):
        """
        Цей ендпоінт повертає коротку статистику по конкретній філії:
        кількість вчителів та кількість предметів.
        """
        branch = self.get_object() 
        teachers_count = branch.studentgroup_set.values('teacher').distinct().count()
        subjects_count = branch.subject_set.count()

        return Response({
            'назва_філії': branch.name,
            'кількість_вчителів': teachers_count,
            'кількість_предметів': subjects_count,
            'повідомлення': 'Звіт сформовано успішно!'
        })

class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes = [IsAdminOrTeacher]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['branch', 'status']
    search_fields = ['name']


class StudentGroupViewSet(viewsets.ModelViewSet):
    serializer_class = StudentGroupSerializer
    permission_classes = [IsAdminOrTeacher]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['subject', 'teacher', 'status']
    search_fields = ['name']

    def get_queryset(self):
        user = self.request.user
        if user.role == 'ADMIN':
            return StudentGroup.objects.all()
        return StudentGroup.objects.filter(teacher=user)

class LessonViewSet(viewsets.ModelViewSet):
    serializer_class = LessonSerializer
    permission_classes = [IsAdminOrTeacher]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['teacher', 'start_time', 'group', 'status']
    search_fields = ['group__name']

    def get_queryset(self):
        user = self.request.user
        if user.role == 'ADMIN':
            return Lesson.objects.all()
        return Lesson.objects.filter(teacher=user)


class StudentViewSet(viewsets.ModelViewSet):
    serializer_class = StudentSerializer
    permission_classes = [IsAdminOrTeacher]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['branch', 'status']
    search_fields = ['last_name', 'first_name', 'phone']

    def get_queryset(self):
        user = self.request.user
        if user.role == 'ADMIN':
            return Student.objects.all()
        return Student.objects.filter(groups__teacher=user).distinct()

class AttendanceViewSet(viewsets.ModelViewSet):
    serializer_class = AttendanceSerializer
    permission_classes = [IsAdminOrTeacher]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['lesson', 'student', 'status']

    def get_queryset(self):
        user = self.request.user
        if user.role == 'ADMIN':
            return Attendance.objects.all()
        return Attendance.objects.filter(lesson__teacher=user)


class SubscriptionPlanViewSet(viewsets.ModelViewSet):
    queryset = SubscriptionPlan.objects.all()
    serializer_class = SubscriptionPlanSerializer
    permission_classes = [IsAdminOrTeacher]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['branch']

class StudentSubscriptionViewSet(viewsets.ModelViewSet):
    serializer_class = StudentSubscriptionSerializer
    permission_classes = [IsAdminOrTeacher]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['student', 'plan', 'status']

    def get_queryset(self):
        user = self.request.user
        if user.role == 'ADMIN':
            return StudentSubscription.objects.all()
        return StudentSubscription.objects.filter(student__groups__teacher=user).distinct()