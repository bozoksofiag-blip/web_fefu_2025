from django import forms
from django.core.exceptions import ValidationError
from .models import Student
import re


class FeedbackForm(forms.Form):
    """Форма обратной связи"""
    
    name = forms.CharField(
        max_length=100,
        label='Ваше имя',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите ваше имя'
        })
    )
    
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'class': 'form-control', 
            'placeholder': 'example@mail.ru'
        })
    )
    
    subject = forms.CharField(
        max_length=200,
        label='Тема сообщения',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Тема вашего сообщения'
        })
    )
    
    message = forms.CharField(
        label='Текст сообщения',
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Введите ваше сообщение...',
            'rows': 5
        })
    )
    
    def clean_name(self):
        """Валидация имени"""
        name = self.cleaned_data['name']
        if len(name.strip()) < 2:
            raise ValidationError("Имя должно содержать минимум 2 символа")
        return name.strip()
    
    def clean_message(self):
        """Валидация сообщения"""
        message = self.cleaned_data['message']
        if len(message.strip()) < 10:
            raise ValidationError("Сообщение должно содержать минимум 10 символов")
        return message.strip()

class StudentRegistrationForm(forms.ModelForm):
    """Форма регистрации студента с сохранением в БД"""
    
    password_confirm = forms.CharField(
        label='Подтверждение пароля',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Повторите пароль'
        })
    )
    
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'email', 'birth_date', 'faculty']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'birth_date': forms.DateInput(attrs={
                'class': 'form-control', 
                'type': 'date',
                'placeholder': 'гггг-мм-дд'
            }),
            'faculty': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'first_name': 'Имя',
            'last_name': 'Фамилия',
            'email': 'Email',
            'birth_date': 'Дата рождения',
            'faculty': 'Факультет',
        }
    
    def clean_email(self):
        """Проверка уникальности email"""
        email = self.cleaned_data['email']
        if Student.objects.filter(email=email).exists():
            raise ValidationError("Студент с таким email уже зарегистрирован")
        return email
    
    def clean(self):
        """Базовая валидация"""
        cleaned_data = super().clean()
        # Дополнительные проверки можно добавить здесь
        return cleaned_data

class RegistrationForm(forms.Form):
    """Старая форма регистрации (оставляем для обратной совместимости)"""
    
    username = forms.CharField(
        max_length=50,
        label='Логин',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Придумайте логин'
        })
    )
    
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'your@email.ru'
        })
    )
    
    password = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Не менее 8 символов'
        })
    )
    
    password_confirm = forms.CharField(
        label='Подтверждение пароля',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Повторите пароль'
        })
    )
    
    def clean_username(self):
        """Валидация логина"""
        username = self.cleaned_data['username']
        if len(username) < 3:
            raise ValidationError("Логин должен содержать минимум 3 символа")
        return username
    
    def clean_email(self):
        """Валидация email"""
        email = self.cleaned_data['email']
        # Теперь проверяем в БД
        if Student.objects.filter(email=email).exists():
            raise ValidationError("Пользователь с таким email уже существует")
        return email
    
    def clean_password(self):
        """Валидация пароля"""
        password = self.cleaned_data['password']
        if len(password) < 8:
            raise ValidationError("Пароль должен содержать минимум 8 символов")
        
        if not re.search(r'[A-Z]', password):
            raise ValidationError("Пароль должен содержать хотя бы одну заглавную букву")
        
        if not re.search(r'[0-9]', password):
            raise ValidationError("Пароль должен содержать хотя бы одну цифру")
        
        return password
    
    def clean(self):
        """Проверка совпадения паролей"""
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_confirm = cleaned_data.get('password_confirm')
        
        if password and password_confirm and password != password_confirm:
            raise ValidationError("Пароли не совпадают")
        
        return cleaned_data

class LoginForm(forms.Form):
    """Форма входа в систему"""
    
    username = forms.CharField(
        label='Логин',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите ваш логин'
        })
    )
    
    password = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите ваш пароль'
        })
    )
    
    def clean_username(self):
        """Валидация логина"""
        username = self.cleaned_data['username']
        if not username:
            raise ValidationError("Введите логин")
        return username
    
    def clean_password(self):
        """Валидация пароля"""
        password = self.cleaned_data['password']
        if not password:
            raise ValidationError("Введите пароль")
        return password