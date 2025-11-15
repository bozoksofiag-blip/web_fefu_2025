from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Существующие маршруты из предыдущих лаб
    path('', views.home_page, name='home_page'),
    path('about/', views.about_page, name='about_page'),
    path('student/<int:pk>/', views.student_detail, name='student_detail'),
    path('course/<slug:slug>/', views.course_detail, name='course_detail'),
    path('feedback/', views.feedback_view, name='feedback'),

    # Новые маршруты аутентификации
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),

    # Личные кабинеты
    path('dashboard/student/', views.student_dashboard, name='student_dashboard'),
    path('dashboard/teacher/', views.teacher_dashboard, name='teacher_dashboard'),
    path('dashboard/admin/', views.admin_dashboard, name='admin_dashboard'),
]

# Для обслуживания медиафайлов в режиме разработки
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)