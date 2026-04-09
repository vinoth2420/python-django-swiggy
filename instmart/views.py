from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def rice(request):
    return HttpResponse('rice is important for make food')

def vegetable(request):
    return HttpResponse('vegetable are also important to make a food')

