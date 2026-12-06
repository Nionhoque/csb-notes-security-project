from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path("login/", auth_views.LoginView.as_view(template_name='notes/login.html'), name='login'),
    path("logout/", auth_views.LogoutView.as_view(), name='logout'),
    path("register/", views.register, name="register"),
     path("note/add/", views.add_note, name="add_note"),
    path("note/<int:note_id>/", views.note_detail, name="note_detail"),
    path("search/", views.search, name="search"),
    path("note/<int:note_id>/delete/", views.delete_note, name="delete_note"),
]
