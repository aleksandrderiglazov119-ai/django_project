from dataclasses import field, fields
from django import forms
from .models import Lesson, Announcement, Memory, GroupInfo


class GroupInfoForm(forms.ModelForm):
    class Meta:
        model = GroupInfo
        fields = ['name', 'faculty']

class LessonForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = ['week', 'day', 'pair', 'subgroup', 'start_time', 'end_time', 'lesson_type', 'subject', 'room', 'teacher', 'status', 'note']


class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        fields = ['title', 'body', 'tag', 'pinned']


class MemoryForm(forms.ModelForm):
    class Meta:
        model = Memory
        fields = ['title', 'event_date', 'description', 'image']