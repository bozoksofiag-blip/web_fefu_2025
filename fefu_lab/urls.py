from django.urls import path
from . import views

# Маршруты приложения fefu_lab
urlpatterns = [
    # Существующие маршруты из первой лабораторной
    path('', views.home_page, name='home'),
    path('about/', views.about, name='about'),
    path('student/<int:student_id>/', views.student_profile, name='student_profile'),
    path('course/<slug:course_slug>/', views.CourseView.as_view(), name='course_detail'),
    
    # НОВЫЕ маршруты для форм (лабораторная №2)
    path('feedback/', views.feedback_view, name='feedback'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('success/', views.success_view, name='success'),
]

# Кастомный обработчик для ошибки 404
handler404 = views.custom_404