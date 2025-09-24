# Instructions pour les agents IA sur ce projet Bike Sharing Dataset

## Vue d'ensemble
Ce projet analyse et visualise des données de location de vélos à partir de fichiers CSV (`day.csv`, `hour.csv`). Il s'appuie sur des scripts Python pour explorer, visualiser et extraire des statistiques à partir des données environnementales et saisonnières.

## Architecture et logique principale
Le projet est centré sur l'analyse de données de location de vélos, corrélées à des variables environnementales et saisonnières. Les fichiers CSV sont la source principale, et le script `etude.py` sert de point d'entrée pour l'exploration, la visualisation et l'analyse statistique. Les analyses typiques sont la régression (prédiction du nombre de locations) et la détection d'événements/anomalies (via la colonne `cnt`).

Les colonnes des CSV sont normalisées (voir Readme), et chaque colonne a une signification précise (voir section Dataset characteristics du Readme).

Les workflows typiques sont :
- Chargement des données avec pandas
- Visualisation avec matplotlib
- Analyse statistique avec numpy
- Recherche d'événements ou d'anomalies via la colonne `cnt` et des recherches externes

## Structure des fichiers
- `etude.py` : Script principal pour l'analyse et la visualisation. Utilise pandas, numpy et matplotlib.
- `day.csv` et `hour.csv` : Données agrégées (journalières et horaires) sur les locations de vélos, avec variables météo et saisonnières.
- `Readme.txt` : Documentation détaillée sur le contexte, la structure des données et les tâches associées.

## Workflows de développement
- **Exécution** : Lancer le script principal via `python etude.py`.
- **Installation des dépendances** :
  ```powershell
  pip install pandas numpy matplotlib
  ```
- **Ajout d'analyses** : Créer de nouvelles fonctions dans un nouveau script ou dans `etude.py`, en respectant la structure existante (voir `plot_data` et `analyze_data`).
- **Debugging** : Utiliser des impressions (`print`) pour inspecter les DataFrames ou les résultats intermédiaires.
- **Tests** : Il n'y a pas de framework de test intégré, mais valider les résultats en comparant avec des extraits du CSV ou des statistiques connues.

## Conventions et workflows
- **Chargement des données** : Utiliser `pandas.read_csv()` pour importer les fichiers CSV. Les colonnes sont décrites dans le Readme.
- **Visualisation** : Utiliser matplotlib pour tracer les tendances (voir `plot_data` dans `etude.py`).
- **Analyse statistique** : Calculer moyenne, médiane et écart-type avec numpy (voir `analyze_data`).

## Points d'attention spécifiques
- Les colonnes des CSV sont normalisées (voir Readme pour les détails sur la normalisation).
- Les analyses peuvent être faites à l'heure ou au jour selon le fichier utilisé.
- Les événements et anomalies (ex : tempêtes) peuvent être détectés via la colonne `cnt` et des recherches externes.
- Les conventions de nommage suivent celles du dataset original (pas de renommage arbitraire).

## Conventions spécifiques
- Ne pas modifier destructivement les fichiers CSV ou le script principal ; privilégier l'ajout de nouveaux scripts pour des analyses avancées.
- Toujours documenter les nouvelles fonctions ou analyses dans le code et/ou le Readme.
- Respecter le format et l'ordre des colonnes des CSV.

## Exemples de patterns
- Pour charger et afficher les données :
  ```python
  import pandas as pd
  df = pd.read_csv('day.csv')
  print(df.head())
  ```
- Pour visualiser une variable :
  ```python
  import matplotlib.pyplot as plt
  plt.plot(df['dteday'], df['cnt'])
  plt.show()
  ```

- Pour analyser statistiquement une colonne :
  ```python
  import numpy as np
  print(np.mean(df['cnt']))
  print(np.median(df['cnt']))
  print(np.std(df['cnt']))
  ```

## Bonnes pratiques pour agents IA
- Respecter la structure des fichiers et le format des colonnes.
- Documenter toute nouvelle fonction ou analyse dans le code et/ou le Readme.
- Préférer l'ajout de nouveaux scripts plutôt que la modification destructive des fichiers existants.
- S'appuyer sur le Readme pour toute information sur le contexte ou la signification des variables.

## Références clés
- `etude.py` : exemple de structure de fonctions pour analyse et visualisation
- `Readme.txt` : source principale pour la signification des colonnes et le contexte métier
- `day.csv` / `hour.csv` : jeux de données à ne pas modifier

---

Pour toute question sur le dataset, se référer au contact indiqué dans le Readme.
