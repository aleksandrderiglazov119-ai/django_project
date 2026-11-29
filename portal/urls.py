from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', auth_views.LoginView.as_view(template_name='portal/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('group/update/', views.update_group_info, name='update_group_info'),

    path('lesson/add/', views.add_lesson, name='add_lesson'),
    path('lesson/<int:pk>/edit/', views.edit_lesson, name='edit_lesson'),
    path('lesson/<int:pk>/status/<str:status>/', views.set_lesson_status, name='set_lesson_status'),
    path('lesson/<int:pk>/delete/', views.delete_lesson, name='delete_lesson'),

    path('announcement/add/', views.add_announcement, name='add_announcement'),
    path('announcement/<int:pk>/pin/', views.toggle_pin_announcement, name='toggle_pin_announcement'),
    path('announcement/<int:pk>/delete/', views.delete_announcement, name='delete_announcement'),
    path('announcement/<int:pk>/read/', views.toggle_read, name='toggle_read'),

    path('memories/add/', views.add_memory, name='add_memory'),
    path('memories/<int:pk>/delete/', views.delete_memory, name='delete_memory'),
    path('memories/<int:pk>/like/', views.toggle_like, name='toggle_like'),
    path('memories/<int:pk>/approve/', views.approve_memory, name='approve_memory'),
]