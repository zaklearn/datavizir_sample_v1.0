import streamlit as st
import pandas as pd
import analysis_utils  # Importe le moteur statistique

# Définition des clés de mapping attendues par Datavizir (Module 2)
# (Basé sur le codebook officiel)
DATAVIZIR_TEST_KEYS = {
    # --- Clés de Test (Scores) ---
    "EGRA_Task1_LetterID": "key_task1",
    "EGRA_Task2_Sounds": "key_task2",
    "EGRA_Task3_Phonemes": "key_task3",
    "EGRA_Task4_SimpleWords": "key_task4",
    "EGRA_Task5_NonWords": "key_task5",
    "EGRA_Task6_WCPM": "key_task6",
    "EGRA_Task7_Comprehension": "key_task7",
    "EGMA_Task1_Addition": "key_egma_task1",
    "EGMA_Task2_Subtraction": "key_egma_task2",
    "EGMA_Task3_NumberID": "key_egma_task3",
    "EGMA_Task4_NumberCompare": "key_egma_task4",
}

# --- Clés de Métadonnées (Essentielles) ---
DATAVIZIR_METADATA_KEYS = {
    "School_ID": "key_id_ecole",
    "Student_ID": "key_student_id",
    "Test_Language": "key_langue_test",
    "Grade_Level": "key_grade_level"  # LA CLÉ CRITIQUE
}

# --- Clés de Contexte (Pour Module 3) ---
DATAVIZIR_CONTEXT_KEYS = {
    "Student_Gender": "key_gender",
    "Metadata_Area": "key_area",
    "Metadata_Region": "key_region",
    "CTX_Student_BooksHome": "key_ctx_books",
    "CTX_Teacher_Training": "key_ctx_training"
}

def display_config_module(t):
    """Affiche l'interface du sous-module 2.0: Configuration."""
    
    st.title(t("m2_0_title"))

    # 1. VÉRIFIER L'ÉTAT
    if 'survey_design' in st.session_state:
        st.success(t("m2_0_success_config"))
        if st.button(t("m2_0_button_reset")):
            keys_to_delete = [k for k in st.session_state.keys() if k.startswith('m2_') or k in ['survey_design', 'cleaned_data', 'datavizir_mapping_m2']]
            for key in keys_to_delete:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()
        return

    # --- WIZARD DE CONFIGURATION ---
    st.info(t("m2_0_intro"))
    
    # Initialisation des uploads temporaires
    if 'm2_df_design' not in st.session_state: 
        st.session_state.m2_df_design = None
    if 'm2_df_microdata' not in st.session_state: 
        st.session_state.m2_df_microdata = None

    # ÉTAPE 1: UPLOAD DESIGN
    with st.expander(t("m2_0_upload_design_label"), expanded=True):
        file_design = st.file_uploader(t("m2_0_upload_design_label"), type=["xlsx", "csv"], key="file_design_uploader", label_visibility="collapsed")
        if file_design:
            st.session_state.m2_df_design = pd.read_excel(file_design) if file_design.name.endswith('.xlsx') else pd.read_csv(file_design)
            st.dataframe(st.session_state.m2_df_design.head(3))

    # ÉTAPE 2: UPLOAD MICRODATA
    if st.session_state.m2_df_design is not None:
        with st.expander(t("m2_0_upload_microdata_label"), expanded=True):
            file_micro = st.file_uploader(t("m2_0_upload_microdata_label"), type=["xlsx", "csv"], key="file_micro_uploader", label_visibility="collapsed")
            if file_micro:
                st.session_state.m2_df_microdata = pd.read_excel(file_micro) if file_micro.name.endswith('.xlsx') else pd.read_csv(file_micro)
                st.dataframe(st.session_state.m2_df_microdata.head(3))

    # ÉTAPE 3: MAPPING
    if st.session_state.m2_df_design is not None and st.session_state.m2_df_microdata is not None:
        with st.expander(t("m2_0_mapping_title"), expanded=True):
            
            df_design = st.session_state.m2_df_design
            df_micro = st.session_state.m2_df_microdata
            
            mapping_dict = {}
            user_cols_micro = [None] + df_micro.columns.tolist()
            user_cols_design = [None] + df_design.columns.tolist()

            # --- A. Clés de Plan de Sondage (Fichier Design) ---
            st.subheader(t("m2_0_map_design_title"))
            c1, c2, c3 = st.columns(3)
            map_grappe_id = c1.selectbox(t("key_id_ecole_design"), user_cols_design, key="map_grappe_id")
            map_strate_id = c2.selectbox(t("key_strate_id_design"), user_cols_design, key="map_strate_id")
            map_poids = c3.selectbox(t("key_poids_design"), user_cols_design, key="map_poids")
            c4, c5 = st.columns(2)
            map_fpc_n = c4.selectbox(t("key_n_h_design"), user_cols_design, key="map_fpc_n")
            map_fpc_N = c5.selectbox(t("key_N_h_design"), user_cols_design, key="map_fpc_N")

            # --- B. Clés de Métadonnées (Fichier Microdata) ---
            st.subheader(t("m2_0_map_metadata_title"))
            st.warning(t("m2_0_map_metadata_warn"))
            
            m_cols = st.columns(len(DATAVIZIR_METADATA_KEYS))
            for i, (key, trans_key) in enumerate(DATAVIZIR_METADATA_KEYS.items()):
                label = t(trans_key)
                mapping_dict[key] = m_cols[i].selectbox(label, user_cols_micro, key=f"map_meta_{key}")

            # --- C. Clés de Test (Scores) (Fichier Microdata) ---
            st.subheader(t("m2_0_map_scores_title"))
            s_cols = st.columns(3)
            i = 0
            for key, trans_key in DATAVIZIR_TEST_KEYS.items():
                label = t(trans_key)
                mapping_dict[key] = s_cols[i % 3].selectbox(label, user_cols_micro, key=f"map_score_{key}")
                i += 1
                
            # --- D. Clés de Contexte (Optionnel - Pour M3) (Fichier Microdata) ---
            with st.expander(t("m2_0_map_context_title")):
                c_cols = st.columns(3)
                i = 0
                for key, trans_key in DATAVIZIR_CONTEXT_KEYS.items():
                    label = t(trans_key)
                    mapping_dict[key] = c_cols[i % 3].selectbox(label, user_cols_micro, key=f"map_ctx_{key}")
                    i += 1

            # ÉTAPE 4: VALIDATION
            if st.button(t("m2_0_validate_button")):
                with st.spinner("Validation et création du plan de sondage..."):
                    try:
                        # 1. Sauvegarder le mapping M2
                        st.session_state.datavizir_mapping_m2 = mapping_dict
                        
                        # 2. Préparer les données (Renommage)
                        rename_map_micro = {v: k for k, v in mapping_dict.items() if v is not None}
                        key_id_ecole_micro = mapping_dict.get("School_ID")
                        
                        if key_id_ecole_micro is None:
                            st.error(t("key_id_ecole") + " (Microdata) est obligatoire pour la fusion.")
                            return
                        
                        # Renommer la clé de jointure micro avant de renommer le reste
                        df_micro_renamed = df_micro.rename(columns={key_id_ecole_micro: "JOIN_KEY_MICRO"})
                        
                        # Renommer toutes les autres colonnes mappées
                        other_rename_map = {v: k for k, v in rename_map_micro.items() if k != "School_ID"}
                        df_micro_renamed = df_micro_renamed.rename(columns=other_rename_map)

                        # 3. Fusionner les données
                        df_merged = pd.merge(
                            df_design,
                            df_micro_renamed,
                            left_on=map_grappe_id,
                            right_on="JOIN_KEY_MICRO",
                            how="inner"
                        )

                        if df_merged.empty:
                            st.error(t("m2_0_error_join"))
                            return

                        # 4. Calculer le FPC
                        df_merged['fpc'] = df_merged[map_fpc_n] / df_merged[map_fpc_N]

                        # 5. Appeler le Moteur Statistique
                        design = analysis_utils.create_survey_design(
                            data=df_merged,
                            psu_col=map_grappe_id,
                            strata_col=map_strate_id,
                            weight_col=map_poids,
                            fpc_data=df_merged['fpc']
                        )
                        
                        if design:
                            st.session_state['survey_design'] = design
                            st.session_state['cleaned_data'] = df_merged
                            st.success(t("m2_0_success_config"))
                            st.rerun()
                        else:
                            st.error("Échec de la création du plan de sondage.")

                    except Exception as e:
                        st.error(f"Une erreur inattendue est survenue : {e}")
