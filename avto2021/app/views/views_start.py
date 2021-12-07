from django.http import HttpResponseRedirect
from django.urls import reverse_lazy
from django.http import request
from django.shortcuts import render
from django.template.loader import get_template
def start(request):
    # template=get_template('base_start.html')
    # return  HttpResponseRedirect(reverse_lazy(''))
    return  render (request,'base_start.html')