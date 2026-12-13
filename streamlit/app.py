# ============================================================
# APPLICATION STREAMLIT - NASHVILLE HOUSING DATA CLEANING
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np

# ------------------------------------------------------------
# 1. CONFIGURATION DE LA PAGE
# ------------------------------------------------------------

st.set_page_config(
    page_title="Nashville Housing Data Cleaning",
    page_icon="🏠",
    layout="wide"
)

# Titre de l'application
st.title("🏠 Nashville Housing Data Cleaning")

st.write(
    "Cette application permet de nettoyer un jeu de données "
    "immobilières et de télécharger le fichier CSV nettoyé."
)

st.divider()


# ------------------------------------------------------------
# 2. FONCTION DE NETTOYAGE DES DONNÉES
# ------------------------------------------------------------

def clean_data(df):

    # Faire une copie pour conserver les données originales
    df = df.copy()

    # 1. Convertir les dates au format datetime
    df["SaleDateConverted"] = pd.to_datetime(
        df["SaleDate"], errors="coerce"
    )

    # 2. Remplacer les adresses vides par des valeurs manquantes
    df["PropertyAddress"] = df["PropertyAddress"].replace(
        "", np.nan
    )

    # Compléter les adresses manquantes avec les adresses
    # disponibles pour le même ParcelID
    df["PropertyAddress"] = (
        df.groupby("ParcelID")["PropertyAddress"]
        .transform(lambda x: x.ffill().bfill())
    )

    # 3. Séparer PropertyAddress en adresse et ville
    property_split = df["PropertyAddress"].str.split(
        ",", n=1, expand=True
    )

    df["PropertySplitAddress"] = property_split[0].str.strip()
    df["PropertySplitCity"] = property_split[1].str.strip()

    # 4. Séparer OwnerAddress en adresse, ville et état
    owner_split = df["OwnerAddress"].str.split(
        ",", n=2, expand=True
    )

    df["OwnerSplitAddress"] = owner_split[0].str.strip()
    df["OwnerSplitCity"] = owner_split[1].str.strip()
    df["OwnerSplitState"] = owner_split[2].str.strip()

    # 5. Convertir Y/N en Yes/No
    df["SoldAsVacant"] = df["SoldAsVacant"].replace({
        "Y": "Yes",
        "N": "No"
    })

    # 6. Supprimer les doublons
    df = df.drop_duplicates(
        subset=[
            "ParcelID",
            "PropertyAddress",
            "SalePrice",
            "SaleDate",
            "LegalReference"
        ]
    )

    # 7. Supprimer les colonnes inutiles
    df.drop(
        columns=[
            "OwnerAddress",
            "TaxDistrict",
            "PropertyAddress",
            "SaleDate"
        ],
        inplace=True
    )

    return df


# ------------------------------------------------------------
# 3. IMPORTATION DU FICHIER CSV
# ------------------------------------------------------------

st.header("📂 Importer les données")

uploaded_file = st.file_uploader(
    "Choisissez votre fichier CSV",
    type=["csv"]
)

if uploaded_file is not None:

    # Lire le fichier CSV
    df = pd.read_csv(uploaded_file)

    st.success("Fichier importé avec succès !")

    # Afficher les informations générales
    st.subheader("Aperçu des données originales")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Nombre de lignes", df.shape[0])

    with col2:
        st.metric("Nombre de colonnes", df.shape[1])

    # Afficher les premières lignes
    st.dataframe(df.head(10), use_container_width=True)

    st.divider()

    # --------------------------------------------------------
    # 4. LANCER LE NETTOYAGE
    # --------------------------------------------------------

    st.header("🧹 Nettoyage des données")

    if st.button("Lancer le nettoyage", type="primary"):

        # Vérifier la présence des colonnes nécessaires
        required_columns = [
            "SaleDate",
            "PropertyAddress",
            "ParcelID",
            "OwnerAddress",
            "SoldAsVacant",
            "SalePrice",
            "LegalReference",
            "TaxDistrict"
        ]

        missing_columns = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing_columns:

            st.error(
                "Colonnes manquantes : "
                + ", ".join(missing_columns)
            )

        else:

            # Exécuter le nettoyage
            try:
                df_cleaned = clean_data(df)

                st.session_state["df_cleaned"] = df_cleaned

                st.success("Nettoyage effectué avec succès !")

            except Exception as e:
                st.error(f"Une erreur est survenue : {e}")

    # --------------------------------------------------------
    # 5. AFFICHER LES DONNÉES NETTOYÉES
    # --------------------------------------------------------

    if "df_cleaned" in st.session_state:

        df_cleaned = st.session_state["df_cleaned"]

        st.divider()

        st.header("📊 Résultat du nettoyage")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Lignes originales",
                df.shape[0]
            )

        with col2:
            st.metric(
                "Lignes après nettoyage",
                df_cleaned.shape[0]
            )

        # Afficher le résultat
        st.subheader("Aperçu des données nettoyées")

        st.dataframe(
            df_cleaned.head(10),
            use_container_width=True
        )

        # Afficher les dimensions finales
        st.write("Dimensions finales :", df_cleaned.shape)

        # ----------------------------------------------------
        # 6. TÉLÉCHARGER LE FICHIER NETTOYÉ
        # ----------------------------------------------------

        st.divider()

        st.header("⬇️ Télécharger les données nettoyées")

        # Convertir le DataFrame en CSV
        csv = df_cleaned.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Télécharger le fichier CSV nettoyé",
            data=csv,
            file_name="Nashville_Housing_Cleaned.csv",
            mime="text/csv"
        )

else:

    st.info("Veuillez importer un fichier CSV pour commencer.")