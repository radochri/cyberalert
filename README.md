# 🕵️ CyberAlert

Écran d'information à cinq vues, dérivé de [CyberWatch](https://github.com/radochri/artefact). Page statique, sans installation.
Adresse : `https://radochri.github.io/cyberalert/`

## Profils

Le visiteur choisit son profil dans le bandeau fixe en haut de page. Son choix est mémorisé par son navigateur.

| Profil | Vues | Lien direct |
|---|---|---|
| Utilisateur | Fuites, Phishing, Pannes | `#utilisateur` |
| IT | CVE, Échéances | `#it` |
| Les deux (par défaut) | Les cinq | `#tout` |

**Alternance** fait défiler les vues du profil choisi (écrans de 1100 pixels de large et plus).
Liens directs vers une vue : `#fuites`, `#phishing`, `#pannes`, `#cve`, `#echeances`.
Pour modifier la répartition : constante `P` dans `index.html`.

## Langues

Français (langue de base), néerlandais et anglais, au choix dans le bandeau. Le choix est mémorisé par le navigateur.
Lien direct : `?lang=nl` ou `?lang=en`, à placer avant le `#`, par exemple `/?lang=nl#it`.
Les traductions sont dans `langues.js`. Un texte absent de ce fichier, comme un nouveau scénario de phishing, s'affiche en français.
Après une modification de `langues.js`, augmenter le numéro `langues.js?v=1` dans `index.html`.

## Données

La page lit toutes les 10 minutes les fichiers du dépôt `artefact`, où se font les actualisations :
`fuites.txt`, `phishing.txt`, `cve.json`, `alertes.json`, `echeances.json`.
Les fichiers du même nom présents ici sont une copie de secours, utilisée si `artefact` est injoignable.
Les pannes sont interrogées en direct par le navigateur, toutes les 2 minutes.

Sources : FrenchBreaches, Safeonweb, police et presse, IBPT, NVD (miroir fkie-cad), CISA KEV, FIRST EPSS, CERT-FR,
endoflife.date, pages d'état des éditeurs, GeoCables.
