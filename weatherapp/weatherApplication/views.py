from django.contrib import messages
from django.shortcuts import render
import requests
import datetime


def home(request):
    if 'city' in request.POST:
        city= request.POST['city']
    else:
        city='Kathmandu'
    url =f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=7b8fa52bb3e3ce8a9525b432f301bc71'
    PARAMS = {'units': 'metric'}
    try:
        response = requests.get(url, params=PARAMS)
        data = response.json()
        description = data['weather'][0]['description']
        icon=data['weather'][0]['icon']
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        day =datetime.date.today()
        
        return render(request,'weatherapp/index.html', {'data': data, 'description': description, 'icon': icon, 'temperature': temperature, 'humidity': humidity, 'day': day, 'exception_ocurred': False})
    except:
        exception_ocurred=True
        messages.error(request, 'City not found. Please enter a valid city name.')
        day=datetime.date.today()
        return render(request,'weatherapp/index.html', {'exception_ocurred': exception_ocurred, 'day': 'wrong', 'city': city, 'data': 'you missed', 'description': 'mistake', 'icon': 'galti', 'temperature': 'error', 'humidity': 'wrong'})
    
# Create your views here.
