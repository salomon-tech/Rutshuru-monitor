from django.contrib import admin

from django.contrib import admin
from .models import Site, Mesure, Alerte

@admin.register(Site)
class SiteAdmin(admin.ModelAdmin):
    list_display = ('nom', 'localisation', 'operateur')

@admin.register(Mesure)
class MesureAdmin(admin.ModelAdmin):
    list_display = ('site', 'date_heure', 'tension_batterie', 'temperature', 'porte_ouverte')
    list_filter = ('site',)

@admin.register(Alerte)
class AlerteAdmin(admin.ModelAdmin):
    list_display = ('site', 'date_heure', 'type_alerte', 'acquittee')
    list_filter = ('acquittee',)