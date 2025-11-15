import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'web_2025.settings')
django.setup()

from fefu_lab.models import Course, Student, Enrollment

def create_test_courses():
    # Находим преподавателя
    teacher = Student.objects.filter(role='TEACHER').first()
    
    if not teacher:
        print("Сначала создайте преподавателя!")
        return
    
    courses_data = [
        {
            'title': 'Основы программирования на Python',
            'slug': 'python-basics',
            'description': 'Базовый курс по программированию на языке Python. Изучение синтаксиса, структур данных и основ ООП.',
            'duration': 36,
            'instructor': teacher,
            'level': 'BEGINNER',
            'price': 0
        },
        {
            'title': 'Веб-разработка на Django',
            'slug': 'django-web',
            'description': 'Создание современных веб-приложений с использованием фреймворка Django и фронтенд технологий.',
            'duration': 48,
            'instructor': teacher,
            'level': 'INTERMEDIATE', 
            'price': 15000
        },
        {
            'title': 'Кибербезопасность и защита данных',
            'slug': 'cybersecurity',
            'description': 'Продвинутый курс по защите информации, сетевой безопасности и методам противодействия кибератакам.',
            'duration': 42,
            'instructor': teacher,
            'level': 'ADVANCED',
            'price': 20000
        }
    ]
    
    for course_data in courses_data:
        course = Course.objects.create(**course_data)
        print(f"Создан курс: {course.title}")
    
    # Записываем студентов на курсы
    students = Student.objects.filter(role='STUDENT')
    courses = Course.objects.all()
    
    for student in students:
        for course in courses[:2]:  # Каждый студент на 2 курса
            Enrollment.objects.create(
                student=student,
                course=course,
                status='ACTIVE'
            )
            print(f"Студент {student.full_name} записан на курс {course.title}")

if __name__ == '__main__':
    create_test_courses()