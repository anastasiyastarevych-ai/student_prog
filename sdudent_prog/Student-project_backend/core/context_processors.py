def user_role_context(request):
    user = request.user
    is_admin = False
    is_teacher = False
    role = None

    if user.is_authenticated:
        role = getattr(user, 'role', None)
        is_admin = role == 'ADMIN'
        is_teacher = role == 'TEACHER'

    return {
        'user_role': role,
        'is_admin': is_admin,
        'is_teacher': is_teacher,
    }
