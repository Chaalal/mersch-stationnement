## Par où commencer

- **`stationnement_mersch.html`** : l'analyse complète, sans le code. À ouvrir dans un navigateur.
- **`notebooks/stationnement_mersch.ipynb`** : la même analyse avec le code et tous les résultats (Jupyter ou VS Code).

## Contenu

```
stationnement_mersch.html        l'analyse, sans le code
notebooks/stationnement_mersch.ipynb   l'analyse, avec le code
telecharger.py                   télécharge les données sources depuis data.public.lu
collecter_pr.py                  relève l'occupation des P+R CFL toutes les 10 minutes
requirements.txt                 bibliothèques Python nécessaires
data/raw/                        données sources (sauf l'inventaire MMTP, trop lourd : voir ci-dessous)
data/processed/                  tables produites par le notebook (population, voitures, stationnement)
```

## Reproduire l'analyse

```
python -m venv .venv
.venv\Scripts\activate          (Windows)   ou   source .venv/bin/activate   (macOS / Linux)
pip install -r requirements.txt
python telecharger.py
```

`telecharger.py` récupère notamment l'inventaire « Utilisation du sol pour les transports 2022 » (327 Mo), non inclus ici à cause de sa taille.

Ensuite, exécuter le notebook `notebooks/stationnement_mersch.ipynb` en entier.
(Dans Jupyter ou VS Code, choisir l'environnement .venv comme noyau avant d'exécuter le notebook)

Les relevés du P+R (`data/raw/pr_occupation.csv`) ont été collectés du 1er au 6 décembre 2026 avec l'API open data des CFL, qui ne donne que l'occupation à l'instant présent : ils ne peuvent pas être retéléchargés. `python collecter_pr.py` permet de lancer une nouvelle collecte, enregistrée dans un fichier séparé.

## Sources (toutes librement réutilisables)

- RNPP, *Population par localité* — data.public.lu, CC0
- SNCA, *Types de véhicules par localité* — data.public.lu, CC0
- MMTP, *Utilisation du sol pour les transports 2022* — data.public.lu, CC0
- CFL, *Liste des P+R CFL* (API open data d'occupation en temps réel) — data.public.lu
