import io
import pandas as pd
import streamlit as st
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

def _add_df_to_doc(doc, df):
    """Helper pour ajouter un DataFrame Pandas à un document Word."""
    # Ajoute la table
    table = doc.add_table(df.shape[0] + 1, df.shape[1])
    table.style = 'Light Grid Accent 1'
    table.autofit = True

    # Ajoute les en-têtes
    for j, col in enumerate(df.columns):
        table.cell(0, j).text = str(col)

    # Ajoute les données
    for i in range(df.shape[0]):
        for j in range(df.shape[1]):
            table.cell(i + 1, j).text = str(df.iloc[i, j])
    
    # Ajuster la largeur des colonnes (exemple)
    for col in table.columns:
        col.width = Cm(4)  # Largeur fixe

@st.cache_data
def generate_word_export(title, intro_text, results_dict={}, tables_dict={}, charts_dict={}):
    """
    Crée un document .docx professionnel en mémoire.
    charts_dict doit contenir des objets BytesIO d'images.
    """
    doc = Document()
    
    # Titre
    doc.add_heading(title, level=1)

    # Introduction
    doc.add_paragraph(intro_text)

    # Résultats Clés (KPIs)
    if results_dict:
        doc.add_heading("Résultats Clés", level=2)
        for key, value in results_dict.items():
            p = doc.add_paragraph()
            p.add_run(f"{key}: ").bold = True
            p.add_run(str(value))

    # Tableaux
    if tables_dict:
        doc.add_heading("Tableaux Détaillés", level=2)
        for table_title, df in tables_dict.items():
            doc.add_heading(table_title, level=3)
            _add_df_to_doc(doc, df)
            doc.add_paragraph()  # Espace

    # Graphiques
    if charts_dict:
        doc.add_heading("Visualisations", level=2)
        for chart_title, img_buffer in charts_dict.items():
            doc.add_heading(chart_title, level=3)
            doc.add_picture(img_buffer, width=Cm(15.0))
            doc.add_paragraph()

    # Sauvegarde en mémoire
    f = io.BytesIO()
    doc.save(f)
    f.seek(0)
    return f.getvalue()
