from django.urls import path
from .views import home
# from.views * garyo bhane views bhitra ko sab import huncha
urlpatterns = [
    path('',home, name='home'),
]