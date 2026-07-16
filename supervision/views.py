from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Max
from .models import Site, Mesure, Alerte
import json

# ---------------------- Dashboard ----------------------
def dashboard(request):
    """Affiche la liste des sites avec leur dernier état."""
    sites = Site.objects.all()
    # Récupérer la dernière mesure de chaque site (id max)
    dernieres_mesures = Mesure.objects.filter(
        id__in=Mesure.objects.values('site').annotate(max_id=Max('id')).values('max_id')
    )
    mesure_dict = {m.site_id: m for m in dernieres_mesures}
    for site in sites:
        site.derniere_mesure = mesure_dict.get(site.id)
    return render(request, 'supervision/dashboard.html', {'sites': sites})

# ---------------------- Détail d’un site ----------------------
def detail_site(request, site_id):
    """Page détaillée d’un site avec jauge, graphique et alertes."""
    site = get_object_or_404(Site, pk=site_id)
    mesures = site.mesures.all()[:100]           # 100 dernières mesures
    alertes = site.alertes.filter(acquittee=False)
    derniere_mesure = mesures.first()            # la plus récente
    return render(request, 'supervision/detail.html', {
        'site': site,
        'mesures': mesures,
        'alertes': alertes,
        'derniere_mesure': derniere_mesure,
    })

# ---------------------- API collecte (ESP32) ----------------------
@csrf_exempt  # on désactive CSRF pour l’API (à sécuriser plus tard)
def api_collecte(request):
    """
    Reçoit un POST JSON de l’ESP32, enregistre la mesure et génère
    automatiquement les alertes.
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            site = Site.objects.get(nom=data['site'])
            mesure = Mesure.objects.create(
                site=site,
                tension_batterie=data['volt'],
                temperature=data['temp'],
                porte_ouverte=data.get('porte', 0) == 1,
                niveau_mazout=data.get('mazout', 0),
                statut_ipsec='OK'  # À adapter si l'ESP32 l'envoie
            )
            # Alertes automatiques (règles métier)
            if mesure.tension_batterie < 48.0:
                Alerte.objects.create(site=site, type_alerte='BATTERIE FAIBLE',
                    message=f"Tension {mesure.tension_batterie} V")
            if mesure.porte_ouverte:
                Alerte.objects.create(site=site, type_alerte='INTRUSION',
                    message="Porte armoire ouverte")
            if mesure.temperature > 45:
                Alerte.objects.create(site=site, type_alerte='TEMPÉRATURE ÉLEVÉE',
                    message=f"{mesure.temperature} °C")
            return JsonResponse({'status': 'ok'})
        except Site.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Site inconnu'}, status=404)
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'method not allowed'}, status=405)

# ---------------------- Acquitter une alerte ----------------------
@csrf_exempt
def acquitter_alerte(request, alerte_id):
    """Marque une alerte comme traitée (appel AJAX)."""
    if request.method == 'POST':
        Alerte.objects.filter(pk=alerte_id).update(acquittee=True)
        return JsonResponse({'status': 'ok'})
    return JsonResponse({'status': 'error'}, status=400)

# ---------------------- Historique JSON pour Chart.js ----------------------
def historique_json(request, site_id):
    """Renvoie les mesures des dernières 24 heures au format JSON."""
    mesures = Mesure.objects.filter(site_id=site_id).order_by('date_heure')[:288]  # 5 min * 288 = 24h
    data = [{'date': m.date_heure.strftime('%Y-%m-%d %H:%M'), 'tension': float(m.tension_batterie)} for m in mesures]
    return JsonResponse(data, safe=False)