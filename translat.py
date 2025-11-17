# Fichier: translat.py
# Contient les dictionnaires de traduction pour l'application Datavizir.

translations = {
    "fr": {
        # --- Sidebar & Navigation ---
        "sidebar_title": "Navigation Datavizir",
        "sidebar_module_choose": "Choisissez un module:",
        "module_home": "Accueil",
        "module_sampling": "Module 1: Échantillonnage",
        "module_analysis": "Module 2: Analyse des Acquis",
        
        # --- Page d'Accueil ---
        "home_title": "Bienvenue sur Datavizir",
        "home_subtitle": "Votre plateforme d'analyse de données pour le secteur de l'éducation.",
        "home_desc": """
        Utilisez la barre de navigation à gauche pour sélectionner un module :
        
        - **Module 1: Échantillonnage**: Pour créer un échantillon d'écoles statistiquement fiable (plan de sondage stratifié PPS).
        - **Module 2: Analyse des Acquis**: Pour analyser les données collectées (EGRA/EGMA).
        """,
        
        # --- Module 1 (V4) ---
        "m1_step1_title": "Étape 1 : Chargement et Filtres",
        "step1_uploader_label": "Choisissez un fichier Excel ou CSV",
        "m1_step1_filter_title": "Filtres (Optionnel)",
        "m1_step1_filter_desc": "Appliquer des filtres à la base de sondage (ex: exclure les écoles avec 0 élèves ou une taille minimale).",
        "m1_step1_filter_mos_col": "Colonne de Taille (pour filtre 0)",
        "m1_step1_filter_min_col": "Colonne pour Taille Minimale",
        "m1_step1_filter_min_val": "Valeur Minimale (>=)",
        "m1_step2_title": "Étape 2 : Mapping des Colonnes Clés",
        "m1_step2_map_id": "ID École (PSU/Grappe)",
        "m1_step2_map_mos": "Mesure de Taille (MOS)",
        "m1_step2_map_strata": "Variables de Stratification (Multi-sélection)",
        "m1_step3_title": "Étape 3 : Allocation des Écoles",
        "m1_step3_alloc_method": "Méthode d'Allocation",
        "m1_step3_alloc_auto": "Automatique (Proportionnelle)",
        "m1_step3_alloc_manual": "Manuelle (Avancée)",
        "m1_step3_alloc_total_n": "Nombre total d'écoles à tirer (n)",
        "m1_step3_alloc_manual_desc": "Saisissez le nombre d'écoles à tirer (n_h) pour chaque strate :",
        "m1_step4_title": "Étape 4 : Options de Tirage",
        "m1_step4_algo": "Algorithme de Tirage PPS",
        "m1_step4_algo_sys": "Systématique (Recommandé)",
        "m1_step4_algo_wor": "Sans Remplacement (Avancé)",
        "m1_step4_algo_help": "Systématique (rsz) est trié et reproductible. Sans Remplacement (gsample) est un tirage aléatoire pur.",
        "step4_input_seed": "Graine Aléatoire (Random Seed)",
        "m1_step4_replacements": "Générer des écoles de remplacement ?",
        "m1_step5_title": "Étape 5 : Lancement et Export",
        "m1_step5_button_launch": "Lancer le Tirage",
        "m1_step5_spinner": "Tirage en cours...",
        "m1_step5_success": "Tirage terminé. {n} écoles ont été sélectionnées.",
        "step5_download1_button": "📥 Télécharger la Liste Logistique (.xlsx)",
        "step5_download2_button": "📥 Télécharger le Fichier d'Analyse (.xlsx)",

        # --- Module 2: Sous-Menu ---
        "m2_submenu_config": "Configuration & Mapping",
        "m2_submenu_overview": "Aperçu Statistique (KPIs)",
        "m2_submenu_thresholds": "Analyse des Seuils (Zéros)",
        "m2_submenu_items": "Diagnostic des Items",
        "m2_submenu_distrib": "Distribution des Scores",
        "m2_submenu_compare_lang": "Comparaison Linguistique",

        # --- Module 2.0: Configuration (Révisé) ---
        "m2_0_title": "Configuration de l'Analyse (Module 2)",
        "m2_0_intro": "Cette étape est obligatoire. Vous devez charger votre plan de sondage (Module 1) et vos données (scores EGRA/EGMA) pour activer l'analyse.",
        "m2_0_success_config": "✅ Configuration terminée. L'objet 'SurveyDesign' est créé et prêt. Vous pouvez maintenant utiliser les sous-modules d'analyse.",
        "m2_0_button_reset": "Modifier la Configuration",
        "m2_0_upload_design_label": "Étape 1 : Charger le Fichier d'Analyse (Sortie du Module 1)",
        "m2_0_upload_microdata_label": "Étape 2 : Charger les Microdonnées (Scores & Questionnaires)",
        "m2_0_mapping_title": "Étape 3 : Mapping des Données",
        "m2_0_validate_button": "Valider et Créer le Plan de Sondage",
        "m2_0_error_join": "❌ ERREUR DE FUSION : Impossible de joindre les deux fichiers. Vérifiez que la colonne ID École est correcte dans les deux fichiers.",
        "m2_0_warning_incomplete": "⚠️ Veuillez d'abord compléter l'étape 'Configuration & Mapping'.",

        "m2_0_map_design_title": "A. Mapping du Plan de Sondage (Fichier 1)",
        "key_id_ecole_design": "ID École (Grappe/PSU)",
        "key_strate_id_design": "ID Strate",
        "key_poids_design": "Poids de Sondage (Weight)",
        "key_n_h_design": "Taille Échantillon Strate (n_h)",
        "key_N_h_design": "Taille Population Strate (N_h)",

        "m2_0_map_metadata_title": "B. Mapping des Métadonnées (Fichier 2)",
        "m2_0_map_metadata_warn": "⚠️ Les clés 'ID École', 'Langue' et 'Niveau' sont obligatoires pour l'analyse.",
        "key_id_ecole": "ID École (Clé de jointure)",
        "key_student_id": "ID Élève",
        "key_langue_test": "Langue du Test",
        "key_grade_level": "Niveau Scolaire (Classe)",

        "m2_0_map_scores_title": "C. Mapping des Tâches (Fichier 2 - Scores)",
        "m2_0_map_context_title": "D. Mapping Contextuel (Fichier 2 - Optionnel M3)",

        # --- Clés du Codebook Officiel ---
        "key_task1": "EGRA T1: Connaissance Lettres",
        "key_task2": "EGRA T2: Connaissance Sons",
        "key_task3": "EGRA T3: Segmentation Phonèmes",
        "key_task4": "EGRA T4: Mots Simples",
        "key_task5": "EGRA T5: Non-Mots",
        "key_task6": "EGRA T6: Lecture Texte (MCPM)",
        "key_task7": "EGRA T7: Compréhension",
        "key_egma_task1": "EGMA T1: Addition",
        "key_egma_task2": "EGMA T2: Soustraction",
        "key_egma_task3": "EGMA T3: Identification Nombres",
        "key_egma_task4": "EGMA T4: Comparaison Nombres",

        "key_gender": "Genre Élève",
        "key_area": "Milieu (Urbain/Rural)",
        "key_region": "Région",
        "key_ctx_books": "CTX: Livres à la maison",
        "key_ctx_training": "CTX: Enseignant formé",

        # --- Module 2.1: Aperçu Statistique ---
        "m2_1_title": "Aperçu Statistique (KPIs)",
        "m2_1_kpi_title": "Indicateurs Nationaux Estimés (Sélectionnés)",
        "m2_1_tab_egra": "Analyse EGRA",
        "m2_1_tab_egma": "Analyse EGMA",
        "m2_1_select_indicators_title": "Sélection des Indicateurs {domain}",
        "m2_1_select_indicators_label": "Choisissez les indicateurs à afficher:",
        "m2_1_warn_no_indicators_mapped": "Aucun indicateur {domain} n'a été mappé. Vérifiez la Configuration M2.0.",
        "m2_1_warn_no_indicators_selected": "Veuillez sélectionner au moins un indicateur pour l'affichage.",
        "m2_1_export_intro": "Ce document présente les estimations nationales pour les indicateurs {domain} sélectionnés (moyennes pondérées et intervalles de confiance à 95%).",
        "m2_1_export_table_title": "Tableau des Indicateurs Clés",
        "m2_1_export_col_header": "Estimation (Moyenne Pondérée et IC 95%)",
        "m2_1_export_col_index": "Indicateur",

        # Clés génériques
        "calculating_kpis": "Calcul des indicateurs en cours...",
        "export_word_button": "📥 Exporter en Word",
        "export_generating": "Génération du document Word...",
        "export_download_ready": "📥 Télécharger le Rapport Word",
    },
    
    "en": {
        # --- Sidebar & Navigation ---
        "sidebar_title": "Datavizir Navigation",
        "sidebar_module_choose": "Choose a module:",
        "module_home": "Home",
        "module_sampling": "Module 1: Sampling",
        "module_analysis": "Module 2: Performance Analysis",
        
        # --- Home Page ---
        "home_title": "Welcome to Datavizir",
        "home_subtitle": "Your data analysis platform for the education sector.",
        "home_desc": """
        Use the navigation bar on the left to select a module:

        - **Module 1: Sampling**: To create a statistically reliable school sample (stratified PPS design).
        - **Module 2: Performance Analysis**: To analyze collected data (EGRA/EGMA).
        """,

        # --- Module 1 (V4) ---
        "m1_step1_title": "Step 1: Upload & Filters",
        "step1_uploader_label": "Choose an Excel or CSV file",
        "m1_step1_filter_title": "Filters (Optional)",
        "m1_step1_filter_desc": "Apply filters to the sampling frame (e.g., exclude schools with 0 students or a minimum size).",
        "m1_step1_filter_mos_col": "Size Column (for 0 filter)",
        "m1_step1_filter_min_col": "Column for Minimum Size",
        "m1_step1_filter_min_val": "Minimum Value (>=)",
        "m1_step2_title": "Step 2: Key Column Mapping",
        "m1_step2_map_id": "School ID (PSU/Cluster)",
        "m1_step2_map_mos": "Measure of Size (MOS)",
        "m1_step2_map_strata": "Stratification Variables (Multi-select)",
        "m1_step3_title": "Step 3: School Allocation",
        "m1_step3_alloc_method": "Allocation Method",
        "m1_step3_alloc_auto": "Automatic (Proportional)",
        "m1_step3_alloc_manual": "Manual (Advanced)",
        "m1_step3_alloc_total_n": "Total number of schools to draw (n)",
        "m1_step3_alloc_manual_desc": "Enter the number of schools to draw (n_h) for each stratum:",
        "m1_step4_title": "Step 4: Drawing Options",
        "m1_step4_algo": "PPS Drawing Algorithm",
        "m1_step4_algo_sys": "Systematic (Recommended)",
        "m1_step4_algo_wor": "Without Replacement (Advanced)",
        "m1_step4_algo_help": "Systematic (rsz) is sorted and reproducible. Without Replacement (gsample) is a pure random draw.",
        "step4_input_seed": "Random Seed",
        "m1_step4_replacements": "Generate replacement schools?",
        "m1_step5_title": "Step 5: Launch & Export",
        "m1_step5_button_launch": "Launch Draw",
        "m1_step5_spinner": "Drawing sample...",
        "m1_step5_success": "Draw complete. {n} schools were selected.",
        "step5_download1_button": "📥 Download Logistics File (.xlsx)",
        "step5_download2_button": "📥 Download Analysis File (.xlsx)",

        # --- Module 2: Submenu ---
        "m2_submenu_config": "Configuration & Mapping",
        "m2_submenu_overview": "Statistical Overview (KPIs)",
        "m2_submenu_thresholds": "Thresholds Analysis (Zeros)",
        "m2_submenu_items": "Item Diagnostics",
        "m2_submenu_distrib": "Score Distribution",
        "m2_submenu_compare_lang": "Language Comparison",

        # --- Module 2.0: Configuration (Revised) ---
        "m2_0_title": "Analysis Configuration (Module 2)",
        "m2_0_intro": "This step is mandatory. You must load your survey design (Module 1) and your test scores (EGRA/EGMA) to activate the analysis.",
        "m2_0_success_config": "✅ Configuration complete. The 'SurveyDesign' object is created and ready. You can now use the analysis sub-modules.",
        "m2_0_button_reset": "Modify Configuration",
        "m2_0_upload_design_label": "Step 1: Upload Analysis File (Output from Module 1)",
        "m2_0_upload_microdata_label": "Step 2: Upload Microdata (Scores & Questionnaires)",
        "m2_0_mapping_title": "Step 3: Data Mapping",
        "m2_0_validate_button": "Validate and Create Survey Design",
        "m2_0_error_join": "❌ JOIN ERROR: Could not merge the two files. Ensure the School ID column is correct in both files.",
        "m2_0_warning_incomplete": "⚠️ Please complete the 'Configuration & Mapping' step first.",

        "m2_0_map_design_title": "A. Survey Design Mapping (File 1)",
        "key_id_ecole_design": "School ID (PSU/Cluster)",
        "key_strate_id_design": "Strata ID",
        "key_poids_design": "Sampling Weight",
        "key_n_h_design": "Strata Sample Size (n_h)",
        "key_N_h_design": "Strata Population Size (N_h)",

        "m2_0_map_metadata_title": "B. Metadata Mapping (File 2)",
        "m2_0_map_metadata_warn": "⚠️ 'School ID', 'Language', and 'Grade Level' are mandatory for the analysis.",
        "key_id_ecole": "School ID (Join Key)",
        "key_student_id": "Student ID",
        "key_langue_test": "Test Language",
        "key_grade_level": "Grade Level",

        "m2_0_map_scores_title": "C. Task Mapping (File 2 - Scores)",
        "m2_0_map_context_title": "D. Contextual Mapping (File 2 - Optional M3)",

        # --- Official Codebook Keys ---
        "key_task1": "EGRA T1: Letter ID",
        "key_task2": "EGRA T2: Sound ID",
        "key_task3": "EGRA T3: Phonemes",
        "key_task4": "EGRA T4: Simple Words",
        "key_task5": "EGRA T5: Non-Words",
        "key_task6": "EGRA T6: Oral Reading (WCPM)",
        "key_task7": "EGRA T7: Comprehension",
        "key_egma_task1": "EGMA T1: Addition",
        "key_egma_task2": "EGMA T2: Subtraction",
        "key_egma_task3": "EGMA T3: Number ID",
        "key_egma_task4": "EGMA T4: Number Compare",

        "key_gender": "Student Gender",
        "key_area": "Area (Urban/Rural)",
        "key_region": "Region",
        "key_ctx_books": "CTX: Books at home",
        "key_ctx_training": "CTX: Teacher trained",

        # --- Module 2.1: Statistical Overview ---
        "m2_1_title": "Statistical Overview (KPIs)",
        "m2_1_kpi_title": "Estimated National Indicators (Selected)",
        "m2_1_tab_egra": "EGRA Analysis",
        "m2_1_tab_egma": "EGMA Analysis",
        "m2_1_select_indicators_title": "Select {domain} Indicators",
        "m2_1_select_indicators_label": "Choose indicators to display:",
        "m2_1_warn_no_indicators_mapped": "No {domain} indicators were mapped. Check M2.0 Configuration.",
        "m2_1_warn_no_indicators_selected": "Please select at least one indicator to display.",
        "m2_1_export_intro": "This document presents the national estimates for the selected {domain} indicators (weighted means and 95% confidence intervals).",
        "m2_1_export_table_title": "Key Indicators Table",
        "m2_1_export_col_header": "Estimate (Weighted Mean and 95% CI)",
        "m2_1_export_col_index": "Indicator",

        # Generic keys
        "calculating_kpis": "Calculating indicators...",
        "export_word_button": "📥 Export to Word",
        "export_generating": "Generating Word document...",
        "export_download_ready": "📥 Download Word Report",
    }
}

def get_translator(lang):
    """
    Renvoie une fonction de traduction (t) pour la langue demandée.
    """
    return lambda key: translations.get(lang, translations["en"]).get(key, key)
