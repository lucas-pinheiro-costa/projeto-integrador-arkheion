from django.urls import path
from . import views

urlpatterns=[
    path('', views.IndexView.as_view(), name='index'),
    path('personagens',views.PersonagensView.as_view(),name='personagens'),
]