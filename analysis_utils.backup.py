import pandas as pd
import numpy as np
import statsmodels.api as sm
import streamlit as st

def create_survey_design(data, psu_col, strata_col, weight_col, fpc_data=None):
    """
    Crée et retourne l'objet SurveyDesign de statsmodels.
    C'est la fonction la plus critique de l'analyse.
    """
    try:
        # Nettoyage des données pour statsmodels (pas de NaN dans les clés de design)
        required_cols = [psu_col, strata_col, weight_col]
        data_clean = data.dropna(subset=required_cols).copy()
        
        fpc_series = None
        if fpc_data is not None:
            fpc_series = fpc_data.loc[data_clean.index]

        design = sm.stats.survey.SurveyDesign(
            data=data_clean,
            id=data_clean[psu_col],
            strata=data_clean[strata_col],
            weights=data_clean[weight_col],
            fpc=fpc_series
        )
        return design
    except KeyError as e:
        st.error(f"Erreur de Clé: Colonne de design non trouvée : {e}. Vérifiez le mapping.")
        return None
    except Exception as e:
        st.error(f"Erreur lors de la création du plan de sondage : {e}")
        return None

def calculate_mean_ci(design, variable):
    """Calcule la moyenne pondérée et l'IC 95% pour une variable."""
    try:
        mean, (ci_low, ci_high) = design.mean_ci(col=variable)
        return mean, ci_low, ci_high
    except Exception:
        return np.nan, np.nan, np.nan

def calculate_proportion_ci(design, variable, threshold=0):
    """Calcule la proportion pondérée (ex: scores zéros) et l'IC 95%."""
    try:
        # Crée une variable binaire pour le calcul de la proportion
        binary_var_name = f"{variable}_binary"
        design.design.data[binary_var_name] = (design.design.data[variable] <= threshold).astype(int)
        
        prop, (ci_low, ci_high) = design.mean_ci(col=binary_var_name)
        return prop, ci_low, ci_high
    except Exception:
        return np.nan, np.nan, np.nan

def calculate_item_difficulty(design, item_columns):
    """Calcule le % de réussite (moyenne) pour une liste d'items."""
    try:
        # Calcule la moyenne (réussite) pour plusieurs items en un seul appel
        results = design.summary_frame(stats=['mean'], cols=item_columns)
        return results['mean']  # Retourne une Série (Index=item, Valeur=moyenne)
    except Exception:
        return pd.Series(index=item_columns, dtype=float)

def calculate_group_means(design, variable, groupby_col):
    """Calcule les moyennes pondérées et IC par sous-groupe."""
    try:
        summary_df = design.summary_frame(stats=['mean', 'ci'], groupby=groupby_col, cols=[variable])
        return summary_df
    except Exception:
        return pd.DataFrame()

def perform_t_test(design, formula):
    """Effectue un T-Test de sondage (ex: 'score ~ C(milieu)')."""
    try:
        ttest = design.t_test(formula=formula)
        return ttest.pvalue
    except Exception:
        return np.nan

def run_survey_ols(design, formula):
    """Exécute une régression OLS pondérée (ex: 'score ~ var1 + C(var2)')."""
    try:
        model = design.ols(formula=formula)
        return model.fit()
    except Exception:
        return None
