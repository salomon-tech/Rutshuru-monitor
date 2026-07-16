# supervision/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('site/<int:site_id>/', views.detail_site, name='detail_site'),
    path('api/collecte/', views.api_collecte, name='api_collecte'),
    path('alerte/<int:alerte_id>/acquitter/', views.acquitter_alerte, name='acquitter_alerte'),
    path('historique/<int:site_id>/', views.historique_json, name='historique_json'),
]