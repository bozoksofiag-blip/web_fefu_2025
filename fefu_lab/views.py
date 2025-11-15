from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.http import HttpResponseForbidden
from .forms import UserRegisterForm, UserLoginForm, ProfileUpdateForm, UserUpdateForm, FeedbackForm
from .models import Student, Course, Enrollment


def home_page(request):
    total_students = Student.objects.filter(is_active=True).count()
    total_courses = Course.objects.filter(is_active=True).count()
    recent_courses = Course.objects.filter(is_active=True).order_by('-created_at')[:3]
    
    return render(request, 'fefu_lab/home.html', {
        'title': 'Главная страница',
        'total_students': total_students,
        'total_courses': total_courses,
        'recent_courses': recent_courses
    })


def about_page(request):
    return render(request, 'fefu_lab/about.html', {'title': 'О нас'})


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    enrolled_courses = Enrollment.objects.filter(student=student, status='ACTIVE')
    
    return render(request, 'fefu_lab/student_detail.html', {
        'student': student,
        'enrolled_courses': enrolled_courses,
        'title': f'Студент {student.full_name}'
    })


def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug)
    enrolled_students = Enrollment.objects.filter(course=course, status='ACTIVE')
    
    return render(request, 'fefu_lab/course_detail.html', {
        'course': course,
        'enrolled_students': enrolled_students,
        'title': course.title
    })


def course_list(request):
    """Список всех курсов"""
    courses = Course.objects.filter(is_active=True)
    return render(request, 'fefu_lab/course_list.html', {
        'courses': courses,
        'title': 'Все курсы'
    })


def student_list(request):
    """Список всех студентов"""
    students = Student.objects.filter(is_active=True)
    return render(request, 'fefu_lab/student_list.html', {
        'students': students,
        'title': 'Все студенты'
    })


def feedback_view(request):
    """Обратная связь"""
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            # Обработка формы обратной связи
            messages.success(request, 'Спасибо за ваше сообщение!')
            return redirect('home_page')
    else:
        form = FeedbackForm()
    return render(request, 'fefu_lab/feedback.html', {
        'form': form, 
        'title': 'Обратная связь'
    })


# НОВЫЕ ПРЕДСТАВЛЕНИЯ ДЛЯ АУТЕНТИФИКАЦИИ

def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()

            # Обновляем существующую запись Student или создаем новую
            student, created = Student.objects.get_or_create(
                email=user.email,
                defaults={
                    'user': user,
                    'first_name': user.first_name,
                    'last_name': user.last_name,
                    'role': 'STUDENT'
                }
            )

            if not created:
                student.user = user
                student.save()

            # ФИКС: Аутентифицируем пользователя заново
            user = authenticate(
                request, 
                username=user.username, 
                password=form.cleaned_data['password1']
            )
            
            if user is not None:
                login(request, user)
                messages.success(request, 'Регистрация прошла успешно!')
                return redirect('profile')
            else:
                # Если аутентификация не удалась, все равно редиректим на вход
                messages.success(request, 'Регистрация прошла успешно! Теперь войдите в систему.')
                return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'fefu_lab/registration/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Добро пожаловать, {user.first_name}!')
                next_url = request.GET.get('next', 'profile')
                return redirect(next_url)
            else:
                messages.error(request, 'Неверный email или пароль')
    else:
        form = UserLoginForm()
    return render(request, 'fefu_lab/registration/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'Вы успешно вышли из системы')
    return redirect('home_page')


@login_required
def profile_view(request):
    # Получаем или создаем профиль студента
    student_profile, created = Student.objects.get_or_create(
        user=request.user,
        defaults={
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
            'email': request.user.email,
            'role': 'STUDENT'
        }
    )

    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=student_profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Профиль успешно обновлен!')
            return redirect('profile')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=student_profile)

    context = {
        'user_form': user_form,
        'profile_form': profile_form,
        'student_profile': student_profile
    }
    return render(request, 'fefu_lab/registration/profile.html', context)


# Декораторы для проверки ролей
def is_teacher(user):
    return user.is_authenticated and hasattr(user, 'student_profile') and user.student_profile.role == 'TEACHER'


def is_admin(user):
    return user.is_authenticated and (
                user.is_staff or (hasattr(user, 'student_profile') and user.student_profile.role == 'ADMIN'))


def is_student(user):
    return user.is_authenticated and hasattr(user, 'student_profile') and user.student_profile.role == 'STUDENT'


# Личные кабинеты
@login_required
def student_dashboard(request):
    student_profile = get_object_or_404(Student, user=request.user)
    enrolled_courses = Enrollment.objects.filter(student=student_profile, status='ACTIVE')

    context = {
        'student': student_profile,
        'enrolled_courses': enrolled_courses,
        'title': 'Личный кабинет студента'
    }
    return render(request, 'fefu_lab/dashboard/student_dashboard.html', context)


@login_required
@user_passes_test(is_teacher)
def teacher_dashboard(request):
    teacher_profile = get_object_or_404(Student, user=request.user, role='TEACHER')
    teacher_courses = Course.objects.filter(instructor=teacher_profile, is_active=True)

    # Получаем студентов для каждого курса
    courses_with_students = []
    for course in teacher_courses:
        enrollments = Enrollment.objects.filter(course=course, status='ACTIVE')
        courses_with_students.append({
            'course': course,
            'students': [enrollment.student for enrollment in enrollments]
        })

    context = {
        'teacher': teacher_profile,
        'courses_with_students': courses_with_students,
        'title': 'Кабинет преподавателя'
    }
    return render(request, 'fefu_lab/dashboard/teacher_dashboard.html', context)


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    total_students = Student.objects.filter(role='STUDENT', is_active=True).count()
    total_teachers = Student.objects.filter(role='TEACHER', is_active=True).count()
    total_courses = Course.objects.filter(is_active=True).count()
    total_enrollments = Enrollment.objects.filter(status='ACTIVE').count()

    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_courses': total_courses,
        'total_enrollments': total_enrollments,
        'title': 'Панель администратора'
    }
    return render(request, 'fefu_lab/dashboard/admin_dashboard.html', context)