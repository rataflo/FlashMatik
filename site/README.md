# Site de documentation FlashMatik (Hugo)

Site statique Hugo présentant la fabrication du FlashMatik (cabine photo
automatique) : mécanique, BOM, électronique, logiciel, chimie, modèles 3D
(STP téléchargeables) et questionnaire interactif de clarification.

## Développement local

```
hugo server          # http://localhost:1313 (baseURL /)
hugo -e production   # build statique
```

## Déploiement (GitHub Pages)

Le site est servi par **GitHub Pages** depuis la branche `gh-pages`
(https://rataflo.github.io/FlashMatik/). La `baseURL` de production est
donc `/FlashMatik/` (sous-dossier du domaine `*.github.io`).

Mettre à jour le site :

```
cd site
hugo -b /FlashMatik/ --cleanDestinationDir     # régénère public/ (toujours --cleanDestinationDir !)
git -C .. worktree add --detach /tmp/ghpages gh-pages
git -C /tmp/ghpages rm -rq .
cp -rf public/. /tmp/ghpages/
git -C /tmp/ghpages add -A
git -C /tmp/ghpages commit -m "Update site"
git -C /tmp/ghpages push origin gh-pages
git worktree remove /tmp/ghpages
```

Notes :

- Toujours `--cleanDestinationDir` (ou vider `public/`) : Hugo ne supprime
  pas les fichiers obsolètes tout seul.
- Les STEP de `static/models/` partent dans `gh-pages` (≈ 50 Mo) ;
  `gh-pages` est une branche « pub » indépendante de `main` : on n'y met que
  le contenu de `public/`.
- Le contenu vit dans `content/` (une section par sous-dossier, `_index.md`
  pour les sections), les assets dans `static/`.

## Arborescence

```
site/
├── hugo.toml               # config (title, language, pagination)
├── layouts/
│   ├── _baseof.html        # squelette commun (nav, footer, feed)
│   ├── index.html          # home (héros + grille de cartes)
│   ├── page.html           # page simple (leaf bundle)
│   └── section/section.html  # page de section avec sommaire des enfants
├── content/
│   ├── _index.md           # accueil
│   ├── mecanique/          # page + bom/ + bom-camera/ (BOM Fusion 360)
│   ├── electronique/
│   ├── logiciel/
│   ├── chimie/
│   ├── modeles/            # page + liens vers les STEP
│   └── questions/          # questionnaire interactif
└── static/
    ├── style.css           # thème
    ├── questions.json      # 14 questions du questionnaire
    ├── app-questions.js    # logique du questionnaire (localStorage)
    └── models/             # STEP téléchargeables (v286, camera v2, camera v1, exit, sptH2010)
```
