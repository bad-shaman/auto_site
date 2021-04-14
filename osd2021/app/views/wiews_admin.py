from django.http import HttpResponse
from django.shortcuts import redirect

def redirectr_sait(request):
    return  redirect("list_sait_url", permanent=True)
