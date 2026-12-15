from django.shortcuts import render, HttpResponse

def home(request):
    return HttpResponse('hey this is my django server')

# Create your views here.
