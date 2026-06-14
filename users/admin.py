from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import Group
from .models import CustomUser
from django.contrib.admin.forms import AdminAuthenticationForm
from django import forms

try:
    admin.site.unregister(Group)
except admin.sites.NotRegistered:
    pass

class UsernameAdminAuthenticationForm(AdminAuthenticationForm):
    username = forms.CharField(
        label="Username",
    )

admin.site.login_form = UsernameAdminAuthenticationForm

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = (
        'id',
        'username',
        'email',
        'phone',
        'is_active',
        'is_staff',
    )

    list_filter = (
        'is_active',
        'is_staff',
        'fitness_level',
        'gender',
    )

    search_fields = (
        'username',
        'email',
        'phone',
    )

    fieldsets = (
        ('Login Details', {
            'fields': ('username', 'password')
        }),
        ('Personal Info', {
            'fields': (
                'email',
                'phone',
                'profile_picture',
                'age',
                'gender',
                'height',
                'weight',
                'fitness_level',
                'daily_goal',
                'fcm_token',
            )
        }),
        ('Permissions', {
            'fields': (
                'is_active',
                'is_staff',
                'is_superuser',
                'groups',
                'user_permissions',
            )
        }),
        ('Important Dates', {
            'fields': ('last_login', 'date_joined')
        }),
    )

    add_fieldsets = (
        ('Create User', {
            'classes': ('wide',),
            'fields': (
                'username',
                'email',
                'phone',
                'password1',
                'password2',
                'is_active',
                'is_staff',
            ),
        }),
    )