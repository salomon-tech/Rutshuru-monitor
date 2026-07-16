

```
# ⚡ Rutshuru Monitor

**Supervision intelligente des infrastructures télécoms en zones rurales**  
*Un outil open source pour surveiller et sécuriser vos sites 4G/5G isolés*

![Version](https://img.shields.io/badge/version-1.0-blue)
![Licence](https://img.shields.io/badge/licence-MIT-green)
![Django](https://img.shields.io/badge/Django-4.2-44B78B)
![Python](https://img.shields.io/badge/Python-3.11-3776AB)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3)

---

## 🌍 Pourquoi Rutshuru Monitor ?

Dans les régions rurales ou difficiles d’accès, les pylônes télécoms subissent des pannes d’énergie, des intrusions et une maintenance coûteuse. **Rutshuru Monitor** répond à ces défis en offrant une plateforme légère, auto-hébergeable, qui transforme un simple ordinateur en centre de télésupervision.

- **Résilience énergétique** : suivi en temps réel de la tension batterie, du niveau de carburant.
- **Sécurité physique** : détection d’ouverture de porte et alertes immédiates.
- **Réduction des coûts** : moins de déplacements inutiles grâce à un diagnostic à distance.
- **100% open source** : pas de dépendance à un cloud externe, liberté totale.

---

## ✨ Fonctionnalités

- **Tableau de bord** – vue globale de tous les sites, codes couleurs selon la criticité.
- **Détail site** – jauges, historique des 24h, graphiques de tension interactive.
- **API REST** – point de collecte pour les données des capteurs (ESP32, etc.).
- **Alertes intelligentes** – règles automatiques (batterie faible, intrusion, surchauffe).
- **Acquittement** – gestion des alertes en un clic.
- **Internationalisation** – français / anglais prêt à l’emploi.
- **Thème sombre / clair** – confort visuel et économie d’énergie.
- **Administration Django** – interface complète pour gérer sites, mesures, utilisateurs.

---

## 🛠️ Stack technique

| Backend | Frontend | Base de données | Déploiement |
|--------|----------|-----------------|--------------|
| Python 3.11, Django 4.2 | Bootstrap 5.3, Chart.js 4.4 | SQLite (prod-ready avec MySQL/PostgreSQL) | Serveur Django, compatible WSGI/ASGI |

---

## 📦 Installation (Ubuntu / Debian)

```bash
git clone https://github.com/votre-org/rutshuru-monitor.git
cd rutshuru-monitor
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

L'application est accessible sur `http://localhost:8000`. L'interface d'administration est sur `/admin`.

---

## 📡 Envoyer des données depuis un capteur

Envoyez un POST JSON à `/api/collecte/` :

```bash
curl -X POST http://localhost:8000/api/collecte/ \
  -H "Content-Type: application/json" \
  -d '{"site":"Kiwanja","volt":50.2,"temp":28.5,"porte":0,"mazout":80}'
```

Les alertes sont déclenchées automatiquement selon les seuils configurables.

---

## 🧪 Générer des données de test

```bash
python manage.py simuler_donnees
```

Cette commande remplit la base avec 7 jours de mesures aléatoires pour chaque site existant.

---

## 🌐 Traductions

Le projet est livré avec le français et l’anglais. Pour ajouter une langue :

1. `python manage.py makemessages -l <code>`
2. Traduisez les chaînes dans `locale/<code>/LC_MESSAGES/django.po`
3. `python manage.py compilemessages`

---

## 🤝 Contribuer

Les contributions sont les bienvenues !  
Consultez le fichier `CONTRIBUTING.md` (à venir) pour connaître les règles de codage et le processus de pull request.

Idées d’améliorations :
- Authentification multi-utilisateurs avec rôles
- Notifications par email / SMS / Telegram
- Export PDF/CSV des rapports
- Dashboard avec cartes (Leaflet)
- Support de MQTT pour les objets connectés

---

## ✊ Philosophie

> **"La fracture numérique ne se réduira pas avec des promesses, mais avec des outils concrets, libres et adaptés aux réalités du terrain."**

Rutshuru Monitor est un projet communautaire, né de la nécessité de rendre les réseaux ruraux plus fiables et plus sûrs, sans dépendre de solutions propriétaires coûteuses.

---

*Maintenu avec passion par une communauté de développeurs et de techniciens télécoms.*
```
