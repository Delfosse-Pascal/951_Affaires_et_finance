# Affaires & Finance — Galerie statique hors-ligne

<!-- bloc-github:debut -->
> 📦 **Dépôt GitHub de la collection « 951_Affaires_et_finance »** — fichiers texte uniquement ; les médias restent sur le site.

- 🌐 **Site en ligne** : <https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/951_Affaires_et_finance/index.html>
- 💾 **En local** : copiez le dossier complet (avec les médias) et double-cliquez sur `index.html`.

## 📁 Contenu du dossier

| Dossier | Contenu (premier niveau) |
|---|---|
| racine | HTML : 2 · code : 1 · sous-dossiers (non versionnés) : 2 |
| `image/` | sous-dossiers (non versionnés) : 10 |
| `musique/` | HTML : 1 · audio : 7 |

## 🚫 Ce que ce dépôt GitHub contient (et ne contient pas)

- Seuls les **fichiers texte** (HTML, CSS, JS, JSON, Markdown, TXT, scripts) de la racine et des sous-dossiers directs sont versionnés, 10 Mo maximum par fichier.
- **Ne sont pas versionnés** : images, audio, vidéos, polices, curseurs, PDF et ebooks, archives, exécutables, ainsi que tous les sous-dossiers de 2e niveau et plus.
- Un clone du dépôt ne contient donc pas les médias : la consultation complète se fait en ligne ou avec une copie locale du dossier.
<!-- bloc-github:fin -->


Site HTML/CSS/JS pur, sans framework. Conçu pour une consultation **hors-ligne** directe depuis le système de fichiers (`file://`).

## Ouvrir le site

1. Ouvrir le fichier `index.html` situé à la racine du dossier `951_Affaires_et_finance` dans un navigateur récent (Chrome, Firefox, Edge).
2. Aucune connexion Internet n'est requise. Les ressources distantes (feuilles de style et scripts externes) sont injectées mais leur échec est silencieux : la page reste pleinement fonctionnelle.

## Structure du site

```
951_Affaires_et_finance/
├── index.html                  ← page d'accueil principale
├── player.html                 ← lecteur audio popup (fenêtre indépendante)
├── README.md                   ← ce fichier
├── _generate.py                ← générateur (utilitaire, non requis pour la consultation)
├── image/
│   ├── Affaires_et_finance_01/
│   │   ├── index.html          ← page 1 (50 vignettes)
│   │   ├── page-2.html         ← page 2 (50 vignettes)
│   │   └── *.gif               ← médias originaux
│   ├── Affaires_et_finance_02/
│   │   ├── index.html
│   │   ├── page-2.html
│   │   └── *.gif
│   ├── ... (10 planches au total)
│   └── Affaires_et_finance_10/
│       ├── index.html          ← 48 vignettes, une seule page
│       └── *.gif
└── musique/
    ├── index.html              ← galerie audio
    └── *.mp3                   ← 7 morceaux
```

## Fonctionnalités

### Barre d'outils (en haut, centrée)

| Bouton | Rôle |
|--------|------|
| **Musique** | Ouvre le lecteur audio dans une fenêtre popup indépendante. Cette fenêtre survit aux changements de page : la musique continue. |
| **A Police** | Cycle entre cinq polices : calligraphique (par défaut), Georgia, Courier, Trebuchet, Palatino. Le choix est mémorisé. |
| **Accueil** | Retour à la page d'accueil racine. |
| **Mode** | Bascule entre thème clair et thème sombre. Le choix est mémorisé. |

Les préférences (thème, police, dernière piste musicale) sont conservées dans `localStorage` du navigateur.

### Menu social

Cinq liens externes (Pinterest, Flickr, Tumblr, X, YouTube), centrés en haut de chaque page. Ils nécessitent une connexion Internet pour s'ouvrir mais n'affectent pas le fonctionnement local.

### Galeries

- **Grille adaptative** : les vignettes s'organisent automatiquement selon la largeur de l'écran.
- **Lightbox** : cliquer sur une vignette ouvre l'image en plein écran.
  - Touche `Échap` ou clic à l'extérieur pour fermer.
  - Flèches `←` / `→` pour naviguer entre les images.
- **Métadonnées** : nom du fichier et taille en kilo-octets ou méga-octets affichés sous chaque vignette.
- **Pagination** : les dossiers contenant plus de 50 médias sont scindés en plusieurs pages reliées par une navigation explicite (Précédent / numéros / Suivant).

### Lecteur musique

Cliquer sur le bouton **Musique** ouvre une fenêtre popup contenant :

- Lecteur audio HTML5 standard.
- Liste cliquable des sept pistes disponibles.
- Boutons Précédent / Suivant et case à cocher **boucle**.
- Lecture automatique de la piste suivante à la fin.
- Mémorisation de la piste en cours entre deux ouvertures.

Important : autoriser les fenêtres popup pour `file://` dans votre navigateur si elles sont bloquées.

## Charte visuelle

- **Couleurs** : beige papier, encre noire/brune, accents brun chaud.
- **Motifs** : papier froissé, colonnes typographiques vintage, tampons décoratifs, titres ombrés.
- **Animations** : transitions courtes (fondus, légère rotation au survol), pas d'excès.
- **Variation par page** : la disposition diffère légèrement d'une page à l'autre (alternance d'effet papier froissé).

## Ressources externes

Les pages incluent des références vers `https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/` :

- `style.css`, `basedusite.css` (feuilles supplémentaires)
- `script.js`, `menu.js` (scripts complémentaires)
- favicons

Ces ressources sont chargées si Internet est disponible, mais une **feuille de style et un script intégrés** garantissent un rendu et un comportement complets en mode hors-ligne. L'attribut `onerror="this.remove()"` est utilisé sur chaque balise concernée pour qu'un échec de chargement soit silencieux.

## Notes curseurs

Le projet actuel ne contient pas de dossier de curseurs `.cur` / `.ani`. Si un tel dossier est ajouté ultérieurement, relancer `_generate.py` pour produire automatiquement une page d'installation dédiée :

- Lister chaque fichier curseur.
- Documenter la procédure d'installation Windows : `Paramètres → Périphériques → Souris → Options supplémentaires de la souris → Pointeurs`.
- Indiquer **Clic droit → Enregistrer sous** pour télécharger un curseur.

## Régénérer le site

Le script Python `_generate.py` reconstruit toutes les pages à partir des dossiers présents :

```powershell
python _generate.py
```

Aucune dépendance externe n'est requise (bibliothèque standard uniquement). Il faut relancer le script après tout ajout, suppression ou renommage de média.

## Compatibilité

Testé pour : Chrome ≥ 90, Firefox ≥ 88, Edge ≥ 90. Les fonctions utilisées sont standard : CSS Grid, `clip-path`, `localStorage`, `window.open`, événements clavier.

## Récapitulatif

- **22 pages HTML** générées (1 racine + 1 lecteur + 19 pages images + 1 page musique).
- **9 dossiers d'images de 100 GIFs** paginés en 2 pages chacun.
- **1 dossier de 48 GIFs** en une seule page.
- **1 dossier musical** de 7 morceaux MP3.
- **0 lien brisé** détecté.
- **0 page orpheline** : chaque page est atteignable depuis l'accueil.
