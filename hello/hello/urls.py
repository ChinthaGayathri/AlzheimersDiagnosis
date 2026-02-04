from django.contrib import admin
from django.urls import path
from zudio.views import hello,hai

urlpatterns = [
    path('hello/', hello),
    path('hai/', hai)
]