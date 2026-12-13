# 🏠 Nashville Housing Data Cleaning

Ce projet consiste à **nettoyer et préparer un dataset immobilier (Nashville Housing Data)** en utilisant **SQL** afin de le rendre exploitable pour l’analyse de données.

Le processus inclut la standardisation des formats, la gestion des valeurs manquantes, la transformation de colonnes et la suppression des doublons.


## 🎯 Objectif du Projet

L’objectif de ce projet est de démontrer un **workflow complet de nettoyage de données avec SQL**, incluant :

* Standardisation des formats de données
* Traitement des valeurs NULL
* Transformation et séparation de colonnes
* Nettoyage des champs catégoriels
* Suppression des doublons
* Optimisation du dataset final pour l’analyse


## 🛠️ Technologies Utilisées

* **SQL**
* **MySQL Workbench**
* Manipulation de données relationnelles
* Fonctions SQL avancées (`ROW_NUMBER`, `SUBSTRING`, `SUBSTRING_INDEX`, `CASE`, etc.)


## 📊 Étapes de Nettoyage des Données

### 1️⃣ Standardisation des Dates

Conversion du format de date pour uniformiser les données.

```sql
UPDATE housing_data
SET SaleDateConverted = CONVERT(SaleDate, DATE);
```

Une nouvelle colonne `SaleDateConverted` est créée afin de conserver les données originales.


### 2️⃣ Gestion des Valeurs Manquantes

Les adresses de propriété manquantes sont complétées grâce à un **self join basé sur `ParcelID`**.

```sql
JOIN housing_data b
ON a.ParcelID = b.ParcelID
AND a.UniqueID <> b.UniqueID
```

Les valeurs NULL sont ensuite remplacées par les données correspondantes trouvées dans les autres lignes.


### 3️⃣ Séparation des Colonnes d’Adresse

Les adresses sont séparées en plusieurs colonnes pour améliorer la structure des données.

#### Property Address

* Address
* City

```sql
SUBSTRING(PropertyAddress, 1, LOCATE(",", PropertyAddress) -1)
```

#### Owner Address

* Address
* City
* State

```sql
SUBSTRING_INDEX(OwnerAddress, ',', 1)
```


### 4️⃣ Nettoyage des Valeurs Catégorielles

Conversion des valeurs `Y` et `N` dans la colonne **SoldAsVacant** en valeurs plus explicites.

```sql
UPDATE housing_data
SET SoldAsVacant = 'Yes'
WHERE SoldAsVacant = 'Y';
```


### 5️⃣ Suppression des Doublons

Les doublons sont identifiés grâce à la fonction **ROW_NUMBER()** basée sur plusieurs colonnes :

* ParcelID
* PropertyAddress
* SalePrice
* SaleDate
* LegalReference

```sql
ROW_NUMBER() OVER (
PARTITION BY ParcelID, PropertyAddress, SalePrice, SaleDate, LegalReference
ORDER BY UniqueID
)
```

Les lignes en double sont ensuite supprimées.


### 6️⃣ Suppression des Colonnes Inutiles

Les colonnes non nécessaires sont supprimées afin d’obtenir un dataset plus propre.

```sql
ALTER TABLE housing_data
DROP COLUMN OwnerAddress,
DROP COLUMN TaxDistrict,
DROP COLUMN PropertyAddress,
DROP COLUMN SaleDate;
```


## 📁 Structure du Projet

```
nashville-data-cleaning/
├── .gitattributes
├── LICENSE
├── Nashville Housing Data Cleaning.ipynb
├── Nashville Housing Data Cleaning.pdf
├── README.md
├── data/
│   ├── Nashville_Housing_Cleaned.csv
│   └── Nashville_Housing_Data_for_Data_Cleaning.csv
├── sql/
│   ├── housing_data_cleaning_queries.sql
│   └── load_housing_data.sql
└── streamlit/
    ├── app.py
    └── requirements.txt

```


## 📈 Résultat

Après le nettoyage :

* Les dates sont standardisées
* Les valeurs manquantes sont corrigées
* Les adresses sont structurées
* Les valeurs catégorielles sont normalisées
* Les doublons sont supprimés
* Les colonnes inutiles sont retirées

Le dataset est désormais **prêt pour l’analyse de données ou la visualisation**.


## 👤 Auteur

**Alex Alkhatib**
Ingénieur en Intelligence Artificielle — Passionné par la data, le backend et l’analyse de données.


## 📄 Licence

MIT License — Copyright (c) 2026 Alex Alkhatib
