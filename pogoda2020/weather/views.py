import requests
from django.shortcuts import render
from .models import City
from pogoda2020.forms import CityForm


def index(request):
    appid = '8ca97d571a55962890f59f4d8aba1a19'
    url = 'https://api.openweathermap.org/data/2.5/weather?q={}&units=metric&appid=' + appid

    if request.method == 'POST':
        form = CityForm(request.POST)
        form.save()

    form = CityForm()

    cities = City.objects.all()

    all_cities = []

    for city in cities:
        res = requests.get(url.format(city.name)).json()
        print(res)
        city_info = {
            'city': city.name,
            'temp': res["main"]["temp"],
            'pd':res["main"]["pressure"],
            'ff':res["main"]["humidity"],
            'vv':res["visibility"],
            'dd': res["wind"]["deg"],
            'nn': res["wind"]["speed"],
            'icon': res["weather"][0]["icon"]
        }

        all_cities.append(city_info)

    context = {
        'all_info': all_cities,
        'form': form
    }

    return render(request, 'weather/index.html', context)
