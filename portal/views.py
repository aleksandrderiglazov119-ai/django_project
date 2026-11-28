from calendar import week
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Lesson, Announcement ,Memory
from .forms import LessonForm, AnnouncementForm, MemoryForm
from django.http import JsonResponse

def is_headman(user):
    return user.is_authenticated and (user.is_staff or user.groups.filter(name='Староста').exists())


def index(request):
    week = request.GET.get('week', 'numerator')
    day = int(request.GET.get('day', 0))
    lessons = Lesson.objects.filter(day=day).filter(Q(week='both') | Q(week=week)).order_by('pair')
    announcements = Announcement.objects.all()
    memories = Memory.objects.all()

    return render(request, 'portal/index.html', {
        'lessons': lessons,
        'selected_week': week,
        'selected_day': day,
        'days': Lesson.DAYS_OF_WEEK,
        'announcements': announcements,
        'memories': memories,
        is_headman: is_headman(request.user),
        'lesson_form': LessonForm(),
        'announcement_form': AnnouncementForm(),
        'memory_form': MemoryForm(),
    })


@login_required
def add_lesson(request):
    if is_headman(request.user) and request.method == 'POST':
        form = LessonForm(request.POST)
        if form.is_valid():
            form.save()
    return redirect('index')


@login_required
def cycle_lesson_status(request, pk):
    if is_headman(request.user):
        lesson = get_object_or_404(Lesson, pk=pk)
        states = ['normal', 'replaced', 'cancelled']
        lesson.status = states[(states.index(lesson.status) + 1) % len(states)]
        lesson.save()
    return redirect('index')


@login_required
def add_announcement(request):
    if is_headman(request.user) and request.method == 'POST':
        form = AnnouncementForm(request.POST)
        if form.is_valid():
            form.save()
    return redirect('index')


@login_required
def toggle_read(request, pk):
    ann = get_object_or_404(Announcement, pk=pk)
    if request.user in ann.read_by.all():
        ann.read_by.remove(request.user)
    else:
        ann.read_by.add(request.user)
    return redirect('index')


@login_required
def add_memory(request):
    if request.method == 'POST':
        form = MemoryForm(request.POST)
        if form.is_valid():
            form.save()
    return redirect('index')


@login_required
def toggle_like(request, pk):
    mem = get_object_or_404(Memory, pk=pk)
    if request.user in mem.likes.all():
        mem.likes.remove(request.user)
    else:
        mem.likes.add(request.user)
    return redirect('index')


@login_required
def add_lesson_ajax(request):
    if is_headman(request.user) and request.method == 'POST':
        form = LessonForm(request.POST)
        if form.is_valid():
            form.save()
            return JsonResponse({'status': 'ok'})
    return JsonResponse({'status': 'error'}, status=400)


@login_required
def add_announcement_ajax(request):
    if is_headman(request.user) and request.method == 'POST':
        form = AnnouncementForm(request.POST)
        if form.is_valid():
            form.save()
            return JsonResponse({'status': 'ok'})
    return JsonResponse({'status': 'error'}, status=400)