from turtle import mode
from django.db import models
from django.contrib.auth.models import User


class Lesson(models.Model):
    DAYS_OF_WEEK = [
        (0, 'Понедельник'),
        (1, 'Вторник'),
        (2, 'Среда'),
        (3, 'Четверг'),
        (4, 'Пятница'),
        (5, 'Суббота'),
    ]
    WEEK_CHOICES = [
        ('both', 'Обе недели'),
        ('numerator', 'Числитель'),
        ('denominator', 'Знаменатель'),
    ]
    TYPE_CHOICES = [
        ('Лекция', 'Лекция'),
        ('Практика', 'Практика'),
        ('Лабораторная', 'Лабораторная'),
    ]
    STATUS_CHOICES = [
        ('normal', 'По плану'),
        ('replaced', 'Замена'),
        ('cancelled', 'Отмена'),
    ]

    week = models.CharField(max_length=15, choices=WEEK_CHOICES, default='both')
    day = models.IntegerField(choices=DAYS_OF_WEEK)
    pair = models.PositiveSmallIntegerField(default=1)
    subject = models.CharField(max_length=200)
    lesson_type = models.CharField(max_length=30, choices=TYPE_CHOICES, default='Лекция')
    room = models.CharField(max_length=80)
    teacher = models.CharField(max_length=120)
    status = models.CharField(max_length=25, choices=STATUS_CHOICES, default='normal')
    note = models.CharField(max_length=255, blank=True)
    
    class Meta:
        ordering = ['day', 'pair']


class Announcement(models.Model):
    TAG_CHOICES = [
        ('Важно', 'Важно'),
        ('Дедлайн', 'Дедлайн'),
        ('Инфо', 'Инфо'),
    ]
    title = models.CharField(max_length=200)
    body = models.TextField()
    tag = models.CharField(max_length=20, choices=TAG_CHOICES, default='Важно')
    pinned = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    read_by = models.ManyToManyField(User, related_name='read_announcements', blank=True)
       
    class Meta:
        ordering = ['-pinned', '-created_at']

class Memory(models.Model):
    title = models.CharField(max_length=160)
    event_date = models.CharField(max_length=60)
    description = models.TextField()
    image = models.ImageField(upload_to='memories/%Y/%m')
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(User, related_name='memory_likes', blank=True)


class Meta:
    ordering = ['-created_at']