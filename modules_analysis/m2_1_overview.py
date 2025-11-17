import streamlit as st
import pandas as pd
import analysis_utils
import common_utils
import plotly.graph_objects as go

# Groupes d'indicateurs basés sur le codebook officiel
EGRA_INDICATORS = [
    "EGRA_Task1_LetterID", "EGRA_Task2_Sounds", "EGRA_Task3_Phonemes", 
    "EGRA_Task4_SimpleWords", "EGRA_Task5_NonWords", "EGRA_Task6_WCPM", "EGRA_Task7_Comprehension"
]
EGMA_INDICATORS = [
    "EGMA_Task1_Addition", "EGMA_Task2_Subtraction", "EGMA_Task3_NumberID", "EGMA_Task4_NumberCompare"
]

def display_module(t):
    """Affiche l'interface du sous-module 2.1: Aperçu Statistique (KPIs)."""

    if 'survey_design' not in st.session_state or 'datavizir_mapping_m2' not in st.session_state:
        st.warning(t("m2_0_warning_incomplete"))
        return

    design = st.session_state['survey_design']
    mapping = st.session_state['datavizir_mapping_m2']
    
    st.header(t("m2_1_title"))

    available_mapped = [k for k, v in mapping.items() if v is not None]
    available_egra = [k for k in EGRA_INDICATORS if k in available_mapped]
    available_egma = [k for k in EGMA_INDICATORS if k in available_mapped]

    tab_egra, tab_egma = st.tabs([t("m2_1_tab_egra"), t("m2_1_tab_egma")])

    with tab_egra:
        process_indicator_tab(t, design, available_egra, "EGRA")

    with tab_egma:
        process_indicator_tab(t, design, available_egma, "EGMA")


def process_indicator_tab(t, design, available_keys, domain_name):
    """Fonction helper pour afficher le contenu d'un onglet (EGRA ou EGMA)."""
    
    if not available_keys:
        st.info(t("m2_1_warn_no_indicators_mapped").format(domain=domain_name))
        return

    st.subheader(t("m2_1_select_indicators_title").format(domain=domain_name))
    
    options_dict = {key: t(f"key_{key.lower().replace('_', '')}") for key in available_keys}
    default_keys = available_keys[:2] 
    
    selected_keys = st.multiselect(
        label=t("m2_1_select_indicators_label"),
        options=options_dict.keys(),
        default=default_keys,
        format_func=lambda key: options_dict.get(key, key),
        key=f"multiselect_{domain_name}"
    )

    if not selected_keys:
        st.warning(t("m2_1_warn_no_indicators_selected"))
        return

    st.subheader(t("m2_1_kpi_title"))
    
    results_for_export = {}
    cols = st.columns(3)
    i = 0

    with st.spinner(t("calculating_kpis")):
        for indicator_key in selected_keys:
            mean, ci_low, ci_high = analysis_utils.calculate_mean_ci(design, indicator_key)
            
            label = options_dict.get(indicator_key, indicator_key)
            value_str = f"{mean:.2f}"
            delta_str = f"IC 95%: [{ci_low:.2f} - {ci_high:.2f}]"
            
            results_for_export[label] = f"{value_str} (IC 95%: [{ci_low:.2f} - {ci_high:.2f}])"
            
            with cols[i % 3]:
                st.metric(label=label, value=value_str, help=delta_str)
            i += 1

    st.divider()
    if st.button(t("export_word_button"), key=f"export_{domain_name}"):
        with st.spinner(t("export_generating")):
            intro_text = t("m2_1_export_intro").format(domain=domain_name)
            df_export = pd.DataFrame.from_dict(
                results_for_export, 
                orient='index', 
                columns=[t("m2_1_export_col_header")]
            )
            df_export.index.name = t("m2_1_export_col_index")
            
            tables_dict = {t("m2_1_export_table_title"): df_export}
            
            word_file = common_utils.generate_word_export(
                title=t("m2_1_title"),
                intro_text=intro_text,
                tables_dict=tables_dict
            )
            
            st.download_button(
                label=t("export_download_ready"),
                data=word_file,
                file_name=f"Datavizir_M2.1_Apercu_{domain_name}_{st.session_state.language}.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )
