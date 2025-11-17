import streamlit as st 
import pandas as pd
import numpy as np
import io

@st.cache_data
def convert_df_to_excel(df):
    """Convertit un DataFrame en objet Excel in-memory pour le téléchargement."""
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        df.to_excel(writer, index=False, sheet_name='Sheet1')
    return output.getvalue()


def perform_pps_systematic(df_base_sorted_stratum, n_to_sample, col_id, col_taille, seed):
    """
    Effectue le tirage PPS systématique stratifié.
    Respecte la logique statistique (RG 4.1, RG 3.1).
    Équivalent à 'rsz ... alt(sys)'.
    
    NE MODIFIEZ PAS CETTE FONCTION SANS VALIDATION STATISTIQUE.
    """
    np.random.seed(seed)
    
    N_h = len(df_base_sorted_stratum)
    M_h = df_base_sorted_stratum[col_taille].sum()
    
    # RG 4.1: Tirage Exhaustif (Cas de recensement)
    if n_to_sample >= N_h:
        return df_base_sorted_stratum
    
    # Cas Standard: Tirage PPS Systématique
    if n_to_sample > 0 and M_h > 0:
        k = M_h / n_to_sample  # Intervalle de sondage
        start = np.random.uniform(0, k)  # Point de départ aléatoire
        points = [start + (i * k) for i in range(n_to_sample)]
        
        df_work = df_base_sorted_stratum.copy()
        df_work['cumsum_taille'] = df_work[col_taille].cumsum()
        
        # Logique de sélection systématique
        selected_indices = []
        for point in points:
            # Trouve la première école dont la cumsum est >= au point de tirage
            try:
                idx = df_work[df_work['cumsum_taille'] >= point].index[0]
                if idx not in selected_indices:
                    selected_indices.append(idx)
            except IndexError:
                pass 
        
        return df_work.loc[selected_indices]
    
    return pd.DataFrame()


def perform_pps_wor(data_stratum, n_to_sample, weight_col, seed):
    """
    Effectue un tirage PPS sans remplacement (WOR - Without Replacement).
    Équivalent à 'gsample [w=weight], strata(...) wor'.
    Utilise pd.sample qui est optimisé.
    """
    if n_to_sample >= len(data_stratum):
        return data_stratum
    
    return data_stratum.sample(
        n=n_to_sample, 
        weights=weight_col, 
        replace=False, 
        random_state=seed
    )


def find_replacement_schools(df_base_sorted_stratum, sampled_ids, id_col):
    """
    Trouve une école de remplacement pour chaque école tirée dans une strate.
    L'école de remplacement est la 'suivante' dans la liste triée qui n'a pas été tirée.
    """
    replacements = {}
    all_ids_list = df_base_sorted_stratum[id_col].tolist()

    for sampled_id in sampled_ids:
        try:
            current_index = all_ids_list.index(sampled_id)

            # Chercher le prochain remplacement valide
            replacement_id = None
            for i in range(current_index + 1, len(all_ids_list)):
                if all_ids_list[i] not in sampled_ids:
                    replacement_id = all_ids_list[i]
                    break  # Remplacement trouvé

            # Si on est à la fin, chercher au début
            if replacement_id is None:
                for i in range(0, current_index):
                    if all_ids_list[i] not in sampled_ids:
                        replacement_id = all_ids_list[i]
                        break

            replacements[sampled_id] = replacement_id

        except ValueError:
            continue  # ID non trouvé, ne peut pas assigner de remplaçant
    
    return replacements


def run_sampling_engine(config):
    """
    Contrôleur principal du moteur de tirage.
    Prend un dictionnaire 'config' de l'UI et retourne le DataFrame échantillon.
    """
    df = config['data']
    id_col = config['id_col']
    mos_col = config['mos_col']
    strata_col = config['strata_col']
    df_strates = config['df_strates_alloc']  # Contient le n_h (manuel ou auto)
    algo = config['algorithm']
    seed = config['seed']
    gen_replacements = config['replacements']

    final_sample_df_list = []

    # S'assurer que le tri est constant (comme 'consorting' dans Stata/rsz)
    df_sorted = df.sort_values(by=[strata_col, mos_col, id_col])

    for _, strate_row in df_strates.iterrows():
        strate_id = strate_row[strata_col]
        n_h = int(strate_row['n_h'])  # Nb à tirer (défini par l'UI)

        if n_h == 0:
            continue

        df_stratum_sorted = df_sorted[df_sorted[strata_col] == strate_id].copy()

        # Sélection de l'algorithme
        if algo == 'sys':  # PPS Systématique
            sampled_stratum_df = perform_pps_systematic(
                df_base_sorted_stratum=df_stratum_sorted,
                n_to_sample=n_h,
                col_id=id_col,
                col_taille=mos_col,
                seed=seed
            )
        else:  # 'wor' - PPS Sans Remplacement
            sampled_stratum_df = perform_pps_wor(
                data_stratum=df_stratum_sorted,
                n_to_sample=n_h,
                weight_col=mos_col,
                seed=seed
            )

        # Gestion des remplacements
        if gen_replacements and not sampled_stratum_df.empty:
            sampled_ids = sampled_stratum_df[id_col].tolist()
            replacement_map = find_replacement_schools(
                df_stratum_sorted, sampled_ids, id_col
            )
            sampled_stratum_df['Replacement_School_ID'] = sampled_stratum_df[id_col].map(replacement_map)

        final_sample_df_list.append(sampled_stratum_df)

    if final_sample_df_list:
        final_df = pd.concat(final_sample_df_list, ignore_index=True)
        return final_df
    
    return pd.DataFrame()
