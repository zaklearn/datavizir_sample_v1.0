import streamlit as st
import pandas as pd
import numpy as np
import io
# Importation des fonctions de calcul statistique
from sampling_utils import convert_df_to_excel, run_sampling_engine
# Importation du traducteur
from translat import get_translator
# Importation des modules d'analyse
from modules_analysis import m2_0_config, m2_1_overview

def initialize_state():
    """Initialise l'état de la session pour le wizard."""
    if 'language' not in st.session_state:
        st.session_state.language = 'fr'

# --- Initialisation de l'application ---
st.set_page_config(layout="wide", page_title="Datavizir")
initialize_state()

# --- SÉLECTEUR DE LANGUE (DOIT ÊTRE EN HAUT) ---
lang_code = st.sidebar.selectbox(
    "Langue / Language", 
    ["fr", "en"], 
    index=0 if st.session_state.language == 'fr' else 1,
    format_func=lambda x: "Français" if x == 'fr' else "English"
)
st.session_state.language = lang_code
t = get_translator(lang_code)

# --- BARRE DE NAVIGATION (SIDEBAR) ---
st.sidebar.image("logo.jpg", width='stretch')
st.sidebar.title(t("sidebar_title"))

modules = {
    "home": t("module_home"),
    "sampling": t("module_sampling"),
    "analysis": t("module_analysis")
}
selection_label = st.sidebar.radio(
    t("sidebar_module_choose"),
    list(modules.values())
)
module_key = [k for k, v in modules.items() if v == selection_label][0]

# --- Contenu Principal ---

# == PAGE D'ACCUEIL ==
if module_key == "home":
    st.title(t("home_title"))
    st.markdown(f"### {t('home_subtitle')}")
    st.write(t("home_desc"))

# == MODULE 1 : ÉCHANTILLONNAGE V4 ==
elif module_key == "sampling":
    st.title(t("module_sampling"))

    # Initialisation de l'état (spécifique au M1)
    if 'm1_df_base' not in st.session_state:
        st.session_state.m1_df_base = None
    if 'm1_df_filtered' not in st.session_state:
        st.session_state.m1_df_filtered = None

    # --- ÉTAPE 1 : UPLOAD & FILTRES ---
    st.header(t("m1_step1_title"))
    uploaded_file = st.file_uploader(t("step1_uploader_label"), type=["csv", "xlsx"])

    if uploaded_file and st.session_state.m1_df_base is None:
        if uploaded_file.name.endswith('.csv'):
            st.session_state.m1_df_base = pd.read_csv(uploaded_file)
        else:
            st.session_state.m1_df_base = pd.read_excel(uploaded_file)
        st.session_state.m1_df_filtered = st.session_state.m1_df_base.copy()

    if st.session_state.m1_df_base is not None:
        df_base = st.session_state.m1_df_base

        with st.expander(t("m1_step1_filter_title"), expanded=False):
            st.markdown(t("m1_step1_filter_desc"))
            # Filtre 1: Zéros
            mos_col_filter = st.selectbox(t("m1_step1_filter_mos_col"), [None] + df_base.columns.tolist(), key="filter_mos")
            if mos_col_filter:
                df_filtered_temp = df_base[df_base[mos_col_filter] > 0]
                excluded_count = len(df_base) - len(df_filtered_temp)
                if excluded_count > 0:
                    st.info(f"{excluded_count} écoles avec 0 élèves ont été exclues.")
                st.session_state.m1_df_filtered = df_filtered_temp

            # Filtre 2: Taille Min
            min_size_col = st.selectbox(t("m1_step1_filter_min_col"), [None] + df_base.columns.tolist(), key="filter_min_size_col")
            if min_size_col:
                min_val = st.number_input(t("m1_step1_filter_min_val"), value=7)
                st.session_state.m1_df_filtered = st.session_state.m1_df_filtered[st.session_state.m1_df_filtered[min_size_col] >= min_val]

            st.write(f"**Taille finale de la base : {len(st.session_state.m1_df_filtered)} écoles**")

        df_filtered = st.session_state.m1_df_filtered

        # --- ÉTAPE 2 : MAPPING ---
        st.header(t("m1_step2_title"))
        cols = df_filtered.columns.tolist()

        map_id_col = st.selectbox(t("m1_step2_map_id"), cols, key="map_id")
        map_mos_col = st.selectbox(t("m1_step2_map_mos"), cols, key="map_mos")
        map_strata_cols = st.multiselect(t("m1_step2_map_strata"), cols, key="map_strata")

        if map_id_col and map_mos_col and map_strata_cols:
            # Création du strate_id
            df_filtered['strate_id'] = df_filtered[map_strata_cols].apply(lambda x: '_'.join(x.astype(str)), axis=1)

            # Calcul des agrégats
            df_strates = df_filtered.groupby('strate_id').agg(
                N_h=(map_id_col, 'count'),
                M_h=(map_mos_col, 'sum')
            ).reset_index()

            # --- ÉTAPE 3 : ALLOCATION ---
            st.header(t("m1_step3_title"))
            alloc_method = st.radio(t("m1_step3_alloc_method"), [t("m1_step3_alloc_auto"), t("m1_step3_alloc_manual")], index=1)

            df_strates_alloc = df_strates.copy()

            if alloc_method == t("m1_step3_alloc_auto"):
                n_total = st.number_input(t("m1_step3_alloc_total_n"), min_value=1, value=150)
                M_total = df_strates_alloc['M_h'].sum()
                df_strates_alloc['n_h'] = n_total * (df_strates_alloc['M_h'] / M_total)
                df_strates_alloc['n_h'] = df_strates_alloc['n_h'].round().astype(int).apply(lambda x: max(x, 2))
                st.dataframe(df_strates_alloc, use_container_width=True)

            else:  # Manuel
                st.markdown(t("m1_step3_alloc_manual_desc"))
                df_strates_alloc['n_h'] = 2
                edited_df = st.data_editor(df_strates_alloc, use_container_width=True)
                df_strates_alloc = edited_df

            # --- ÉTAPE 4 : OPTIONS DE TIRAGE ---
            st.header(t("m1_step4_title"))
            col1, col2, col3 = st.columns(3)

            algo = col1.radio(
                t("m1_step4_algo"), 
                [t("m1_step4_algo_sys"), t("m1_step4_algo_wor")],
                help=t("m1_step4_algo_help")
            )
            algo_key = 'sys' if algo == t("m1_step4_algo_sys") else 'wor'

            seed = col2.number_input(t("step4_input_seed"), value=1138)
            gen_replacements = col3.checkbox(t("m1_step4_replacements"), value=True)

            # --- ÉTAPE 5 : LANCEMENT & EXPORT ---
            st.header(t("m1_step5_title"))
            if st.button(t("m1_step5_button_launch"), type="primary"):
                with st.spinner(t("m1_step5_spinner")):
                    # 1. Préparer la configuration
                    sampling_config = {
                        'data': df_filtered,
                        'id_col': map_id_col,
                        'mos_col': map_mos_col,
                        'strata_col': 'strate_id',
                        'df_strates_alloc': df_strates_alloc,
                        'algorithm': algo_key,
                        'seed': seed,
                        'replacements': gen_replacements
                    }

                    # 2. Appeler le Moteur
                    df_sample = run_sampling_engine(sampling_config)

                    if not df_sample.empty:
                        # 3. Calculer les poids
                        df_sample_with_meta = df_sample.merge(
                            df_strates_alloc, on='strate_id', suffixes=('_school', '_strata')
                        )
                        df_sample_with_meta['Probabilite_i'] = (df_sample_with_meta['n_h'] * df_sample_with_meta[map_mos_col]) / df_sample_with_meta['M_h']
                        df_sample_with_meta['poids_sondage'] = 1 / df_sample_with_meta['Probabilite_i']

                        st.session_state.m1_df_sample_final = df_sample_with_meta
                        st.success(t("m1_step5_success").format(n=len(df_sample_with_meta)))
                    else:
                        st.error("Aucun échantillon n'a pu être généré.")

            if 'm1_df_sample_final' in st.session_state:
                df_final = st.session_state.m1_df_sample_final
                st.dataframe(df_final.head())

                # Colonnes pour export
                cols_to_exclude = ['N_h_strata', 'M_h_strata']
                cols_to_keep = [c for c in df_final.columns if c not in cols_to_exclude]
                df_export_final = df_final[cols_to_keep]

                # Export Logistique
                cols_logistiques_base = [map_id_col, 'strate_id', 'poids_sondage']
                if 'Replacement_School_ID' in df_export_final.columns:
                    cols_logistiques_base.append('Replacement_School_ID')
                
                cols_logistiques = [c for c in cols_logistiques_base if c in df_export_final.columns]
                df_logistique = df_export_final[cols_logistiques]

                col_dl1, col_dl2 = st.columns(2)
                
                with col_dl1:
                    st.download_button(
                        label=t("step5_download1_button"),
                        data=convert_df_to_excel(df_logistique),
                        file_name=f"Datavizir_liste_logistique_seed_{seed}_{lang_code}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )

                with col_dl2:
                    st.download_button(
                        label=t("step5_download2_button"),
                        data=convert_df_to_excel(df_export_final),
                        file_name=f"Datavizir_fichier_analyse_seed_{seed}_{lang_code}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )

# == MODULE 2 : ANALYSE DES ACQUIS ==
elif module_key == "analysis":
    st.title(t("module_analysis"))
    
    # Définition du sous-menu
    analysis_tabs = [
        t("m2_submenu_config"),
        t("m2_submenu_overview"),
        t("m2_submenu_thresholds"),
        t("m2_submenu_items"),
        t("m2_submenu_distrib"),
        t("m2_submenu_compare_lang"),
    ]
    
    # Utilisation de st.tabs pour la navigation horizontale
    tab_config, tab_overview, tab_thresholds, tab_items, tab_distrib, tab_compare = st.tabs(analysis_tabs)

    with tab_config:
        m2_0_config.display_config_module(t)

    # Vérifie si le design existe avant d'activer les autres onglets
    if 'survey_design' not in st.session_state:
        for tab in [tab_overview, tab_thresholds, tab_items, tab_distrib, tab_compare]:
            with tab:
                st.warning(t("m2_0_warning_incomplete"))
    else:
        with tab_overview:
            m2_1_overview.display_module(t)
        
        with tab_thresholds:
            st.write("Appel à `m2_2_thresholds.display_module(t)`")
            
        with tab_items:
            st.write("Appel à `m2_3_items.display_module(t)`")
            
        with tab_distrib:
            st.write("Appel à `m2_4_distrib.display_module(t)`")
            
        with tab_compare:
            st.write("Appel à `m2_5_compare.display_module(t)`")
