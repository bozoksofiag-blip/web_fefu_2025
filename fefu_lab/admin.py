from django.contrib import admin
from .models import Student, Instructor, Course, Enrollment

# Русские заголовки для всей админки
admin.site.site_header = "Администрирование FEFU Лаб"
admin.site.site_title = "FEFU Лаб" 
admin.site.index_title = "Панель управления"

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['last_name', 'first_name', 'email', 'faculty_display', 'is_active', 'created_at_display']
    list_filter = ['is_active', 'faculty', 'created_at']
    search_fields = ['first_name', 'last_name', 'email']
    list_editable = ['is_active']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = [
        ('Основная информация', {
            'fields': ['first_name', 'last_name', 'email', 'birth_date']
        }),
        ('Учебная информация', {
            'fields': ['faculty', 'is_active']
        }),
        ('Системная информация', {
            'fields': ['created_at', 'updated_at'],
            'classes': ['collapse']
        }),
    ]

@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ['last_name', 'first_name', 'email', 'specialization', 'is_active']
    list_filter = ['is_active', 'specialization']
    search_fields = ['first_name', 'last_name', 'email', 'specialization']
    list_editable = ['is_active']

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'instructor_display', 'level_display', 'duration_display', 'price_display', 'is_active', 'created_at_display']
    list_filter = ['is_active', 'level', 'instructor', 'created_at']
    search_fields = ['title', 'description']
    list_editable = ['is_active']
    prepopulated_fields = {'slug': ['title']}
    readonly_fields = ['created_at', 'updated_at']

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    # ИСПРАВЛЕНИЕ: добавляем 'status' в list_display чтобы можно было редактировать
    list_display = ['student_display', 'course_display', 'status', 'enrolled_at_display', 'completed_at_display']
    list_filter = ['status', 'enrolled_at', 'course']
    search_fields = ['student__first_name', 'student__last_name', 'course__title']
    list_editable = ['status']  # Теперь status есть в list_display
    readonly_fields = ['enrolled_at']