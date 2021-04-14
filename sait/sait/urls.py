
from django.contrib import admin
from django.urls import path, include  # новое изменение

urlpatterns = [


    #path('accounts/login', include('django.contrib.auth.urls')), # Добавили новый маршру

    path('admin/', admin.site.urls),
    path('', include('app.url')),  # новое изменение
]