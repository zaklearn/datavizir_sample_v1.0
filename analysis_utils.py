import pandas as pd
import numpy as np
import streamlit as st
import pingouin as pg
import statsmodels.api as sm
import statsmodels.formula.api as smf

###############################################################################
#   REMPLACEMENT TOTAL DE SurveyDesign (supprimé dans statsmodels 0.14+)
###############################################################################

class SimpleSurveyDesign:
    """
    Équivalent minimaliste à SurveyDesign, compatible Streamlit Cloud.
    Fournit :
      - subset()
      - mean_ci()
      - summary_frame()
      - t_test()
      - ols()
    """

    def __init__(self, data, id=None, strata=None, weights=None, fpc=None):
        self.data = data.copy()
        self.id = id
        self.strata = strata
        self.weights = weights
        self.fpc = fpc

    # -------------------------------------------------------------------------
    def subset(self, mask):
        """Retourne un nouvel objet SimpleSurveyDesign filtré."""
        new_data = self.data.loc[mask].copy()
        return SimpleSurveyDesign(
            data=new_data,
            id=self.id,
            strata=self.strata,
            weights=self.weights,
            fpc=self.fpc
        )

    # -------------------------------------------------------------------------
    def get_weights(self):
        if self.weights and self.weights in self.data.columns:
            return self.data[self.weights]
        return None

    # -------------------------------------------------------------------------
    def mean_ci(self, col, alpha=0.05):
        """
        Moyenne pondérée + CI 95%.
        Retourne : mean, (ci_low, ci_high)
        """
        x = pd.to_numeric(self.data[col], errors="coerce")
        x = x.dropna()

        if len(x) == 0:
            return np.nan, (np.nan, np.nan)

        w = self.get_weights()

        if w is None:
            mean = x.mean()
            se = x.std(ddof=1) / np.sqrt(len(x))
        else:
            w_clean = w.loc[x.index]
            mean = np.average(x, weights=w_clean)
            se = np.sqrt(np.average((x - mean) ** 2, weights=w_clean)) / np.sqrt(len(x))

        z = 1.96
        ci_low = mean - z * se
        ci_high = mean + z * se

        return mean, (ci_low, ci_high)

    # -------------------------------------------------------------------------
    def summary_frame(self, stats, cols, groupby=None):
        """
        Équivalent minimal à summary_frame().
        Calcule mean + CI éventuellement par groupe.
        """
        results = []

        if groupby is None:
            for c in cols:
                mean, (low, high) = self.mean_ci(c)
                results.append({"variable": c, "mean": mean, "ci_low": low, "ci_high": high})
            return pd.DataFrame(results).set_index("variable")

        else:
            grouped = self.data.groupby(groupby)
            for g, df in grouped:
                sub = SimpleSurveyDesign(df, self.id, self.strata, self.weights, self.fpc)
                for c in cols:
                    mean, (low, high) = sub.mean_ci(c)
                    results.append({
                        groupby: g,
                        "variable": c,
                        "mean": mean,
                        "ci_low": low,
                        "ci_high": high
                    })
            return pd.DataFrame(results)

    # -------------------------------------------------------------------------
    def t_test(self, formula):
        """t-test simple en utilisant pingouin."""
        try:
            # Exemple: "score ~ C(sexe)"
            y, x = formula.replace(" ", "").split("~")
            group_col = x.replace("C(", "").replace(")", "")
            df = self.data[[y, group_col]].dropna()

            unique_groups = df[group_col].unique()
            if len(unique_groups) != 2:
                return np.nan

            g1 = df[df[group_col] == unique_groups[0]][y]
            g2 = df[df[group_col] == unique_groups[1]][y]

            result = pg.ttest(g1, g2)
            return result["p-val"].iloc[0]

        except Exception:
            return np.nan

    # -------------------------------------------------------------------------
    def ols(self, formula):
        """Régression OLS pondérée simple."""
        try:
            w = self.get_weights()
            model = smf.ols(formula=formula, data=self.data)
            if w is not None:
                return model.fit(weights=w)
            return model.fit()
        except Exception:
            return None


###############################################################################
#     ADAPTATION DU CODE ORIGINAL POUR UTILISER SimpleSurveyDesign
###############################################################################

def create_survey_design(data, psu_col, strata_col, weight_col, fpc_data=None):
    """Créer l'objet SimpleSurveyDesign (au lieu de SurveyDesign)."""
    try:
        required = [psu_col, strata_col, weight_col]
        data_clean = data.dropna(subset=required).copy()
        return SimpleSurveyDesign(
            data=data_clean,
            id=psu_col,
            strata=strata_col,
            weights=weight_col,
            fpc=fpc_data
        )
    except Exception as e:
        st.error(f"Erreur lors de la création du design : {e}")
        return None


def calculate_mean_ci(design, variable):
    """Retourne mean, ci_low, ci_high (3 valeurs)."""
    try:
        mean, (ci_low, ci_high) = design.mean_ci(variable)
        return mean, ci_low, ci_high
    except Exception:
        return np.nan, np.nan, np.nan


def calculate_proportion_ci(design, variable, threshold=0):
    """Retourne proportion, ci_low, ci_high (3 valeurs)."""
    try:
        df = design.data.copy()
        df[variable] = pd.to_numeric(df[variable], errors="coerce")
        bin_col = f"{variable}_binary"
        df[bin_col] = (df[variable] <= threshold).astype(int)

        sub = SimpleSurveyDesign(df, design.id, design.strata, design.weights, design.fpc)

        prop, (ci_low, ci_high) = sub.mean_ci(bin_col)
        return prop, ci_low, ci_high

    except Exception:
        return np.nan, np.nan, np.nan


def calculate_item_means(design, item_columns):
    """Calcule les moyennes pondérées des items (non-IC)."""
    try:
        df = design.data.copy()
        cols = []
        for c in item_columns:
            if c in df.columns:
                df[c] = pd.to_numeric(df[c], errors="coerce")
                cols.append(c)

        if not cols:
            return pd.Series(dtype=float)

        df = df.dropna(subset=cols)
        sub = SimpleSurveyDesign(df, design.id, design.strata, design.weights, design.fpc)

        out = {}
        for c in cols:
            mean, _ = sub.mean_ci(c)
            out[c] = mean

        return pd.Series(out).sort_values()

    except Exception:
        return pd.Series(dtype=float)


def calculate_group_means(design, variable, groupby_col):
    try:
        return design.summary_frame(stats=["mean", "ci"], groupby=groupby_col, cols=[variable])
    except Exception:
        return pd.DataFrame()


def perform_t_test(design, formula):
    try:
        return design.t_test(formula)
    except Exception:
        return np.nan


def run_survey_ols(design, formula):
    try:
        return design.ols(formula)
    except Exception:
        return None


def calculate_cronbach_alpha(data, item_columns):
    """Alpha de Cronbach non pondéré."""
    try:
        df_items = data[item_columns].apply(pd.to_numeric, errors="coerce").dropna()
        if df_items.empty or df_items.shape[1] < 2:
            return None, "Données insuffisantes"

        alpha, _ = pg.cronbach_alpha(df_items)

        if alpha < 0.5: interp = "Inacceptable"
        elif alpha < 0.6: interp = "Douteux"
        elif alpha < 0.7: interp = "Acceptable"
        elif alpha < 0.8: interp = "Bon"
        elif alpha < 0.9: interp = "Excellent"
        else: interp = "Très élevé"

        return alpha, interp

    except Exception as e:
        st.error(f"Erreur Alpha : {e}")
        return None, "Erreur"
