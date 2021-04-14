from django.urls import path
from django.conf.urls import url
from django.contrib import admin
from django.views.generic import TemplateView
from django.contrib.auth.views import LoginView, LogoutView
from .views import BlogListView, BlogDetailView,AddBlog
from .views import RegisterFormView, LogoutView, LoginFormView

urlpatterns = [
    # path('log/', LoginView.as_view(), name='login'),  # Добавили новый маршру
    # path('logout/', LogoutView.as_view(), name='logout'),
    #
    # path('register/', RegisterFormView.as_view(),name='register'),

    # path('', TemplateView.as_view(template_name='register/index.html'),name='index'),
    path('register/', RegisterFormView.as_view(),name='register'),
    path('login/', LoginFormView.as_view(),name='login'),
    path('logout/', LogoutView.as_view(),name='logout'),


    path('', BlogListView.as_view(), name='home'),
    path('add/', AddBlog.as_view(), name="add_post"),
    path('post/<int:pk>/', BlogDetailView.as_view(), name='detail_post_url'),
]