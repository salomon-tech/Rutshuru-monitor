# supervision/management/commands/simuler_donnees.py
from django.core.management.base import BaseCommand
from supervision.models import Site, Mesure, Alerte
from datetime import datetime, timedelta
import random

class Command(BaseCommand):
    help = 'Génère des mesures simulées pour les 7 derniers jours'

    def handle(self, *args, **kwargs):
        sites = Site.objects.all()
        if not sites.exists():
            self.stdout.write(self.style.ERROR("Aucun site. Créez d'abord des sites via l'admin."))
            return

        debut = datetime.now() - timedelta(days=7)
        intervalle = timedelta(minutes=30)
        for site in sites:
            temps = debut
            while temps <= datetime.now():
                tension = round(random.uniform(46.5, 54.2), 2)
                temp = round(random.uniform(25.0, 38.0), 1)
                porte = random.choice([True, False, False, False])  # 25% de chances ouverte
                mazout = random.randint(30, 100)
                Mesure.objects.create(
                    site=site,
                    date_heure=temps,
                    tension_batterie=tension,
                    temperature=temp,
                    porte_ouverte=porte,
                    niveau_mazout=mazout,
                    statut_ipsec='OK'
                )
                if porte:
                    Alerte.objects.create(site=site, type_alerte='INTRUSION',
                        message=f"Porte ouverte à {temps.strftime('%H:%M')}")
                if tension < 48.0:
                    Alerte.objects.create(site=site, type_alerte='BATTERIE FAIBLE',
                        message=f"Tension {tension}V")
                temps += intervalle
        self.stdout.write(self.style.SUCCESS("Données simulées générées avec succès."))