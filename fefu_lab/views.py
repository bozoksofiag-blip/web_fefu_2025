from django.http import HttpResponse, Http404
from django.shortcuts import render, redirect
from django.views import View
from .forms import FeedbackForm, RegistrationForm, LoginForm
from django.core.exceptions import ValidationError
import re

# Данные для студентов и курсов (вместо базы данных)
STUDENTS_DATA = {
    1: {
        'info': 'Иван Петров',
        'faculty': 'Кибербезопасность',
        'status': 'Активный',
        'year': 3
    },
    2: {
        'info': 'Мария Сидорова', 
        'faculty': 'Информатика',
        'status': 'Активный',
        'year': 2
    },
    3: {
        'info': 'Алексей Козлов',
        'faculty': 'Программная инженерия', 
        'status': 'Выпускник',
        'year': 5
    }
}

COURSES_DATA = {
    'python-basics': {
        'name': 'Основы программирования на Python',
        'duration': 36,
        'description': 'Базовый курс по программированию на языке Python для начинающих.',
        'instructor': 'Доцент Петров И.С.',
        'level': 'Начальный'
    },
    'web-security': {
        'name': 'Веб-безопасность',
        'duration': 48,
        'description': 'Курс по защите веб-приложений от современных угроз.',
        'instructor': 'Профессор Сидоров А.В.',
        'level': 'Продвинутый'
    },
    'network-defense': {
        'name': 'Защита сетей',
        'duration': 42,
        'description': 'Изучение методов и технологий защиты компьютерных сетей.',
        'instructor': 'Доцент Козлова М.П.',
        'level': 'Средний'
    }
}

# Существующие пользователи (вместо базы данных)
EXISTING_USERS = {
    'admin': 'admin@fefu.ru',
    'user1': 'user1@mail.ru'
}

# Function-Based Views для существующих страниц
def home_page(request):
    """Главная страница"""
    return render(request, 'fefu_lab/home.html', {
        'title': 'Главная страница',
        'heading': 'Добро пожаловать в FEFU Lab!'
    })

def about(request):
    """Страница 'О нас'"""
    return render(request, 'fefu_lab/about.html', {
        'title': 'О нас',
        'heading': 'О нашем проекте'
    })

def student_profile(request, student_id):
    """Профиль студента"""
    if student_id in STUDENTS_DATA:
        student_data = STUDENTS_DATA[student_id]
        return render(request, 'fefu_lab/student_profile.html', {
            'title': f'Студент {student_id}',
            'heading': f'Профиль студента',
            'student_id': student_id,
            'student_info': student_data['info'],
            'faculty': student_data['faculty'],
            'status': student_data['status'],
            'year': student_data['year'],
            'students_data': STUDENTS_DATA
        })
    else:
        raise Http404("Студент с таким ID не найден")

# Class-Based View для курсов
class CourseView(View):
    """Представление для отображения информации о курсе"""
    
    def get(self, request, course_slug):
        if course_slug in COURSES_DATA:
            course_data = COURSES_DATA[course_slug]
            return render(request, 'fefu_lab/course_detail.html', {
                'title': course_data['name'],
                'heading': course_data['name'],
                'course_slug': course_slug,
                'course_name': course_data['name'],
                'duration': course_data['duration'],
                'description': course_data['description'],
                'instructor': course_data['instructor'],
                'level': course_data['level'],
                'courses_data': COURSES_DATA
            })
        else:
            raise Http404("Курс не найден")

# НОВЫЕ ПРЕДСТАВЛЕНИЯ ДЛЯ ФОРМ

def feedback_view(request):
    """Обработка формы обратной связи"""
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            return render(request, 'fefu_lab/success.html', {
                'title': 'Успешно!',
                'heading': 'Сообщение отправлено',
                'message': 'Спасибо за ваше сообщение! Мы свяжемся с вами в ближайшее время.'
            })
    else:
        form = FeedbackForm()
    
    return render(request, 'fefu_lab/feedback.html', {
        'title': 'Обратная связь',
        'heading': 'Обратная связь',
        'form': form
    })

def register_view(request):
    """Обработка формы регистрации"""
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            # В реальном приложении здесь была бы сохранение в БД
            return render(request, 'fefu_lab/success.html', {
                'title': 'Успешно!',
                'heading': 'Регистрация завершена',
                'message': 'Поздравляем! Вы успешно зарегистрировались в системе.'
            })
    else:
        form = RegistrationForm()
    
    return render(request, 'fefu_lab/register.html', {
        'title': 'Регистрация',
        'heading': 'Регистрация нового пользователя',
        'form': form
    })

def login_view(request):
    """Обработка формы входа в систему"""
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            return render(request, 'fefu_lab/success.html', {
                'title': 'Успешно!',
                'heading': 'Вход выполнен',
                'message': 'Вход выполнен успешно! Добро пожаловать в систему.'
            })
    else:
        form = LoginForm()
    
    return render(request, 'fefu_lab/login.html', {
        'title': 'Вход в систему',
        'heading': 'Вход в систему',
        'form': form
    })

def success_view(request):
    """Страница успешного выполнения действия"""
    return render(request, 'fefu_lab/success.html', {
        'title': 'Успешно',
        'heading': 'Операция выполнена',
        'message': 'Действие выполнено успешно!'
    })

# Обработчик 404 для несуществующих страниц
def custom_404(request, exception):
    return render(request, 'fefu_lab/404.html', {
        'title': 'Страница не найдена',
        'heading': '404 - Страница не найдена'
    }, status=404)