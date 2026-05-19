from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect, render
from django.urls import reverse

from courses.models.academic import StudentGroup
from courses.models.infrastructure import Branch, Subject
from courses.models.students import Student
from users.models import User
from .forms import BranchForm, StudentForm, StudentGroupForm, SubjectForm


def login_view(request):
    if request.user.is_authenticated:
        return redirect('core:dashboard')

    next_url = request.POST.get('next') or request.GET.get('next')
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            return redirect(next_url or 'core:dashboard')
        messages.error(request, 'Неправильний email або пароль')

    return render(request, 'registration/login.html', {'next': next_url})


def logout_view(request):
    logout(request)
    return redirect('core:login')


@login_required
def dashboard(request):
    return render(request, 'core/dashboard.html')


@login_required
def branch_list(request):
    branches = Branch.objects.all()
    return render(request, 'core/branch_list.html', {'branches': branches})


@login_required
def branch_create(request):
    if not request.user.has_perm('courses.add_branch'):
        raise PermissionDenied

    form = BranchForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('core:branch_list')

    return render(request, 'core/object_form.html', {
        'form': form,
        'title': 'Додати філію',
        'cancel_url': reverse('core:branch_list'),
    })


@login_required
def subject_list(request):
    subjects = Subject.objects.select_related('branch').all()
    return render(request, 'core/subject_list.html', {'subjects': subjects})


@login_required
def subject_create(request):
    if not request.user.has_perm('courses.add_subject'):
        raise PermissionDenied

    form = SubjectForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('core:subject_list')

    return render(request, 'core/object_form.html', {
        'form': form,
        'title': 'Додати предмет',
        'cancel_url': reverse('core:subject_list'),
    })


@login_required
def student_list(request):
    students = Student.objects.prefetch_related('groups').all()
    return render(request, 'core/student_list.html', {'students': students})


@login_required
def student_create(request):
    if not request.user.has_perm('courses.add_student'):
        raise PermissionDenied

    form = StudentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        student = form.save()
        form.save_m2m()
        return redirect('core:student_list')

    return render(request, 'core/object_form.html', {
        'form': form,
        'title': 'Додати учня',
        'cancel_url': reverse('core:student_list'),
    })


@login_required
def group_list(request):
    groups = StudentGroup.objects.select_related('branch', 'subject', 'teacher').all()
    return render(request, 'core/group_list.html', {'groups': groups})


@login_required
def group_create(request):
    if not request.user.has_perm('courses.add_studentgroup'):
        raise PermissionDenied

    form = StudentGroupForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('core:group_list')

    return render(request, 'core/object_form.html', {
        'form': form,
        'title': 'Додати групу',
        'cancel_url': reverse('core:group_list'),
    })
