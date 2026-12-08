# Contexte pour Claude — à lire avant toute action

## Le projet
Test technique pour un poste de data scientist à l'**Observatoire digital de la mobilité (OdM)** du
**Ministère de la Mobilité et des Travaux publics (MMTP), Luxembourg**.

Question posée (fictive) : des représentants de la commune de **Mersch** disent « La situation est intenable,
les gens ne trouvent pas de place. » Ont-ils raison ?
Public visé : un **conseiller senior du MMTP** qui prépare sa réponse à la commune.
Contraintes de l'énoncé : 2-3 h de travail, un travail **bien cadré plutôt qu'exhaustif**, uniquement des
**données librement réutilisables**, travail **reproductible**, l'IA est autorisée. Il est acceptable de dire ce
qu'on aurait fait avec plus de temps.

**État : livrable envoyé le 7 décembre 2026** (ZIP : HTML sans code + notebook + scripts + données).
Présentation de 30 min en visio avec l'équipe OdM le 8 décembre : on peut me demander d'expliquer ou de modifier
l'analyse en direct.

## Comment travailler avec moi
- **Réponds en français.**
- **Reste simple** : pas de sur-ingénierie, pas de classes ni d'abstractions, pas de fonctions sauf si un même
  code sert plusieurs fois. Du pandas lisible.
- **Code comme un humain** : noms clairs, commentaires courts et seulement quand ils expliquent un *pourquoi*.
- **Modifie seulement ce qu'il faut** : jamais de réécriture complète du notebook pour un petit changement.
- **Explique ce que tu fais en quelques phrases simples** : je dois pouvoir défendre chaque ligne.
- **Vérifie les chiffres en exécutant le code**, ne les invente pas. Si un résultat change une conclusion, dis-le.
- **Demande avant** de supprimer des fichiers, de changer la structure, ou d'ajouter une section au notebook.
- Pas de section « Enregistrer les tables » dans le notebook : les tables sont enregistrées discrètement pendant
  la préparation des données.

## Organisation
```
notebooks/stationnement_mersch.ipynb   LE livrable : toute l'analyse (on modifie directement ce fichier)
telecharger.py      télécharge les données sources dans data/raw/ (dont le GeoPackage MMTP de 327 Mo)
collecter_pr.py     relève l'occupation des P+R CFL toutes les 10 min → data/raw/pr_nouvelle_collecte.csv
requirements.txt    pandas, openpyxl, matplotlib, geopandas
data/raw/           données sources, jamais modifiées (le .gpkg est ignoré par git, trop lourd)
data/processed/     tables écrites par le notebook (population, voitures, stationnement par commune)
```
- Environnement : `.venv` (Windows). Installer : `.venv\Scripts\python -m pip install -r requirements.txt`.
  Le notebook s'exécute avec le noyau `.venv`, avec `notebooks/` comme dossier courant (chemins en `../data/...`).
- Le notebook doit tourner en entier sans erreur ni avertissement (Run All).
- `data/raw/pr_occupation.csv` = relevés du P+R du 1er déc. 13h52 au 6 déc. 12h45 (704 relevés), collecte
  **terminée** : ne pas le modifier, il ne peut pas être retéléchargé.

## Structure du notebook
Introduction (la question reformulée en 3 hypothèses), puis une partie par hypothèse, chacune avec sa
préparation des données, son analyse et sa conclusion, puis une conclusion générale et « Ce que j'aurais fait avec
plus de temps ». Imports tous en haut.

- **A. Les habitants ont-ils trop de voitures ?** RNPP (population par localité) + SNCA (véhicules par localité).
  Voitures de **particuliers** (`PERSONNE_PHYSIQUE`) pour 1 000 habitants, comparées à la **médiane des communes**.
  Résultat : 553 ‰ en juin 2023, médiane 602, 60e sur 82. Population +11,5 % fin 2019 → sept. 2026 (pays +11,2 %).
  Voitures +9,8 % 2017 → 2023 (pays +8,8 %). **Non soutenue.**
- **B. L'offre publique est-elle trop faible ?** Inventaire MMTP « Utilisation du sol pour les transports 2022 ».
  Surfaces `Nutzung == "Park-/Abstellflaeche"` et `Park_Nutzu` commençant par `MIV`, divisées par les voitures de
  particuliers de janvier 2022. Résultat : Mersch 8,9 m² par voiture (50 962 m², 5 726 voitures), médiane 5,9,
  11e sur 79. 63 % de la surface à moins d'1 km de la gare (carte). **Non soutenue.**
- **C. Des usagers extérieurs occupent-ils les places ?** Relevés de l'API open data des P+R CFL. P+R de Mersch :
  405 places (11 PMR, 10 recharge). Pic 86 % (mer. 2 déc. 12h25), jamais moins de 46 places ordinaires libres,
  vendredi 67 %, week-end presque vide. **Non soutenue pour les navetteurs du train.**
- **Conclusion** : pas de manque de places à l'échelle de la commune ; problème probablement localisé (centre) et
  ponctuel (visites courtes) → question de gestion plutôt que de capacité.

## Pièges déjà rencontrés (ne pas les réintroduire)
1. Le fichier des véhicules n'a que la **localité** : on la rattache à la commune via le fichier de population.
   Noms normalisés (majuscules, sans accents, tirets → espaces) avec la fonction `cle`.
2. **15 localités portent le même nom dans deux communes** (Erpeldange, Hostert…) : on ajoute la commune entre
   parenthèses, comme le fait le fichier SNCA. Les voitures impossibles à rattacher (1,2 %) entraînent l'exclusion
   des communes concernées de la comparaison (20 communes).
3. **La population n'existe qu'à partir de fin 2019** : pas de taux par habitant pour 2017-2018. Le fichier
   « 2019 » correspond à fin 2019. Le fichier de sept. 2026 a une colonne en plus (`LOCALITE_CODE`).
4. Comparer à la **médiane des communes**, pas au ratio national (tiré vers le bas par Luxembourg-Ville).
5. **`Shape_Area` / `Shape_Length` du GeoPackage MMTP sont faux** (× 2,38 et × 1,55, calculés en Web Mercator) :
   toujours calculer les surfaces depuis la géométrie (EPSG:2169, en mètres).
6. Six noms de communes mal orthographiés dans le fichier MMTP (dictionnaire `corrections` dans le notebook).
   Grosbous, Wahl et Waldbredimus ne sont pas reliés (le fichier MMTP utilise les noms après les fusions de 2023).
7. L'API CFL donne l'heure en **temps universel** : convertir en `Europe/Luxembourg`. Seuls 3 P+R sur 8 (Mersch,
   Belval, Rodange) ont un comptage. Le taux d'occupation inclut les places PMR, presque toujours vides.
8. Aucune donnée ouverte ne donne le **nombre de places** ni l'**occupation des rues** : on raisonne en surfaces
   (conversion indicative de 15 à 25 m² par place).

## Si on me demande d'aller plus loin
La perspective retenue est l'**accessibilité à pied** : compter les places atteignables en 3 et 5 minutes de marche
depuis les lieux qui attirent du monde (écoles, lycées, crèches, médecins, pharmacies, commerces, arrêts, gare :
couches de geoportail.lu, licence et téléchargement à vérifier), sur le réseau de rues et chemins d'OpenStreetMap,
avec les surfaces de stationnement de l'inventaire MMTP. À faire simplement, dans une nouvelle partie du notebook,
seulement si je le demande.

## Historique
Un premier projet plus lourd (`odm-mersch-parking` sur GitHub) a servi à collecter les relevés du P+R et à explorer
les données. Ce projet-ci est la version simple et finale. Git : le dépôt GitHub `Chaalal/mersch-stationnement`
existe, mais je peux travailler uniquement en local.
