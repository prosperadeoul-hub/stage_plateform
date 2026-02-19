from django.urls import path
from . import views

urlpatterns = [
    path('offres/', views.offre, name='offre'),
]