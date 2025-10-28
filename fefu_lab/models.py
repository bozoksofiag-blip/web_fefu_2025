from django.db import models
from django.urls import reverse
from django.core.validators import MinValueValidator

class Instructor(models.Model):
    """Модель преподавателя"""
    
    first_name = models.CharField(
        max_length=100,
        verbose_name='Имя'
    )
    last_name = models.CharField(
        max_length=100,
        verbose_name='Фамилия'
    )
    email = models.EmailField(
        unique=True,
        verbose_name='Email'
    )
    specialization = models.CharField(
        max_length=200,
        verbose_name='Специализация'
    )
    degree = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='Ученая степень'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активен'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )

    class Meta:
        verbose_name = 'Преподаватель'
        verbose_name_plural = 'Преподаватели'
        ordering = ['last_name', 'first_name']
        db_table = 'instructors'

    def __str__(self):
        return f"{self.last_name} {self.first_name}"

    # ДОБАВЛЯЕМ свойство full_name
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def get_absolute_url(self):
        return reverse('instructor_detail', kwargs={'pk': self.pk})


class Student(models.Model):
    """Модель студента"""
    
    FACULTY_CHOICES = [
        ('CS', 'Кибербезопасность'),
        ('SE', 'Программная инженерия'),
        ('IT', 'Информационные технологии'),
        ('DS', 'Наука о данных'),
        ('WEB', 'Веб-технологии'),
    ]
    
    first_name = models.CharField(
        max_length=100,
        verbose_name='Имя'
    )
    last_name = models.CharField(
        max_length=100,
        verbose_name='Фамилия'
    )
    email = models.EmailField(
        unique=True,
        verbose_name='Email'
    )
    birth_date = models.DateField(
        null=True,
        blank=True,
        verbose_name='Дата рождения'
    )
    faculty = models.CharField(
        max_length=3,
        choices=FACULTY_CHOICES,
        default='CS',
        verbose_name='Факультет'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активен'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )
    
    class Meta:
        verbose_name = 'Студент'
        verbose_name_plural = 'Студенты'
        ordering = ['last_name', 'first_name']
        db_table = 'students'
    
    def __str__(self):
        return f"{self.last_name} {self.first_name}"
    
    def get_absolute_url(self):
        return reverse('student_detail', kwargs={'pk': self.pk})
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    def get_faculty_display_name(self):
        return dict(self.FACULTY_CHOICES).get(self.faculty, 'Неизвестно')
    
    def get_age(self):
        """Вычисление возраста студента"""
        from datetime import date
        if self.birth_date:
            today = date.today()
            return today.year - self.birth_date.year - (
                (today.month, today.day) < (self.birth_date.month, self.birth_date.day)
            )
        return None
    def faculty_display(self):
        """Отображение факультета на русском в админке"""
        return self.get_faculty_display_name()
    faculty_display.short_description = 'Факультет'
    
    def created_at_display(self):
        """Форматированная дата создания"""
        return self.created_at.strftime("%d.%m.%Y %H:%M")
    created_at_display.short_description = 'Дата создания'


class Course(models.Model):
    """Модель курса"""
    
    LEVEL_CHOICES = [
        ('BEGINNER', 'Начальный'),
        ('INTERMEDIATE', 'Средний'),
        ('ADVANCED', 'Продвинутый'),
    ]
    
    title = models.CharField(
        max_length=200,
        verbose_name='Название курса'
    )
    slug = models.SlugField(
        max_length=200,
        unique=True,
        verbose_name='URL идентификатор'
    )
    description = models.TextField(
        verbose_name='Описание курса'
    )
    duration = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
        verbose_name='Продолжительность (часов)'
    )
    instructor = models.ForeignKey(
        Instructor,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='courses',
        verbose_name='Преподаватель'
    )
    level = models.CharField(
        max_length=12,
        choices=LEVEL_CHOICES,
        default='BEGINNER',
        verbose_name='Уровень сложности'
    )
    max_students = models.PositiveIntegerField(
        default=30,
        verbose_name='Максимум студентов'
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name='Стоимость'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активен'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )

    class Meta:
        verbose_name = 'Курс'
        verbose_name_plural = 'Курсы'
        ordering = ['-created_at']
        db_table = 'courses'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('course_detail', kwargs={'slug': self.slug})

    def get_enrolled_students_count(self):
        return self.enrollments.filter(status='ACTIVE').count()

    def has_available_seats(self):
        return self.get_enrolled_students_count() < self.max_students

    def instructor_display(self):
        """Отображение преподавателя"""
        return self.instructor.full_name if self.instructor else "Не назначен"
    instructor_display.short_description = 'Преподаватель'
    
    def level_display(self):
        """Отображение уровня на русском"""
        return self.get_level_display()
    level_display.short_description = 'Уровень'
    
    def duration_display(self):
        """Отображение продолжительности"""
        return f"{self.duration} часов"
    duration_display.short_description = 'Продолжительность'
    
    def price_display(self):
        """Отображение цены"""
        if self.price > 0:
            return f"{self.price} руб."
        return "Бесплатно"
    price_display.short_description = 'Цена'
    
    def created_at_display(self):
        """Форматированная дата создания"""
        return self.created_at.strftime("%d.%m.%Y %H:%M")
    created_at_display.short_description = 'Дата создания'


class Enrollment(models.Model):
    """Модель записи на курс"""
    
    STATUS_CHOICES = [
        ('ACTIVE', 'Активен'),
        ('COMPLETED', 'Завершен'),
        ('CANCELLED', 'Отменен'),
    ]
    
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='enrollments',
        verbose_name='Студент'
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='enrollments',
        verbose_name='Курс'
    )
    enrolled_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата записи'
    )
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='ACTIVE',
        verbose_name='Статус'
    )
    completed_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='Дата завершения'
    )

    class Meta:
        verbose_name = 'Запись на курс'
        verbose_name_plural = 'Записи на курсы'
        unique_together = ['student', 'course']
        ordering = ['-enrolled_at']
        db_table = 'enrollments'

    def __str__(self):
        return f"{self.student} - {self.course}"

    def get_absolute_url(self):
        return reverse('enrollment_detail', kwargs={'pk': self.pk})

    def save(self, *args, **kwargs):
        if self.status == 'COMPLETED' and not self.completed_at:
            from django.utils import timezone
            self.completed_at = timezone.now()
        super().save(*args, **kwargs)

    def student_display(self):
        """Отображение студента"""
        return self.student.full_name
    student_display.short_description = 'Студент'
    
    def course_display(self):
        """Отображение курса"""
        return self.course.title
    course_display.short_description = 'Курс'
    
    def status_display(self):
        """Отображение статуса на русском"""
        return self.get_status_display()
    status_display.short_description = 'Статус'
    
    def enrolled_at_display(self):
        """Форматированная дата записи"""
        return self.enrolled_at.strftime("%d.%m.%Y %H:%M")
    enrolled_at_display.short_description = 'Дата записи'
    
    def completed_at_display(self):
        """Форматированная дата завершения"""
        if self.completed_at:
            return self.completed_at.strftime("%d.%m.%Y %H:%M")
        return "-"
    completed_at_display.short_description = 'Дата завершения'