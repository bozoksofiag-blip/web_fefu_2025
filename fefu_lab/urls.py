from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('student/<int:student_id>/', views.student_info, name='student_info'),
    path('course/<slug:course_slug>/', views.CourseView.as_view(), name='course_info'),
]