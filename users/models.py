from django.contrib.auth.models import AbstractUser
from django.db import models



class CustomUser(AbstractUser):
    username = models.CharField("Имя пользователя", max_length=150, unique=True, null=True, blank=True)
    email = models.EmailField(unique=True)
    number = models.CharField(max_length=20, blank=True, null=True, verbose_name='Номер телефона')
    city = models.CharField(max_length=50, blank=True, null=True, verbose_name='Город')
    photo = models.ImageField(blank=True, null=True, verbose_name='Фото')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS =  ['username']


    def __str__(self):
        return self.email

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
