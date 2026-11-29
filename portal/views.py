from datetime import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.db.models import Q
from .models import GroupInfo, Lesson, Announcement, Memory
from .forms import GroupInfoForm, LessonForm, AnnouncementForm, MemoryForm
from django.contrib import messages


def is_headman(user):
    return user.is_authenticated and (
        user.is_staff or user.is_superuser or user.groups.filter(name='Староста').exists()
    )


def index(request):
    week = request.GET.get('week', 'numerator')
    today_idx = datetime.today().weekday()
    default_day = today_idx if today_idx <= 5 else 0
    try:
        day = int(request.GET.get('day', default_day))
    except ValueError:
        day = default_day

    try:
        subgroup = int(request.GET.get('subgroup', 0))
    except ValueError:
        subgroup = 0

    group_info, _ = GroupInfo.objects.get_or_create(id=1)
    lessons = Lesson.objects.filter(day=day).filter(Q(week='both') | Q(week=week))
    if subgroup == 0:
        lessons = lessons.filter(subgroup=0)
    elif subgroup in [1, 2]:
        lessons = lessons.filter(Q(subgroup=0) | Q(subgroup=subgroup))
    lessons = lessons.order_by('pair', 'subgroup')

    announcements = Announcement.objects.all()
    if is_headman(request.user):
        memories = Memory.objects.all()
    else:
        memories = Memory.objects.filter(is_approved=True)

    unread_count = 0
    if request.user.is_authenticated:
        unread_count = announcements.exclude(read_by=request.user).count()

    return render(request, 'portal/index.html', {
        'group_info': group_info,
        'lessons': lessons,
        'selected_week': week,
        'selected_day': day,
        'selected_subgroup': subgroup,
        'subgroups': Lesson.SUBGROUP_CHOICES,
        'days': Lesson.DAYS_OF_WEEK,
        'announcements': announcements,
        'unread_count': unread_count,
        'memories': memories,
        'is_headman': is_headman(request.user),
        'lesson_form': LessonForm(),
        'announcement_form': AnnouncementForm(),
        'memory_form': MemoryForm(),
    })


def logout_view(request):
    logout(request)
    return redirect('index')


@login_required
def update_group_info(request):
    if is_headman(request.user) and request.method == 'POST':
        group_info, _ = GroupInfo.objects.get_or_create(id=1)
        form = GroupInfoForm(request.POST, instance=group_info)
        if form.is_valid():
            form.save()
    return redirect(request.META.get('HTTP_REFERER', 'index'))


@login_required
def add_lesson(request):
    if is_headman(request.user) and request.method == 'POST':
        form = LessonForm(request.POST)
        if form.is_valid():
            form.save()
    return redirect(request.META.get('HTTP_REFERER', 'index'))


@login_required
def edit_lesson(request, pk):
    if is_headman(request.user) and request.method == 'POST':
        lesson = get_object_or_404(Lesson, pk=pk)
        form = LessonForm(request.POST, instance=lesson)
        if form.is_valid():
            form.save()
    return redirect(request.META.get('HTTP_REFERER', 'index'))


@login_required
def set_lesson_status(request, pk, status):
    if is_headman(request.user) and status in ['normal', 'replaced', 'cancelled']:
        lesson = get_object_or_404(Lesson, pk=pk)
        lesson.status = status
        if status == 'normal':
            lesson.note = ''
        elif status == 'replaced' and not lesson.note:
            lesson.note = 'Внимание: замена аудитории или преподавателя'
        elif status == 'cancelled' and not lesson.note:
            lesson.note = 'Занятие отменено'
        lesson.save()
    return redirect(request.META.get('HTTP_REFERER', 'index'))


@login_required
def delete_lesson(request, pk):
    if is_headman(request.user) and request.method == 'POST':
        get_object_or_404(Lesson, pk=pk).delete()
    return redirect(request.META.get('HTTP_REFERER', 'index'))


@login_required
def add_announcement(request):
    if is_headman(request.user) and request.method == 'POST':
        form = AnnouncementForm(request.POST)
        if form.is_valid():
            ann = form.save()
            ann.read_by.add(request.user)
    return redirect(request.META.get('HTTP_REFERER', 'index'))


@login_required
def toggle_pin_announcement(request, pk):
    if is_headman(request.user) and request.method == 'POST':
        ann = get_object_or_404(Announcement, pk=pk)
        ann.pinned = not ann.pinned
        ann.save()
    return redirect(request.META.get('HTTP_REFERER', 'index'))


@login_required
def delete_announcement(request, pk):
    if is_headman(request.user) and request.method == 'POST':
        get_object_or_404(Announcement, pk=pk).delete()
    return redirect(request.META.get('HTTP_REFERER', 'index'))


@login_required
def toggle_read(request, pk):
    ann = get_object_or_404(Announcement, pk=pk)
    if request.user in ann.read_by.all():
        ann.read_by.remove(request.user)
    else:
        ann.read_by.add(request.user)
    return redirect(request.META.get('HTTP_REFERER', 'index'))


def add_memory(request):
    if request.method == 'POST':
        form = MemoryForm(request.POST, request.FILES)
        if form.is_valid():
            mem = form.save(commit=False)
            if request.user.is_authenticated:
                mem.author = request.user
            mem.is_approved = is_headman(request.user)
            mem.save()
            if request.user.is_authenticated:
                mem.likes.add(request.user)

            if mem.is_approved:
                messages.success(request, 'Памятный момент добавлен и сразу опубликован.')
            else:
                messages.info(request, 'Воспоминание отправлено на модерацию — после проверки старостой оно появится в ленте.')
        else:
            messages.error(request, 'Не удалось отправить фото. Проверьте заполнение всех полей и формат изображения.')
    return redirect(request.META.get('HTTP_REFERER', 'index'))


@login_required
def delete_memory(request, pk):
    if is_headman(request.user) and request.method == 'POST':
        get_object_or_404(Memory, pk=pk).delete()
    return redirect(request.META.get('HTTP_REFERER', 'index'))


def toggle_like(request, pk):
    if request.method == 'POST':
        mem = get_object_or_404(Memory, pk=pk)
        if request.user.is_authenticated:
            if request.user in mem.likes.all():
                mem.likes.remove(request.user)
            else:
                mem.likes.add(request.user)
        else:
            if not request.session.session_key:
                request.session.create()
            session_key = request.session.session_key
            liked_keys = [x for x in mem.session_likes.split(',') if x]
            if session_key in liked_keys:
                liked_keys.remove(session_key)
            else:
                liked_keys.append(session_key)
            mem.session_likes = ','.join(liked_keys)
            mem.save(update_fields=['session_likes'])
    return redirect(request.META.get('HTTP_REFERER', 'index'))


@login_required
def approve_memory(request, pk):
    if is_headman(request.user) and request.method == 'POST':
        mem = get_object_or_404(Memory, pk=pk)
        mem.is_approved = True
        mem.save()
    return redirect(request.META.get('HTTP_REFERER', 'index'))