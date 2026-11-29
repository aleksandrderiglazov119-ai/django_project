from django.db import models
from django.contrib.auth.models import User


class GroupInfo(models.Model):
    name = models.CharField(max_length=100, default='ИВТ-209', verbose_name='Название группы')
    faculty = models.CharField(max_length=200, default='', verbose_name='Факультет и курс')

    class Meta:
        verbose_name = 'Информация о группе'
        verbose_name_plural = 'Информация о группе'

    def __str__(self):
        return self.name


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
    SUBGROUP_CHOICES = [
        (0, 'Вся группа'),
        (1, '1 подгруппа'),
        (2, '2 подгруппа'),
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
    subgroup = models.PositiveSmallIntegerField(choices=SUBGROUP_CHOICES, default=0)
    start_time = models.CharField(max_length=10, default='08:00')
    end_time = models.CharField(max_length=10, default='09:30')
    subject = models.CharField(max_length=200)
    lesson_type = models.CharField(max_length=30, choices=TYPE_CHOICES, default='Лекция')
    room = models.CharField(max_length=80)
    teacher = models.CharField(max_length=120)
    status = models.CharField(max_length=25, choices=STATUS_CHOICES, default='normal')
    note = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ['day', 'pair']

    def __str__(self):
        return f"{self.get_day_display()} ({self.pair} пара) — {self.subject}"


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

    def __str__(self):
        return self.title


class Memory(models.Model):
    title = models.CharField(max_length=160)
    event_date = models.CharField(max_length=60)
    description = models.TextField()
    image = models.ImageField(upload_to='memories/%Y/%m/', max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(User, related_name='memory_likes', blank=True)
    session_likes = models.TextField(blank=True, default='')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Кто загрузил")
    is_approved = models.BooleanField(default=False, verbose_name="Одобрено старостой")
    
    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    @property
    def total_likes(self):
        session_list = [x for x in self.session_likes.split(',') if x]
        return self.likes.count() + len(session_list)