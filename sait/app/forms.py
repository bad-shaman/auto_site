from django.forms import ModelForm
from django.views.generic.edit import FormView
from django.contrib.auth.forms import UserCreationForm

# Опять же, спасибо django за готовую форму аутентификации.
from django.contrib.auth.forms import AuthenticationForm


# Функция для установки сессионного ключа.
# По нему django будет определять, выполнил ли вход пользователь.
from django.contrib.auth import login

from django.contrib.auth.hashers import make_password, check_password
from app.models import Post


class PostForm(ModelForm):
    class Meta:
        model = Post
        fields = "__all__"
        # exclude = ("author",)

    def clean_password(self):
        password = self.cleaned_data.get('password')
        password = make_password(password)
        return password


#
# class RegisterFormView(FormView):
#     form_class = UserCreationForm
#
#     # Ссылка, на которую будет перенаправляться пользователь в случае успешной регистрации.
#     # В данном случае указана ссылка на страницу входа для зарегистрированных пользователей.
#     success_url = "/login/"
#
#     # Шаблон, который будет использоваться при отображении представления.
#     template_name = "register.html"
#
#     def form_valid(self, form):
#         # Создаём пользователя, если данные в форму были введены корректно.
#         form.save()
#
#         # Вызываем метод базового класса
#         return super(RegisterFormView, self).form_valid(form)
#
#
#
# class LoginFormView(FormView):
#     form_class = AuthenticationForm
#
#     # Аналогично регистрации, только используем шаблон аутентификации.
#     template_name = "registration/login.html"
#
#     # В случае успеха перенаправим на главную.
#     success_url = "/"
#
#     def form_valid(self, form):
#         # Получаем объект пользователя на основе введённых в форму данных.
#         self.user = form.get_user()
#
#         # Выполняем аутентификацию пользователя.
#         login(self.request, self.user)
#         return super(LoginFormView, self).form_valid(form)



# class LogInForm(Form):
#     email = forms.EmailField(
#         label='E-mail',
#         required=True,
#         widget=forms.EmailInput(attrs={"class": 'form-control'}))
#     password = forms.CharField(
#         label='Пароль',
#         widget=forms.PasswordInput(attrs={'class': 'form-control'}))
#
#     def clean_email(self, *args, **kwargs):
#         email = self.cleaned_data.get('email')
#         password = self.cleaned_data.get('password')
#
#         if email and password:
#             qs = Subscriber.objects.filter(email=email)
#             if not qs.exists():
#                 raise forms.ValidationError(
#                     "Пользователя с таким и-мэйлом не существует ")
#             user = qs.first()
#             if not check_password(password, user.password):
#                 raise forms.ValidationError("Неверный пароль! ")
#         return email
#
#
# class SubscriberHiddenEmailForm(forms.ModelForm):
#     city = forms.ModelChoiceField(
#         label='Город', queryset=City.objects.all(),
#         widget=forms.Select(attrs={'class': 'form-control'}))
#     specialty = forms.ModelChoiceField(
#         label='Специальность', queryset=Specialty.objects.all(),
#         widget=forms.Select(attrs={'class': 'form-control'}))
#     password = forms.CharField(
#         label='Пароль',
#         widget=forms.PasswordInput(attrs={'class': 'form-control'}))
#     email = forms.EmailField(widget=forms.HiddenInput())
#     is_active = forms.BooleanField(
#         label='Получать рассылку?',
#         required=False, widget=forms.CheckboxInput())
#
#     class Meta:
#         model = Subscriber
#         fields = ('email', 'city', 'specialty', 'password', 'is_active')
#
#     def clean_password(self):
#         password = self.cleaned_data.get('password')
#         password = make_password(password)
#         return password
#
#
# class ContactForm(forms.Form):
#     email = forms.EmailField(
#         label='E-mail', required=True,
#         widget=forms.EmailInput(attrs={"class": 'form-control'}))
#     city = forms.CharField(
#         label='Город', required=True,
#         widget=forms.TextInput(attrs={'class': 'form-control'}))
#     specialty = forms.CharField(
#         label='Специальность', required=True,
#         widget=forms.TextInput(attrs={'class': 'form-control'}))
#
#
# class TokenForm(forms.Form):
#     email = forms.EmailField(widget=forms.HiddenInput())
#     token = forms.CharField(widget=forms.HiddenInput())
