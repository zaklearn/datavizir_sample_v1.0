import pandas as pd
import numpy as np
import streamlit as st
import pingouin as pg
import statsmodels.api as sm
from statsmodels.stats.survey.api import SurveyDesign

def create_survey_design(data, psu_col, strata_col, weight_col, fpc_data=None):
    """
    Crée et retourne l'objet SurveyDesign de statsmodels.
    """
    try:
        required_cols = [psu_col, strata_col, weight_col]
        data_clean = data.dropna(subset=required_cols).copy()
        
        fpc_series = None
        if fpc_data is not None:
            fpc_series = fpc_data.loc[data_clean.index]

        # Appel direct à SurveyDesign (plus robuste)
        design = SurveyDesign(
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
        # S'assurer que la colonne est numérique
        design.design.data[variable] = pd.to_numeric(design.design.data[variable], errors='coerce')
        # Retirer les NaNs créés, sinon mean_ci échoue
        valid_design = design.subset(design.design.data[variable].notna())
        
        if valid_design.design.data.empty:
            return np.nan, np.nan, np.nan
            
        mean, (ci_low, ci_high) = valid_design.mean_ci(col=variable)
        return mean, ci_low, ci_high
    except Exception:
        return np.nan, np.nan, np.nan

def calculate_proportion_ci(design, variable, threshold=0):
    """Calcule la proportion pondérée (ex: scores zéros) et l'IC 95%."""
    try:
        # S'assurer que la colonne est numérique
        design.design.data[variable] = pd.to_numeric(design.design.data[variable], errors='coerce')
        valid_design = design.subset(design.design.data[variable].notna())

        if valid_design.design.data.empty:
            return np.nan, np.nan, np.nan
            
        # Crée une variable binaire pour le calcul de la proportion
        binary_var_name = f"{variable}_binary"
        valid_design.design.data[binary_var_name] = (valid_design.design.data[variable] <= threshold).astype(int)
        
        prop, (ci_low, ci_high) = valid_design.mean_ci(col=binary_var_name)
        return prop, ci_low, ci_high
    except Exception:
        return np.nan, np.nan, np.nan

def calculate_item_means(design, item_columns):
    """
    Calcule la moyenne pondérée (taux de réussite) pour une GRANDE liste d'items.
    """
    try:
        data = design.design.data
        valid_item_cols = []
        for col in item_columns:
            if col in data.columns:
                data.loc[:, col] = pd.to_numeric(data[col], errors='coerce')
                valid_item_cols.append(col)
        
        if not valid_item_cols:
            return pd.Series(dtype=float)

        # Retirer les NaNs sur l'ensemble des items
        valid_design = design.subset(data[valid_item_cols].notna().all(axis=1))

        if valid_design.design.data.empty:
            return pd.Series(index=valid_item_cols, dtype=float)

        summary = valid_design.summary_frame(stats=['mean'], cols=valid_item_cols)
        
        results = summary['mean']
        results.name = "Taux de Réussite Estimé"
        return results.sort_values(ascending=True)

    except Exception as e:
        st.error(f"Erreur lors de l'analyse des items : {e}")
        return pd.Series(index=item_columns, dtype=float)

def calculate_group_means(design, variable, groupby_col):
    """Calcule les moyennes pondérées et IC par sous-groupe."""
    try:
        # S'assurer que la variable principale est numérique
        design.design.data[variable] = pd.to_numeric(design.design.data[variable], errors='coerce')
        
        # S'assurer que la variable de groupe n'a pas de NaNs
        valid_design = design.subset(
            design.design.data[variable].notna() & design.design.data[groupby_col].notna()
        )
        
        if valid_design.design.data.empty:
            return pd.DataFrame()
            
        summary_df = valid_design.summary_frame(stats=['mean', 'ci'], groupby=groupby_col, cols=[variable])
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

def calculate_cronbach_alpha(data, item_columns):
    """
    Calcule le coefficient Alpha de Cronbach pour un ensemble d'items.
    Cette mesure n'est PAS pondérée.
    """
    try:
        df_items = data[item_columns].dropna()
        df_items = df_items.apply(pd.to_numeric, errors='coerce').dropna()

        if df_items.empty or len(df_items.columns) < 2:
            return None, "Données insuffisantes (min 2 items)"

        alpha_results = pg.cronbach_alpha(data=df_items)
        alpha_score = alpha_results[0]
        
        if alpha_score < 0.5: interpretation = "Inacceptable"
        elif alpha_score < 0.6: interpretation = "Douteux (Questionable)"
        elif alpha_score < 0.7: interpretation = "Acceptable"
        elif alpha_score < 0.8: interpretation = "Bon (Good)"
        elif alpha_score < 0.9: interpretation = "Excellent"
        else: interpretation = "Excellent (Très Élevé)"
            
        return alpha_score, interpretation
        
    except Exception as e:
        st.error(f"Erreur lors du calcul de l'Alpha : {e}")
        return None, "Erreur de calcul"