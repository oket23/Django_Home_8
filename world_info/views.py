from django.shortcuts import render
from django.conf import settings
import requests

API_KEY = "45048a273d536905add61ac0df4f83b7"
BASE_URL = 'http://api.countrylayer.com/v2/'

def country_list(request):
    url = f"{BASE_URL}all?access_key={API_KEY}"
    try:
        response = requests.get(url)
        countries = response.json()
    except Exception as e:
        print(f'Error: {e}')

    return render(request, 'world_info/country_list.html',
                  {'countries': countries})

def region_list(request):
    url = f"{BASE_URL}all?access_key={API_KEY}"
    response = requests.get(url)
    data = response.json()

    regions = sorted(list(set(country['region'] for country in data if country['region'])))

    return render(request, 'world_info/region_list.html', {'regions': regions})

def country_detail(request, alpha2code):
    url = f"{BASE_URL}alpha/{alpha2code}?access_key={API_KEY}"
    try:
        response = requests.get(url)
        country = response.json()
    except:
        country = None

    return render(request, 'world_info/country_detail.html', {'country': country})

def countries_by_language(request):
    lang_code = request.GET.get('lang', 'en')
    url = f"{BASE_URL}lang/{lang_code}?access_key={API_KEY}"
    response = requests.get(url)
    countries = response.json()

    return  render(request, 'world_info/lang_filter.html',
                   {'current_lang':lang_code, 'countries': countries})
