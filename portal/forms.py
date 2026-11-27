from dataclasses import field, fields
from django import forms
from .models import Lesson, Announcement, Memory


class LessonForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = ['week', 'day', 'pair', 'lesson_type', 'subject', 'room', 'teacher']


class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        fields = ['title', 'body', 'tag', 'pinned']


class MemoryForm(forms.ModelForm):
    class Meta:
        model = Memory
        fields = ['title', 'event_date', 'description', 'image']