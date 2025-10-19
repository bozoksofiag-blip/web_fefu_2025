from django.shortcuts import render
from django.http import HttpResponse
from django.views import View

# Function-Based Views
def home(request):
    return HttpResponse("<h1>Главная страница</h1><p>Добро пожаловать в FEFU Lab!</p>")

def about(request):
    return HttpResponse("<h1>О нас</h1><p>Это учебный проект по веб-технологиям.</p>")

def student_info(request, student_id):
    return HttpResponse(f"<h1>Информация о студенте</h1><p>ID студента: {student_id}</p>")

# Class-Based View
class CourseView(View):
    def get(self, request, course_slug):
        courses = {
            'web-development': 'Веб-разработка',
            'python': 'Программирование на Python', 
            'databases': 'Базы данных',
            'algorithms': 'Алгоритмы и структуры данных'
        }
        
        course_name = courses.get(course_slug, 'Неизвестный курс')
        return HttpResponse(f"<h1>Информация о курсе</h1><p>Курс: {course_name} (slug: {course_slug})</p>")
