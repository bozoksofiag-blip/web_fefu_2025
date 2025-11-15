from django.contrib.auth.backends import ModelBackend
from django.contrib.auth.models import User
from django.core.exceptions import ObjectDoesNotExist

class EmailBackend(ModelBackend):
    """
    Кастомный бекенд для аутентификации по email
    """
    
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            # Пытаемся найти пользователя по email
            user = User.objects.get(email=username)
            if user.check_password(password):
                return user
        except ObjectDoesNotExist:
            # Если не нашли по email, пробуем по username
            try:
                user = User.objects.get(username=username)
                if user.check_password(password):
                    return user
            except ObjectDoesNotExist:
                return None
        return None
    
    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except ObjectDoesNotExist:
            return None