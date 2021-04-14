from django.http import HttpResponseRedirect
from django.http import HttpResponseRedirect
from django.views.generic.base import View
from django.views.generic.edit import FormView
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout

from django.views.generic.base import View
from django.contrib.auth import logout
from django.views.generic import ListView, DetailView, CreateView
from django.urls import  reverse
from .models import Post
from .forms import PostForm

class BlogListView(ListView):
    model = Post
    template_name = 'home.html'
class AddBlog(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'add.html'
    def get_success_url(self): # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse('home')
class BlogDetailView(DetailView): # новое
    model = Post
    template_name = 'post_detail.html'
    context_object_name = "post"
    def get_success_url(self): # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse('home')




class RegisterFormView(FormView):
    form_class = UserCreationForm
    success_url = "/login/"
    template_name = "register/register.html"

    def form_valid(self, form):
        form.save()
        return super(RegisterFormView, self).form_valid(form)


class LoginFormView(FormView):
    form_class = AuthenticationForm
    template_name = "register/login.html"
    success_url = "/"

    def form_valid(self, form):
        self.user = form.get_user()
        login(self.request, self.user)
        return super(LoginFormView, self).form_valid(form)


class LogoutView(View):
    def get(self, request):
        logout(request)
        return HttpResponseRedirect("/")
