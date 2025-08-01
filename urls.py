from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name='index'),
    path('about', views.about, name='about'),
    path('loadmodel', views.loadmodel, name='loadmodel'),
    path("live", views.live, name='live'),
    path("result", views.loadmodel, name='results'),
]
