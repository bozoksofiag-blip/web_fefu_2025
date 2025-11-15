from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['last_name', 'first_name', 'email', 'user', 'role', 'faculty', 'is_active']
    list_filter = ['is_active', 'faculty', 'role', 'created_at']
    search_fields = ['first_name', 'last_name', 'email', 'user__username']
    list_editable = ['is_active', 'role']
    readonly_fields = ['created_at', 'updated_at']

    def last_name(self, obj):
        return obj.user.last_name
    
    def first_name(self, obj):
        return obj.user.first_name
    
    def email(self, obj):
        return obj.user.email