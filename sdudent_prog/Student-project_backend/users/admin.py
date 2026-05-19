from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

class CustomUserAdmin(UserAdmin):
    model = User
    
    list_display = ('email', 'first_name', 'last_name', 'role', 'is_staff')
    
    list_filter = ('role', 'is_staff', 'is_active')
    
    search_fields = ('email', 'first_name', 'last_name')
    
    ordering = ('email',)

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Персональна інформація', {'fields': ('first_name', 'last_name', 'role')}),
        ('Права доступу', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Важливі дати', {'fields': ('last_login', 'date_joined')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password', 'first_name', 'last_name', 'role', 'is_staff', 'is_active'),
        }),
    )

admin.site.unregister(User) if admin.site.is_registered(User) else None
admin.site.register(User, CustomUserAdmin)