import os
import shutil
import zipfile

def generate_latex_content(df_climate, df_pokemon):
    """
    Generates the content for the LaTeX report, including the comparison challenge.
    """
    
    # --- Reto Opcional: Comparación ---
    # Metrics for Climate
    clim_rows, clim_cols = df_climate.shape if not df_climate.empty else (0,0)
    
    # Metrics for Pokemon
    poke_rows, poke_cols = df_pokemon.shape if not df_pokemon.empty else (0,0)
    
    comparison_text = f"""
    \\section{{Reto Opcional: Comparación de Datasets}}
    
    Se realizó un análisis comparativo profundo entre los datos climáticos (Open-Meteo) y los datos de Pokémon (PokéAPI).
    
    \\subsection{{Análisis Estructural}}
    \\begin{{itemize}}
        \\item \\textbf{{Clima:}} {clim_rows} registros. Datos continuos (Series de Tiempo). Baja varianza, alta predictibilidad.
        \\item \\textbf{{Pokémon:}} {poke_rows} registros. Datos discretos/categóricos. Alta varianza y presencia de outliers extremos.
    \\end{{itemize}}
        
    \\subsection{{Visualización Comparativa}}
    
    Para comparar dos fuentes de naturaleza tan distinta, normalizamos los valores (Z-Score) de \\texttt{{Temperatura}} y \\texttt{{Peso}}.
    
    \\begin{{figure}}[H]
        \\centering
        \\includegraphics[width=0.8\\textwidth]{{graf6.png}}
        \\caption{{Comparación de Distribución Normalizada (Boxplot). Nótese la estabilidad compacta del Clima frente a la dispersión extrema (outliers) en Pokémon.}}
    \\end{{figure}}
    
    \\subsection{{Correlaciones Internas}}
    
    \\begin{{figure}}[H]
        \\centering
        \\begin{{minipage}}{{0.45\\textwidth}}
            \\centering
            \\includegraphics[width=\\textwidth]{{graf4.png}}
            \\caption{{Correlación Clima}}
        \\end{{minipage}}
        \\hfill
        \\begin{{minipage}}{{0.45\\textwidth}}
            \\centering
            \\includegraphics[width=\\textwidth]{{graf5.png}}
            \\caption{{Correlación Pokémon}}
        \\end{{minipage}}
    \\end{{figure}}
    
    En el clima, las variables están fuertemente acopladas. En Pokémon, se observa una correlación positiva lógica entre Peso y Altura, pero independencia respecto a la Experiencia Base.
    """

    latex_code = r"""
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[spanish]{babel}
\usepackage{graphicx}
\usepackage{geometry}
\usepackage{float}
\usepackage{subcaption}
\geometry{a4paper, margin=1in}

\title{Informe Ejecutivo: Análisis de Datos Mediante APIs}
\author{Estudiante de Maestría IA}
\date{\today}

\begin{document}

\maketitle

\section{Objetivo del Proyecto}
El objetivo es demostrar la capacidad de interactuar con APIs públicas, procesar datos con \texttt{pandas}, y generar visualizaciones estadísticas. Se compararon dos fuentes de datos dispares para analizar diferencias estructurales y de contenido.

\section{Análisis de APIs}

\subsection{API 1: Open-Meteo (Clima)}
Se obtuvieron datos horarios de temperatura y humedad para Lima, Perú.
\begin{itemize}
    \item \textbf{Variables:} Tiempo, Temperatura (2m), Humedad Relativa.
    \item \textbf{Observación:} Los datos siguen un patrón cíclico diario predecible.
\end{itemize}

\subsection{API 2: PokéAPI (Pokémon)}
Se extrajeron características físicas de una muestra de Pokémon.
\begin{itemize}
    \item \textbf{Variables:} Nombre, Altura, Peso, Experiencia Base.
    \item \textbf{Observación:} Datos heterogéneos con gran variabilidad entre especies.
\end{itemize}

\section{Visualizaciones Básicas}

\begin{figure}[H]
    \centering
    \includegraphics[width=0.7\textwidth]{graf1.png}
    \caption{Variación de Temperatura en el Tiempo (Serie Temporal)}
\end{figure}

\begin{figure}[H]
    \centering
    \includegraphics[width=0.7\textwidth]{graf2.png}
    \caption{Distribución de Humedad Relativa (Histograma)}
\end{figure}

\begin{figure}[H]
    \centering
    \includegraphics[width=0.7\textwidth]{graf3.png}
    \caption{Relación Altura vs Peso en Pokémon (Scatter Plot)}
\end{figure}

% COMPARISON SECTION
""" + comparison_text + r"""

\section{Conclusiones}
\begin{enumerate}
    \item \textbf{Automatización:} Python permite la ingesta eficiente de datos heterogéneos (JSON anidado vs Time-Series simple).
    \item \textbf{Visualización:} Seaborn facilitó la identificación rápida de patrones: ciclos en el clima y clústeres en los atributos de Pokémon.
    \item \textbf{Exportación:} La consolidación en Excel permite compartir los resultados procesados de manera universal.
\end{enumerate}

\end{document}
"""
    return latex_code

def create_overleaf_zip(base_dir, graphics_dir, latex_content):
    """
    Creates a zip file compatible with Overleaf.
    """
    zip_dir = os.path.join(base_dir, 'overleaf_project')
    if os.path.exists(zip_dir):
        shutil.rmtree(zip_dir)
    os.makedirs(zip_dir)
    
    # Write main.tex
    with open(os.path.join(zip_dir, 'main.tex'), 'w') as f:
        f.write(latex_content)
    
    # Copy images
    # Update to include all 6 generated images
    for img in ['graf1.png', 'graf2.png', 'graf3.png', 'graf4.png', 'graf5.png', 'graf6.png']:
        src = os.path.join(graphics_dir, img)
        if os.path.exists(src):
            shutil.copy(src, os.path.join(zip_dir, img))
            
    # Zip it
    zip_filename = os.path.join(base_dir, 'proyecto_overleaf.zip')
    with zipfile.ZipFile(zip_filename, 'w') as zipf:
        for root, dirs, files in os.walk(zip_dir):
            for file in files:
                zipf.write(os.path.join(root, file), file)
                
    print(f"Overleaf project created at: {zip_filename}")
    return zip_filename
