import os
import django
import sys

# Добавляем путь к проекту в Python path
project_path = os.path.dirname(os.path.abspath(__file__))
sys.path.append(project_path)

# Настраиваем Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'web_2025.settings')
django.setup()

from django.contrib.auth.models import User
from fefu_lab.models import Student, Course, Enrollment

def create_test_users():
    print("🚀 Создание тестовых пользователей...")
    
    # Создаем пользователей разных ролей
    users_data = [
        {
            'username': 'student_user',
            'email': 'student@fefu.ru',
            'password': 'student123',
            'first_name': 'Иван',
            'last_name': 'Студентов',
            'role': 'STUDENT',
            'faculty': 'CS'
        },
        {
            'username': 'teacher_user', 
            'email': 'teacher@fefu.ru',
            'password': 'teacher123',
            'first_name': 'Мария',
            'last_name': 'Преподавателева',
            'role': 'TEACHER',
            'faculty': 'IT'
        },
        {
            'username': 'admin_user',
            'email': 'admin@fefu.ru', 
            'password': 'admin123',
            'first_name': 'Алексей',
            'last_name': 'Администраторов',
            'role': 'ADMIN',
            'faculty': 'WEB'
        }
    ]
    
    created_count = 0
    
    for user_data in users_data:
        # Проверяем, не существует ли уже пользователь
        user_exists = User.objects.filter(username=user_data['username']).exists()
        email_exists = User.objects.filter(email=user_data['email']).exists()
        
        if user_exists or email_exists:
            print(f"⚠️ Пользователь {user_data['username']} уже существует, обновляем данные...")
            
            # Находим существующего пользователя
            user = User.objects.get(username=user_data['username'])
            
            # Обновляем данные пользователя
            user.email = user_data['email']
            user.first_name = user_data['first_name']
            user.last_name = user_data['last_name']
            user.set_password(user_data['password'])
            user.save()
            
            # Обновляем или создаем профиль Student
            student, created = Student.objects.get_or_create(
                user=user,
                defaults={
                    'first_name': user_data['first_name'],
                    'last_name': user_data['last_name'],
                    'email': user_data['email'],
                    'role': user_data['role'],
                    'faculty': user_data['faculty'],
                    'description': f"Тестовый пользователь с ролью {user_data['role']}"
                }
            )
            
            if not created:
                # Обновляем существующий профиль
                student.first_name = user_data['first_name']
                student.last_name = user_data['last_name']
                student.email = user_data['email']
                student.role = user_data['role']
                student.faculty = user_data['faculty']
                student.description = f"Тестовый пользователь с ролью {user_data['role']}"
                student.save()
            
            print(f"✅ Обновлен пользователь: {user_data['first_name']} {user_data['last_name']} ({user_data['role']})")
            
        else:
            try:
                # Создаем нового пользователя Django
                user = User.objects.create_user(
                    username=user_data['username'],
                    email=user_data['email'],
                    password=user_data['password'],
                    first_name=user_data['first_name'],
                    last_name=user_data['last_name']
                )
                
                # Создаем профиль Student
                student = Student.objects.create(
                    user=user,
                    first_name=user_data['first_name'],
                    last_name=user_data['last_name'],
                    email=user_data['email'],
                    role=user_data['role'],
                    faculty=user_data['faculty'],
                    description=f"Тестовый пользователь с ролью {user_data['role']}"
                )
                
                created_count += 1
                print(f"✅ Создан пользователь: {user_data['first_name']} {user_data['last_name']} ({user_data['role']})")
                
            except Exception as e:
                print(f"❌ Ошибка при создании пользователя {user_data['username']}: {e}")
                continue
        
        print(f"   Логин: {user_data['email']}")
        print(f"   Пароль: {user_data['password']}")
        print("-" * 50)
    
    print(f"🎉 Обработано пользователей: {len(users_data)}")
    
    # Создаем тестовые курсы
    create_test_courses()

def create_test_courses():
    print("\n📚 Создание тестовых курсов...")
    
    # Находим преподавателя
    teacher = Student.objects.filter(role='TEACHER').first()
    
    if not teacher:
        print("⚠️ Преподаватель не найден, курсы не созданы")
        return
    
    courses_data = [
        {
            'title': 'Основы программирования на Python',
            'slug': 'python-basics',
            'description': 'Базовый курс по программированию на языке Python. Изучение синтаксиса, структур данных и основ ООП. Идеально подходит для начинающих.',
            'duration': 36,
            'instructor': teacher,
            'level': 'BEGINNER',
            'price': 0,
            'is_active': True
        },
        {
            'title': 'Веб-разработка на Django',
            'slug': 'django-web',
            'description': 'Создание современных веб-приложений с использованием фреймворка Django и фронтенд технологий. Полный стек разработки.',
            'duration': 48,
            'instructor': teacher,
            'level': 'INTERMEDIATE', 
            'price': 15000,
            'is_active': True
        },
        {
            'title': 'Кибербезопасность и защита данных',
            'slug': 'cybersecurity',
            'description': 'Продвинутый курс по защите информации, сетевой безопасности и методам противодействия кибератакам. Для будущих специалистов по безопасности.',
            'duration': 42,
            'instructor': teacher,
            'level': 'ADVANCED',
            'price': 20000,
            'is_active': True
        }
    ]
    
    course_count = 0
    
    for course_data in courses_data:
        if Course.objects.filter(slug=course_data['slug']).exists():
            print(f"⚠️ Курс {course_data['slug']} уже существует, пропускаем...")
            continue
            
        try:
            course = Course.objects.create(**course_data)
            course_count += 1
            print(f"✅ Создан курс: {course.title}")
        except Exception as e:
            print(f"❌ Ошибка при создании курса {course_data['title']}: {e}")
    
    print(f"🎉 Создано курсов: {course_count}")
    
    # Записываем студентов на курсы
    enroll_students()

def enroll_students():
    print("\n👥 Запись студентов на курсы...")
    
    students = Student.objects.filter(role='STUDENT')
    courses = Course.objects.all()
    
    enrollment_count = 0
    
    for student in students:
        # Каждый студент записывается на первые 2 курса
        for course in courses[:2]:
            if not Enrollment.objects.filter(student=student, course=course).exists():
                try:
                    Enrollment.objects.create(
                        student=student,
                        course=course,
                        status='ACTIVE'
                    )
                    enrollment_count += 1
                    print(f"✅ Студент {student.full_name} записан на курс {course.title}")
                except Exception as e:
                    print(f"❌ Ошибка при записи {student.full_name} на курс {course.title}: {e}")
    
    print(f"🎉 Создано записей на курсы: {enrollment_count}")

def cleanup_existing_data():
    """Очистка существующих тестовых данных перед созданием новых"""
    print("\n🧹 Очистка существующих тестовых данных...")
    
    # Удаляем тестовые записи на курсы
    Enrollment.objects.filter(student__email__in=['student@fefu.ru', 'teacher@fefu.ru', 'admin@fefu.ru']).delete()
    
    # Удаляем тестовые курсы
    Course.objects.filter(slug__in=['python-basics', 'django-web', 'cybersecurity']).delete()
    
    # Удаляем тестовых студентов
    Student.objects.filter(email__in=['student@fefu.ru', 'teacher@fefu.ru', 'admin@fefu.ru']).delete()
    
    # Удаляем тестовых пользователей
    User.objects.filter(username__in=['student_user', 'teacher_user', 'admin_user']).delete()
    
    print("✅ Существующие тестовые данные удалены")

if __name__ == '__main__':
    print("=" * 60)
    print("🎓 ГЕНЕРАТОР ТЕСТОВЫХ ДАННЫХ FEFU LAB")
    print("=" * 60)
    
    # Спросим, нужно ли очистить существующие данные
    response = input("Очистить существующие тестовые данные? (y/n): ")
    if response.lower() == 'y':
        cleanup_existing_data()
    
    create_test_users()
    
    print("\n" + "=" * 60)
    print("📊 СТАТИСТИКА СИСТЕМЫ ПОСЛЕ СОЗДАНИЯ ДАННЫХ:")
    print("=" * 60)
    print(f"👥 Всего пользователей: {User.objects.count()}")
    print(f"🎓 Всего студентов: {Student.objects.filter(role='STUDENT').count()}")
    print(f"👨‍🏫 Всего преподавателей: {Student.objects.filter(role='TEACHER').count()}")
    print(f"⚙️ Всего администраторов: {Student.objects.filter(role='ADMIN').count()}")
    print(f"📚 Всего курсов: {Course.objects.count()}")
    print(f"📖 Всего записей на курсы: {Enrollment.objects.count()}")
    print("=" * 60)
    print("\n🎯 ДАННЫЕ ДЛЯ ТЕСТИРОВАНИЯ:")
    print("Студент: student@fefu.ru / student123")
    print("Преподаватель: teacher@fefu.ru / teacher123") 
    print("Администратор: admin@fefu.ru / admin123")
    print("=" * 60)