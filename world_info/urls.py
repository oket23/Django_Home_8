from django.urls import path
from . import views

app_name = 'world_info'
urlpatterns = [
    path('list/', views.country_list, name='country_list'),
    path('regions/', views.region_list, name='region_list'),
    path('lang/', views.countries_by_language, name='lang_filter'),
    path('<str:alpha2code>/', views.country_detail, name='country_detail'),
]