from django.shortcuts import render
from django.contrib.auth.decorators import login_required
@login_required
def dashboard(request):
    return render(request,'dashboard.html',{'section': 'dashboard'})


# from django.http import HttpResponse
# from django.shortcuts import render
# from django.contrib.auth import authenticate, login
# from app.forms.form_auth import LoginForm
# def user_login(request):
#     if request.method == 'POST':
#         form = LoginForm(request.POST)
#         if form.is_valid():
#             cd = form.cleaned_data
#             user = authenticate(request, username=cd['username'],password=cd['password'])
#         if user is not None:
#             if user.is_active:
#                 login(request, user)
#                 return HttpResponse('Аутонтификация проведена')
#             else:
#                 return HttpResponse('Отключено account')
#         else:
#             return HttpResponse('Неверный login')
#     else:
#         form = LoginForm()
#     return render(request, 'login.html', {'form': form})
