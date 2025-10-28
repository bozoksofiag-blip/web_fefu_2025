from django.urls import path
from . import views

# Маршруты приложения fefu_lab
urlpatterns = [
    # Существующие маршруты из первой лабораторной
    path('', views.home_page, name='home'),
    path('about/', views.about, name='about'),
    
    # НОВЫЕ маршруты для работы с БД
    path('students/', views.student_list, name='student_list'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('courses/', views.course_list, name='course_list'),
    path('courses/<slug:slug>/', views.CourseDetailView.as_view(), name='course_detail'),
    
    # Маршруты для форм
    path('feedback/', views.feedback_view, name='feedback'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('success/', views.success_view, name='success'),
]

# Кастомный обработчик для ошибки 404
handler404 = views.custom_404