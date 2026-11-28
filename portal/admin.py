from django.contrib import admin
from .models import Lesson, Announcement, Memory


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('day', 'pair', 'week', 'subject', 'lesson_type', 'room', 'status')
    list_filter = ('week', 'day', 'status')


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title', 'tag', 'pinned', 'created_at')
    list_filter = ('tag', 'pinned')


@admin.register(Memory)
class MemoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_date', 'created_at')
