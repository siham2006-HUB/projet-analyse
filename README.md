
# Analyse des ventes Superstore

## 1. Présentation du projet

Ce projet a pour objectif d'analyser les données de ventes de Superstore afin de comprendre les performances commerciales, la rentabilité des produits et les tendances de vente entre 2014 et 2017.

## 2. Questions métier

- Comment évoluent les ventes au fil du temps ?
- Quelle catégorie de produits est la plus rentable ?
- Quel est l'impact des remises sur le profit ?
- Quelle région réalise le plus de ventes ?
- Quel est le délai moyen d'expédition ?

## 3. Source des données

- Dataset : Superstore Dataset
- Source : [Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
- Période étudiée : 2014-2017
- Données initiales : 9 994 lignes et 21 colonnes
- Données après nettoyage : 9 993 lignes

Télécharger le dataset, extraire le fichier ZIP et placer `Sample - Superstore.csv` dans `data/raw/`.

## 4. Technologies utilisées

- Python
- Pandas
- Matplotlib
- Seaborn
- Jupyter Notebook
- VS Code
- Git et GitHub

## 5. Installation

Créer un environnement virtuel :

```bash
python -m venv .venv
```

Activer l'environnement sous Windows :

```bash
.venv\Scripts\activate
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

## 6. Organisation du projet

- `data/raw/` : données brutes
- `data/processed/` : données nettoyées
- `notebooks/` : notebooks du projet
- `src/` : fonctions Python
- `figures/` : graphiques générés
- `requirements.txt` : dépendances du projet
- `README.md` : documentation du projet

## 7. Ordre d'exécution

Exécuter les notebooks dans l'ordre suivant :

1. `01_exploration.ipynb`
2. `02_nettoyage.ipynb`
3. `03_analyse.ipynb`

## 8. Résultats principaux

- Augmentation des ventes de 56 % entre 2015 et 2017.
- Technology est la catégorie la plus rentable.
- À partir de 30 % de remise, le profit moyen par ligne de vente devient négatif.
- West est la région qui réalise le plus de ventes, avec 725 458 $.
- Le délai moyen d'expédition est de 4 jours par ligne de vente.
- Le chiffre d'affaires total atteint 2 296 919,49 $.
- La jointure conserve les 9 993 lignes.
- Technology domine en chiffre d'affaires dans trois régions sur quatre.

## 9. Visualisations

### Évolution des ventes par année

![Ventes par année](figures/ventes_par_annee.png)

### Effet des remises sur le profit

![Profit par remise](figures/profit_par_remise.png)

### Chiffre d'affaires par région et par catégorie

![Ventes par région et catégorie](figures/ventes_region_categorie.png)
## 10. Recommandations

- Limiter les remises importantes.
- Améliorer la rentabilité de la catégorie Furniture.
- Anticiper les stocks pendant les périodes de fortes ventes.
- Développer les opportunités commerciales dans la région South.

## 11. Limites de l'analyse

- Les données concernent uniquement les États-Unis.
- La période étudiée est limitée à 2014-2017.
- Les relations observées entre les remises et les pertes ne démontrent pas nécessairement une relation de causalité.

## 12. Conclusion

Ce projet permet de transformer des données brutes en informations utiles à la prise de décision grâce à l'exploration, au nettoyage, aux agrégations, à la jointure, aux tableaux croisés et aux visualisations.
