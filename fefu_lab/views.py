from django.http import HttpResponse, Http404
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.db.models import Count, Q
from .forms import FeedbackForm, RegistrationForm, LoginForm, StudentRegistrationForm
from .models import Student, Course, Instructor, Enrollment
from django.core.exceptions import ValidationError

# Function-Based Views для существующих страниц
def home_page(request):
    """Главная страница с реальными данными из БД"""
    total_students = Student.objects.filter(is_active=True).count()
    total_courses = Course.objects.filter(is_active=True).count()
    total_instructors = Instructor.objects.filter(is_active=True).count()
    recent_courses = Course.objects.filter(is_active=True).order_by('-created_at')[:3]
    
    return render(request, 'fefu_lab/home.html', {
        'title': 'Главная страница',
        'heading': 'Добро пожаловать в FEFU Lab!',
        'total_students': total_students,
        'total_courses': total_courses,
        'total_instructors': total_instructors,
        'recent_courses': recent_courses
    })

def about(request):
    """Страница 'О нас'"""
    return render(request, 'fefu_lab/about.html', {
        'title': 'О нас',
        'heading': 'О нашем проекте'
    })

def student_list(request):
    """Список всех студентов"""
    students = Student.objects.filter(is_active=True).order_by('last_name', 'first_name')
    return render(request, 'fefu_lab/student_list.html', {
        'title': 'Студенты',
        'heading': 'Наши студенты',
        'students': students
    })

def student_detail(request, pk):
    """Детальная информация о студенте"""
    student = get_object_or_404(Student, pk=pk, is_active=True)
    enrollments = student.enrollments.filter(status='ACTIVE').select_related('course')
    
    return render(request, 'fefu_lab/student_detail.html', {
        'title': f'{student.full_name}',
        'heading': f'Профиль студента',
        'student': student,
        'enrollments': enrollments
    })

def course_list(request):
    """Список всех курсов"""
    courses = Course.objects.filter(is_active=True).order_by('-created_at')
    return render(request, 'fefu_lab/course_list.html', {
        'title': 'Курсы',
        'heading': 'Наши курсы',
        'courses': courses
    })

# Class-Based View для курсов
class CourseDetailView(View):
    """Детальная информация о курсе"""
    
    def get(self, request, slug):
        course = get_object_or_404(Course, slug=slug, is_active=True)
        enrolled_students = course.enrollments.filter(status='ACTIVE').select_related('student')
        available_seats = course.max_students - enrolled_students.count()
        
        return render(request, 'fefu_lab/course_detail.html', {
            'title': course.title,
            'heading': course.title,
            'course': course,
            'enrolled_students': enrolled_students,
            'available_seats': available_seats
        })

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
    """Обработка формы регистрации студента с сохранением в БД"""
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            try:
                # Сохраняем студента в БД
                student = form.save(commit=False)
                student.is_active = True
                student.save()
                
                return render(request, 'fefu_lab/success.html', {
                    'title': 'Успешно!',
                    'heading': 'Регистрация завершена',
                    'message': f'Поздравляем, {student.first_name}! Вы успешно зарегистрировались в системе FEFU Lab.'
                })
            except Exception as e:
                form.add_error(None, f'Ошибка при сохранении: {str(e)}')
    else:
        form = StudentRegistrationForm()
    
    return render(request, 'fefu_lab/register.html', {
        'title': 'Регистрация',
        'heading': 'Регистрация нового студента',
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