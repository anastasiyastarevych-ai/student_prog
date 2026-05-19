from django import forms

from courses.models.academic import StudentGroup
from courses.models.infrastructure import Branch, Subject
from courses.models.students import Student
from users.models import User


class BranchForm(forms.ModelForm):
    class Meta:
        model = Branch
        fields = ['name', 'address', 'city', 'status']


class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['name', 'branch', 'status']


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'phone', 'branch', 'groups', 'status']
        widgets = {
            'groups': forms.CheckboxSelectMultiple,
        }


class StudentGroupForm(forms.ModelForm):
    teacher = forms.ModelChoiceField(
        queryset=User.objects.filter(role='TEACHER'),
        required=False,
    )

    class Meta:
        model = StudentGroup
        fields = ['name', 'branch', 'subject', 'teacher', 'status']
