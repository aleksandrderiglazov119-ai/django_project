from django.urls import URLPattern, path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('lesson/add/', views.add_lesson, name='add_lesson'),
    path('lesson/<int:pk>/status/', views.cycle_lesson_status, name='cycle_lesson_status'),
    path('announcement/add/', views.add_announcement, name='add_announcement'),
    path('announcement/<int:pk>/read/', views.toggle_read, name='toggle_read'),
    path('memories/add/', views.add_memory, name='add_memory'),
    path('memories/<int:pk>/like/', views.toggle_like, name='toggle_like'),
    path('api/lessons/add/', views.add_lesson_ajax, name='add_lesson_ajax'),
    path('api/announcements/add/', views.add_announcement_ajax, name='add_announcement_ajax'),
]