from django.db import models

from django.db import models

class Site(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    localisation = models.CharField(max_length=200, blank=True)
    operateur = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.nom

class Mesure(models.Model):
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='mesures')
    date_heure = models.DateTimeField(auto_now_add=True)
    tension_batterie = models.DecimalField(max_digits=5, decimal_places=2, help_text="Volts")
    temperature = models.DecimalField(max_digits=4, decimal_places=1, help_text="°C")
    porte_ouverte = models.BooleanField(default=False)
    niveau_mazout = models.IntegerField(help_text="Pourcentage")
    statut_ipsec = models.CharField(
        max_length=10,
        choices=[('OK','OK'), ('DOWN','DOWN'), ('INCONNU','INCONNU')],
        default='INCONNU'
    )

    class Meta:
        ordering = ['-date_heure']

    def __str__(self):
        return f"{self.site.nom} - {self.date_heure}"

class Alerte(models.Model):
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='alertes')
    date_heure = models.DateTimeField(auto_now_add=True)
    type_alerte = models.CharField(max_length=100)
    message = models.TextField(blank=True)
    acquittee = models.BooleanField(default=False)

    class Meta:
        ordering = ['-date_heure']

    def __str__(self):
        return f"{self.type_alerte} - {self.site.nom}"