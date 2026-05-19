from rest_framework import permissions

class IsAdminOrTeacher(permissions.BasePermission):
    """
    Адмін може все. Вчитель може бачити/редагувати лише своє.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.user.role == 'ADMIN':
            return True
        
        if hasattr(obj, 'teacher'):
            return obj.teacher == request.user
        
        return False