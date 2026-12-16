# Site de documentation FlashMatik (Hugo)

Site statique Hugo présentant la fabrication du FlashMatik (cabine photo
automatique) : mécanique, BOM, électronique, logiciel, chimie, modèles 3D
(STP téléchargeables).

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
# ⚠️ Git Bash : MSYS convertit « /FlashMatik/ » en « C:\Program Files\Git\FlashMatik\ »
#    → désactiver la conversion de chemin, sinon liens « /Program Files/... » :
MSYS_NO_PATHCONV=1 hugo -b /FlashMatik/ --cleanDestinationDir

git worktree add --detach /tmp/ghpages gh-pages
cd /tmp/ghpages && git rm -rq .
cp -rf <repo>/site/public/. .
git add -A && git commit -m "Update site" && git push origin gh-pages
cd <repo> && git worktree remove /tmp/ghpages
```

Notes :

- Toujours `MSYS_NO_PATHCONV=1` (Git Bash) devant `hugo -b /FlashMatik/` :
  sans ça la conversion de chemin MSYS corrompt la baseURL.
- Toujours `--cleanDestinationDir` (ou vider `public/`) : Hugo ne supprime
  pas les fichiers obsolètes tout seul.
- Les STEP de `static/models/` partent dans `gh-pages` (≈ 50 Mo) ;
  `gh-pages` est une branche « pub » indépendante de `main` : on n'y met que
  le contenu de `public/`.
- **Bilingue FR / EN** : le français est à la racine, l'anglais sous `/en/`.
  Chaque page `xxx.md` a sa traduction `xxx.en.md` à côté ; les textes du
  gabarit (menu, cartouche, avertissement) sont dans `i18n/fr.toml` et
  `i18n/en.toml`. **Toute modification d'une page doit être reportée dans
  l'autre langue.** Les liens vers `static/` depuis une page EN prennent un
  `../` de plus (ex. `../../models/…`).
- Le contenu vit dans `content/` (une section par sous-dossier, `_index.md`
  pour les sections), les assets dans `static/`.

## Arborescence

```
site/
├── hugo.toml               # config (title, language, pagination)
├── layouts/
│   ├── _default/baseof.html  # squelette commun (nav, footer, feed)
│   ├── _default/page.html    # page simple (leaf bundle)
│   ├── index.html          # home (héros + grille de cartes)
│   └── section/section.html  # page de section avec sommaire des enfants
├── content/
│   ├── _index.md           # accueil
│   ├── mecanique/          # page + bom/ + bom-camera/ (BOM Fusion 360)
│   ├── electronique/
│   ├── logiciel/
│   ├── chimie/
│   ├── modeles/            # page + liens vers les STEP
│   ├── bom/                # nomenclature complète du projet
│   └── documents/          # liens vers doc/ (GitHub), par thème
└── static/
    ├── style.css           # thème
    └── models/             # STEP téléchargeables (v286, camera v2, camera v1, exit, sptH2010)
```
