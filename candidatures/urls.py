from django.urls import path
from . import views

urlpatterns = [
    path('postuler/<int:offre_id>/', views.postuler, name='postuler'),
    path('mes_candidatures/', views.mes_candidatures, name='mes_candidatures'),
]