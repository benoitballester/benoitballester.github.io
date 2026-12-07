# Research Lab

Version originale du [modèle Research Lab](https://research-lab.edaoud.com/), issu du dépôt [ericdaat/research-lab-website](https://github.com/ericdaat/research-lab-website).
Le design du modèle est conservé ; les textes et les publications proviennent de `../lab-website-template`. Les dépendances Jekyll récentes et Docker sont conservés pour le lancement sur ton Mac.

## Démarrer en local

Ouvre **Docker Desktop**, puis lance dans un terminal :

```bash
cd /Users/benoit/work/siteweb/research-lab-website
bash .docker/run.sh
```

Attends que Jekyll annonce le démarrage du serveur, puis ouvre **http://localhost:4001/**.
Le premier lancement construit l'image et installe les dépendances. Tu n'as pas besoin d'installer Ruby ou Bundler sur macOS.

Les modifications des sources sont partagées avec Docker : enregistre un fichier puis actualise le navigateur. Redémarre le serveur après une modification de `_config.yml`.

Pour arrêter le serveur, utilise **Ctrl+C** dans son terminal, ou :

```bash
docker stop regulatory-research-lab
```

Pour le redémarrer, relance `bash .docker/run.sh`.
Si un ancien conteneur tourne encore après la restauration du modèle, arrête-le avant de relancer cette commande.

Pour utiliser un autre port :

```bash
PORT=4002 bash .docker/run.sh
```

Ouvre alors http://localhost:4002/.

## Modifier le contenu

| Élément | Fichier ou dossier |
| --- | --- |
| Nom, description, email, adresse du site | `_config.yml` |
| Accueil | `_pages/home.md` |
| Recherche | `_pages/research.md` |
| Membres actuels et alumni | `_data/team.yaml` |
| Publications, prépublications, code et données | `_data/citations.yaml` |
| Actualités | `_data/news.yml` |
| Offres | `_pages/openings.md` |
| Images | `images/` |
| Menu et pied de page | `_includes/` |
| Structure des pages | `_layouts/` |
| Styles | `_sass/` et `css/` |

Le dossier `_site/` est généré automatiquement : modifie les sources plutôt que ce dossier.

Le logo du pied de page est `images/logo/coding-regulation-100.png` (proposition 1), sur fond transparent en **100 × 100 px**. Le dessin reste centré horizontalement et verticalement. Les trois propositions originales, leur comparaison et les prompts de génération sont conservés dans `_design/logo-proposals/`. Ce dossier d'archives est ignoré par Jekyll et ne fait pas partie du site publié ; ouvre `compare.html` dans ce dossier pour revoir les trois options.

La version centrée `images/logo/coding-regulation-150.png` est obtenue par un recadrage carré de 998 × 998 px à partir du point (100, 160) de `images/logo/coding-regulation.png`, puis une réduction proportionnelle. Le PNG de 100 × 100 px est une réduction de cette version. Le fichier image original reste intact ; aucun redessin n'est appliqué au logo.

Les images du carrousel d'accueil sont dans `images/slider/`. Leur ordre et leurs textes alternatifs sont définis dans `_data/slider.yaml` : ajoute une entrée dans ce fichier pour ajouter une diapositive. Les images sont ajustées à l'affichage dans un cadre commun au ratio **1 200 × 500**, sans recadrage ni déformation ; sa hauteur reste stable pendant le défilement. Les originaux copiés sont conservés à leur résolution initiale.

## Référencement et robots

Jekyll génère `/robots.txt` et `/sitemap.xml` à chaque compilation. Les URL absolues utilisent `url` et `baseurl` dans `_config.yml` : vérifie ces réglages avant le déploiement.

Le fichier `robots.txt` autorise tous les robots, dont explicitement `OAI-SearchBot` pour la recherche ChatGPT, et déclare l'adresse du sitemap. Cette règle générale autorise aussi les robots d'entraînement ; elle ne garantit ni indexation ni citation.

Le sitemap recense automatiquement les pages HTML, y compris les nouvelles pages et la page People. Ajoute `sitemap: false` dans le front matter d'une page pour l'en exclure (comme la page 404 et l'ancienne page News). Ce réglage concerne uniquement le sitemap ; il n'interdit pas l'indexation. Les dates de modification ne sont pas déclarées, car aucune date fiable n'est actuellement renseignée pour chaque page.

Après publication, vérifie les deux fichiers sur le site en ligne et soumets `/sitemap.xml` dans Google Search Console et Bing Webmaster Tools. Le fichier `robots.txt` doit être accessible à la racine du domaine ; pour un site publié dans un sous-dossier, ce fichier doit être géré à la racine du domaine d'hébergement.


## Préparer GitHub Pages

Pour une adresse `https://TON-PSEUDO.github.io/`, utilise un dépôt nommé `TON-PSEUDO.github.io` et les réglages suivants dans `_config.yml` :

```yaml
url: "https://TON-PSEUDO.github.io"
baseurl: ""
```

Pour un dépôt nommé `research-lab-website`, l'adresse sera `https://TON-PSEUDO.github.io/research-lab-website/` et `baseurl` devra valoir `"/research-lab-website"`.

Le dépôt utilise Jekyll 4 et contient un plugin personnalisé dans `_plugins/` : prévois un workflow GitHub Actions pour construire et publier `_site/`, puis sélectionne **Settings → Pages → GitHub Actions**. Ce workflow reste à créer ; aucun déploiement n'est configuré ici.

Vérifie `git remote -v` avant de pousser : le dépôt distant d'origine pointe vers le modèle, pas nécessairement vers ton compte.

Une fois ton domaine acheté, tu pourras le configurer dans **Settings → Pages → Custom domain**, régler ses DNS et mettre à jour `url` et `baseurl`.

Voir la [documentation officielle de GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

Les textes des projets détaillés se trouvent dans `_pages/projects/`. Les liens et métriques bibliographiques sont copiés dans `_data/publication_resources.yaml` et `_data/publication_metrics.yaml`. Leur actualisation reste effectuée dans le site source ; recopier ces trois fichiers pour mettre à jour la bibliographie. Les membres actuels et les alumni sont définis dans `_data/team.yaml` et affichés dans l'ordre de ce fichier sur la page People. Les images du modèle restent inchangées.

Les portraits de l'équipe se trouvent dans `images/team/` et s'affichent dans des vignettes de **150 × 150 px**. Pour ajouter un portrait, renseigne son nom de fichier dans le champ `image` du membre dans `_data/team.yaml` ; le champ `image_source` conserve le lien vers la page d'origine. Sans portrait, `images/team/avatar-placeholder.svg` affiche une silhouette neutre sur fond bleu clair, dans le même cadre que les photos.

Les portraits restent en couleur. Les profils ORCID, LinkedIn et autres sont définis dans la liste `links` de chaque membre (`label`, `url`, `icon`) et affichés sous son rôle. Seuls les profils identifiés sont renseignés.

Les quatre articles de « Group highlights » sont configurés dans `_data/publication_highlights.yaml` (DOI, vignette et résumé). Les titres, auteurs et liens sont repris automatiquement des données bibliographiques existantes.

Les abstracts disponibles sont conservés séparément dans `_data/publication_abstracts.json`, avec leur source, pour préserver les données lors d'une mise à jour des citations. Pour rechercher les abstracts manquants (Python 3.9+ et Ruby nécessaires) :

```bash
python3 scripts/update-publication-abstracts.py
```

Le script interroge Europe PMC puis Crossref en vérifiant les DOI exacts. Pour les notices sans DOI, il recherche un titre exact dans Europe PMC et vérifie l'année et l'auteur lorsqu'il est renseigné. Ajoute `--refresh` pour revérifier aussi les abstracts déjà enregistrés. Une erreur de récupération ne supprime pas les abstracts existants.
