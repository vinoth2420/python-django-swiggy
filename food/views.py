from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def vegrice(request):
    return HttpResponse('<h1> i like vegrice more</h1>')

def nonveg(request):
    return HttpResponse('<h1> i like non foods also</h1>')

