from django.contrib import admin
from .models import Lesson, Announcement, Memory


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('week', 'day', 'pair', 'subgroup', 'start_time', 'end_time', 'lesson_type', 'subject', 'room', 'teacher', 'status', 'note')
    list_filter = ('week', 'day', 'status')


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title', 'tag', 'pinned', 'created_at')
    list_filter = ('tag', 'pinned')


@admin.register(Memory)
class MemoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_date', 'created_at')
