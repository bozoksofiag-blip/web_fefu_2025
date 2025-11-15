from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from fefu_lab.models import Student

class Command(BaseCommand):
    help = 'Создание тестовых пользователей'

    def handle(self, *args, **options):
        # Администратор
        admin_user, user_created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@fefu.ru',
                'first_name': 'Админ',
                'last_name': 'Системы',
                'is_staff': True,
                'is_superuser': True
            }
        )
        if user_created:
            admin_user.set_password('admin123')
            admin_user.save()
            self.stdout.write(self.style.SUCCESS('Пользователь администратора создан'))
        else:
            self.stdout.write('Пользователь администратора уже существует')

        # Создаем или обновляем профиль администратора
        admin_profile, profile_created = Student.objects.get_or_create(
            user=admin_user,
            defaults={
                'role': 'ADMIN',
                'faculty': 'IT',
                'phone': '+79181234567',
                'description': 'Системный администратор'
            }
        )
        if profile_created:
            self.stdout.write(self.style.SUCCESS('Профиль администратора создан'))
        else:
            # Обновляем профиль если уже существует
            admin_profile.role = 'ADMIN'
            admin_profile.faculty = 'IT'
            admin_profile.phone = '+79181234567'
            admin_profile.description = 'Системный администратор'
            admin_profile.save()
            self.stdout.write('Профиль администратора обновлен')

        # Преподаватель
        teacher_user, user_created = User.objects.get_or_create(
            username='teacher1',
            defaults={
                'email': 'teacher1@fefu.ru',
                'first_name': 'Иван',
                'last_name': 'Преподавателев'
            }
        )
        if user_created:
            teacher_user.set_password('teacher123')
            teacher_user.save()
            self.stdout.write(self.style.SUCCESS('Пользователь преподавателя создан'))
        else:
            self.stdout.write('Пользователь преподавателя уже существует')

        # Создаем или обновляем профиль преподавателя
        teacher_profile, profile_created = Student.objects.get_or_create(
            user=teacher_user,
            defaults={
                'role': 'TEACHER', 
                'faculty': 'SCIENCE',
                'phone': '+79187654321',
                'description': 'Преподаватель естественных наук'
            }
        )
        if profile_created:
            self.stdout.write(self.style.SUCCESS('Профиль преподавателя создан'))
        else:
            teacher_profile.role = 'TEACHER'
            teacher_profile.faculty = 'SCIENCE'
            teacher_profile.phone = '+79187654321'
            teacher_profile.description = 'Преподаватель естественных наук'
            teacher_profile.save()
            self.stdout.write('Профиль преподавателя обновлен')

        # Студент
        student_user, user_created = User.objects.get_or_create(
            username='student1',
            defaults={
                'email': 'student1@fefu.ru',
                'first_name': 'Петр',
                'last_name': 'Студентов'
            }
        )
        if user_created:
            student_user.set_password('student123')
            student_user.save()
            self.stdout.write(self.style.SUCCESS('Пользователь студента создан'))
        else:
            self.stdout.write('Пользователь студента уже существует')

        # Создаем или обновляем профиль студента
        student_profile, profile_created = Student.objects.get_or_create(
            user=student_user,
            defaults={
                'role': 'STUDENT',
                'faculty': 'ENGINEERING',
                'phone': '+79182345678',
                'description': 'Студент инженерного факультета'
            }
        )
        if profile_created:
            self.stdout.write(self.style.SUCCESS('Профиль студента создан'))
        else:
            student_profile.role = 'STUDENT'
            student_profile.faculty = 'ENGINEERING'
            student_profile.phone = '+79182345678'
            student_profile.description = 'Студент инженерного факультета'
            student_profile.save()
            self.stdout.write('Профиль студента обновлен')

        self.stdout.write(self.style.SUCCESS('Все тестовые данные успешно созданы/обновлены!'))