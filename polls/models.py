import datetime
from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField('date published')

    def was_published_recently(self):
        return self.pub_date >= timezone.now() - datetime.timedelta(days=1)

    def __str__(self):
        return self.question_text


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text


class Profile(models.Model):
    """Модель для хранения аватара пользователя и удаление"""
    #Связываем модель профиля с моделелью пользователя (1 к 1) и при удалении профиля удаляется пользователь
    user = models.OneToOneField(User, on_delete = models.CASCADE)
    #Поле для загрузки аватара
    avatar = models.ImageField(
        upload_to='avatars/',
        blank=False,
        null=False,
        verbose_name='Аватар'
    )
