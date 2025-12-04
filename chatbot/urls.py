from django.urls import path
from . import views

urlpatterns = [
    path('', views.chatbot_view, name='chatbot'),
    path('api/chat/', views.chat_api, name='chat_api'),
    path('admin/login/', views.admin_login, name='admin_login'),
    path('admin/logout/', views.admin_logout, name='admin_logout'),
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/course/add/', views.add_course, name='add_course'),
    path('admin/course/<int:course_id>/edit/', views.edit_course, name='edit_course'),
    path('admin/course/<int:course_id>/delete/', views.delete_course, name='delete_course'),
    path('admin/import/', views.import_courses, name='import_courses'),
    path('admin/import-communications/', views.import_communications, name='import_communications'),
]
