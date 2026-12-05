from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    email = models.EmailField('Эл. почта', unique=True, blank=True, null=True, default='ffffff@gmail.com')
    phone_number = models.CharField('Номер телефона', max_length=20, blank=True, null=True, unique=True, default='+7999999999')

    def __str__(self):
        return f'{self.email}, {self.username}, {self.is_superuser}'

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
        ordering = ['-id']