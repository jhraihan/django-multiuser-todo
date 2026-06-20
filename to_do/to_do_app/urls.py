
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.signupViews, name='signup'),
    path('login/', views.loginViews, name='login'),
    path('', views.home),
    path('todopage/', views.todoViews, name='todopage'),
    path('edit_todo/<int:srno>', views.edit_todo, name='edit_todo'),
    path('delete_todo/<int:srno>', views.delete_todo),
    path('signout/', views.signout, name='signout'),
]