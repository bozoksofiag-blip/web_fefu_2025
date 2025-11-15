from django.contrib import admin
from django.urls import path, include
from fefu_lab import views  # ИМПОРТИРУЕМ ПРЕДСТАВЛЕНИЯ

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Включаем маршруты приложения
    path('', include('fefu_lab.urls')),
    
    # Дублируем проблемные маршруты напрямую (на всякий случай)
    path('courses/', views.course_list, name='course_list_direct'),
    path('students/', views.student_list, name='student_list_direct'),
]