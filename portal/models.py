from turtle import mode
from django.db import models
from django.contrib.auth.models import User


class Lesson(models.Model):
    DAYS_OF_WEEK = [
        (0, 'Понедельник')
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
    pair - models.PositiveSmallIntegerField(default=1)
    subject = models.CharField(max_length=200)
    lesson_type = models.CharField(max_length=30, choices=TYPE_CHOICES, default='Лекция')
    room = models.CharField(max_length=80)
    teacher = models.CharField(max_length=120)
    status = models.CharField(max_length=25, choices=STATUS_CHOICES, default='normal')
    note = models.CharField(max_length=255, blank=True)
    
    class Meta:
        ordering = ['day', 'pair']