# Datavizir - Module 1 V4 + Module 2 (M2.0 + M2.1)

## Structure des Fichiers

```
datavizir/
├── app.py                          # Routeur avec Module 1 V4 + Module 2
├── translat.py                     # Dictionnaire i18n (FR/EN)
├── sampling_utils.py               # Moteur échantillonnage (V4)
├── analysis_utils.py               # Moteur statistique (statsmodels)
├── common_utils.py                 # Export Word
├── requirements.txt                # Dépendances Python
└── modules_analysis/               # Sous-modules d'analyse
    ├── __init__.py
    ├── m2_0_config.py             # Configuration & SurveyDesign
    └── m2_1_overview.py           # Aperçu Statistique (KPIs)
```

## Installation

```bash
pip install -r requirements.txt
```

## Lancement

```bash
streamlit run app.py
```

## Modules Actifs

### Module 1 V4: Échantillonnage
- Filtres (exclusion zéros, taille min)
- Mapping des colonnes
- Allocation automatique/manuelle
- Algorithmes: Systématique (rsz) / WOR (gsample)
- Génération écoles de remplacement
- Export logistique + analyse

### Module 2.0: Configuration
- Upload fichier analyse + microdonnées
- Mapping EGRA/EGMA
- Création SurveyDesign

### Module 2.1: Aperçu Statistique
- Onglets EGRA/EGMA
- Sélection dynamique d'indicateurs
- KPIs avec IC 95%
- Export Word

## État

- ✅ Module 1 V4 (Échantillonnage complet)
- ✅ Moteur statistique (analysis_utils.py)
- ✅ Export Word (common_utils.py)
- ✅ Module 2.0 (Configuration)
- ✅ Module 2.1 (Aperçu Statistique)
- ⏳ Modules 2.2-2.5 (prochains prompts)
