# CyberAlert.be

Écran d'information à six vues, dérivé de [CyberWatch](https://github.com/radochri/artefact) et indépendant de lui. Page statique, sans installation.
Adresse : `https://cyberalert.be/`

## Profils

Le visiteur choisit son profil dans le bandeau fixe en haut de page. Son choix est mémorisé par son navigateur.

| Profil | Vues | Lien direct |
|---|---|---|
| Internaute | Incidents BE, Phishing, Fakenews, Incidents ENO | `#internaute` |
| ICT | Veille, Pannes, CVE, Échéances | `#ict` |
| Les deux (par défaut) | Les sept | `#tout` |

**Alternance** fait défiler les vues du profil choisi (écrans de 1100 pixels de large et plus).
Liens directs vers une vue : `#incidents` (ou `#fuites`), `#incidents-eno`, `#incidents-fr`, `#incidents-lu`, `#incidents-nl`, `#incidents-de`, `#incidents-uk`, `#phishing`, `#pannes`, `#cve`, `#echeances`, `#veille`.
Pour modifier la répartition : constante `P` dans `index.html`.

## Langues

Français (langue de base), néerlandais et anglais, au choix dans le bandeau. Le choix est mémorisé par le navigateur.
Lien direct : `?lang=nl` ou `?lang=en`, à placer avant le `#`, par exemple `/?lang=nl#ict`.
Les traductions sont dans `langues.js`. Un texte absent de ce fichier, comme un nouveau scénario de phishing, s'affiche en français.
Après une modification de `langues.js`, augmenter le numéro `langues.js?v=2` dans `index.html`.

## Données

| Vue | Fichier | Actualisation |
|---|---|---|
| Incidents BE | `fuites.txt` | GitHub Actions, toutes les heures (`outils/maj_fuites.py`, flux RSS de FrenchBreaches) |
| Incidents ENO (France) | `fuites_fr.txt` | GitHub Actions, toutes les heures (`outils/maj_fuites.py`, même flux, 90 derniers jours) |
| Incidents ENO (France) | `bonjour.txt` | GitHub Actions, toutes les heures (`outils/maj_bonjour.py`, dépôt de Bonjour la fuite, licence MIT, voir `LICENCE_bonjour-la-fuite.txt`) |
| Incidents ENO (LU, NL, DE, UK) | `eno_*.txt` | GitHub Actions, toutes les heures (`outils/maj_eno.py`, fichiers CSV de [FM CyberSecurity](https://fmcybersecurity.com/en/insights/attacks/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), secteurs et types traduits) |
| Incidents BE | `tracker.txt` | GitHub Actions, toutes les heures (`outils/maj_tracker.py`, données du Belgium Breach Tracker, doublons rapprochés de `fuites.txt`) |
| CVE | `cve.json` | GitHub Actions, toutes les 3 heures (`outils/maj_cve.py`) ; la boîte à outils est un texte fixe d'`index.html` |
| Alertes CERT-FR | `alertes.json` | GitHub Actions, toutes les 3 heures (`outils/maj_alertes.py`) |
| Échéances | `echeances.json` | GitHub Actions, toutes les 3 heures (`outils/maj_echeances.py`) |
| Phishing | `phishing.txt` | GitHub Actions, toutes les heures (`outils/maj_phishing.py`, flux RSS de Safeonweb) ; ajouts à la main possibles |
| Fakenews | `fakenews.txt` | GitHub Actions, toutes les heures (`outils/maj_fakenews.py`, flux RSS de Faky, RTBF, et des Surligneurs) ; les conseils et les sites de référence sont un texte fixe d'`index.html` et de `langues.js` |
| Veille | `veille.txt` | GitHub Actions, toutes les heures (`outils/maj_veille.py`, flux RSS de ZATAZ, SecurityWeek, ITdaily et IT-Connect) |
| Pannes | aucun | En direct par le navigateur, toutes les 2 minutes |

Le programme GitHub est lancé chaque heure (h:05) par une tâche [cron-job.org](https://cron-job.org), avec une clé GitHub limitée à ce dépôt (permission **Actions**) et à renouveler avant son expiration. L'horaire interne d'`actualisation.yml` (h:17 et h:47), irrégulier, sert de secours.

La page relit ces fichiers toutes les 10 minutes. La « prochaine mise à jour » affichée est calculée par `suite()` dans `index.html` : à adapter si l'horaire de cron-job.org change. À la main : **Actions → Actualisation des données → Run workflow**.

Liste complète des sources, par catégorie : [`sources_flux.txt`](sources_flux.txt).

Le nombre de vues vient du service gratuit Abacus (`abacus.jasoncameron.dev`), compteur `cyberalert.be/vues` : une fois par onglet ouvert, toutes langues et rubriques confondues.

## Licence

Code : © 2026 Christophe Radoux, licence [GPL-3.0](LICENSE). Vous pouvez l'utiliser, le modifier et le diffuser ;
une version modifiée que vous diffusez doit rester sous GPL-3.0, avec son code source.

Cette licence ne couvre pas les données : elles restent soumises aux conditions de leurs sources (`sources_flux.txt`).

Codage réalisé par Claude (Anthropic), à partir des demandes et des sources de Christophe Radoux.
