import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from api_clima import get_climate_data, process_climate_data
from api_segunda import get_pokemon_data, process_pokemon_data
from helpers.utils import ensure_directories, save_dataframe_to_excel, print_header
from helpers.latex_generator import generate_latex_content, create_overleaf_zip

# Constants
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
GRAPHICS_DIR = os.path.join(BASE_DIR, 'graficos')
EXPORT_DIR = os.path.join(BASE_DIR, 'datos_exportados')
EXCEL_FILE = os.path.join(EXPORT_DIR, 'resultados.xlsx')
INFORME_DIR = os.path.join(BASE_DIR, 'informe')

def generate_visualizations(df_climate, df_pokemon):
    """
    Generates and saves visualizations using Matplotlib and Seaborn.
    Now includes comparison plots.
    """
    print_header("Generating Visualizations")
    
    # Set style
    sns.set_theme(style="whitegrid")
    
    # --- EXISTING PLOTS ---
    
    # 1. Line Plot: Temperature over Time
    if not df_climate.empty:
        plt.figure(figsize=(10, 6))
        sns.lineplot(data=df_climate, x='Time', y='Temperature_C', color='red')
        plt.title('Temperature Variation Over Time (Lima, Peru)')
        plt.xlabel('Date & Time')
        plt.ylabel('Temperature (°C)')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(os.path.join(GRAPHICS_DIR, 'graf1.png'))
        plt.close()
        print(f"Saved {os.path.join(GRAPHICS_DIR, 'graf1.png')}")

        # 2. Histogram: Humidity Distribution
        plt.figure(figsize=(10, 6))
        sns.histplot(df_climate['Humidity_Rel_%'], bins=20, kde=True, color='blue')
        plt.title('Distribution of Relative Humidity')
        plt.xlabel('Humidity (%)')
        plt.ylabel('Frequency')
        plt.tight_layout()
        plt.savefig(os.path.join(GRAPHICS_DIR, 'graf2.png'))
        plt.close()
        print(f"Saved {os.path.join(GRAPHICS_DIR, 'graf2.png')}")
        
        # 4. Correlation Heatmap (Climate)
        plt.figure(figsize=(8, 6))
        # Select numeric columns only
        numeric_climate = df_climate.select_dtypes(include=[np.number])
        sns.heatmap(numeric_climate.corr(), annot=True, cmap='coolwarm', vmin=-1, vmax=1)
        plt.title('Correlation Heatmap: Climate Variables')
        plt.tight_layout()
        plt.savefig(os.path.join(GRAPHICS_DIR, 'graf4.png'))
        plt.close()
        print(f"Saved {os.path.join(GRAPHICS_DIR, 'graf4.png')}")

    # 3. Scatter Plot: Pokemon Height vs Weight
    if not df_pokemon.empty:
        plt.figure(figsize=(10, 6))
        sns.scatterplot(data=df_pokemon, x='Height', y='Weight', hue='Base_Experience', size='Base_Experience', palette='viridis')
        plt.title('Pokemon Height vs Weight')
        plt.xlabel('Height')
        plt.ylabel('Weight')
        plt.legend(title='Base Exp', bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.tight_layout()
        plt.savefig(os.path.join(GRAPHICS_DIR, 'graf3.png'))
        plt.close()
        print(f"Saved {os.path.join(GRAPHICS_DIR, 'graf3.png')}")

        # 5. Correlation Heatmap (Pokemon)
        plt.figure(figsize=(8, 6))
        numeric_pokemon = df_pokemon.select_dtypes(include=[np.number])
        sns.heatmap(numeric_pokemon.corr(), annot=True, cmap='viridis')
        plt.title('Correlation Heatmap: Pokemon Attributes')
        plt.tight_layout()
        plt.savefig(os.path.join(GRAPHICS_DIR, 'graf5.png'))
        plt.close()
        print(f"Saved {os.path.join(GRAPHICS_DIR, 'graf5.png')}")

    # --- COMPARISON PLOT ---
    
    # 6. Normalized Distribution Comparison (Boxplot)
    if not df_climate.empty and not df_pokemon.empty:
        plt.figure(figsize=(10, 6))
        
        # Normalize/Standardize relevant columns to compare distribution shapes
        # (Value - Mean) / Std
        temp_norm = (df_climate['Temperature_C'] - df_climate['Temperature_C'].mean()) / df_climate['Temperature_C'].std()
        weight_norm = (df_pokemon['Weight'] - df_pokemon['Weight'].mean()) / df_pokemon['Weight'].std()
        
        data_comp = pd.DataFrame({
            'Normalized Temperature': temp_norm,
            'Normalized Pokemon Weight': weight_norm
        })
        
        # Melt for seaborn boxplot
        data_melted = data_comp.melt(var_name='Dataset Variable', value_name='Z-Score (Standardized Value)')
        
        sns.boxplot(data=data_melted, x='Dataset Variable', y='Z-Score (Standardized Value)', palette="Set2")
        plt.title('Comparison of Data Distribution Stability\n(Climate Stability vs Pokemon Diversity)')
        plt.tight_layout()
        plt.savefig(os.path.join(GRAPHICS_DIR, 'graf6.png'))
        plt.close()
        print(f"Saved {os.path.join(GRAPHICS_DIR, 'graf6.png')}")

def main():
    # 1. Setup
    ensure_directories([GRAPHICS_DIR, EXPORT_DIR, INFORME_DIR])
    
    # 2. Fetch & Process Climate Data
    df_climate = get_climate_data()
    process_climate_data(df_climate)
    
    # 3. Fetch & Process Second API Data (Pokemon)
    df_pokemon = get_pokemon_data(limit=50)
    process_pokemon_data(df_pokemon)
    
    # 4. Export to Excel
    print_header("Exporting Data")
    if not df_climate.empty:
        save_dataframe_to_excel(df_climate, EXCEL_FILE, sheet_name='Clima')
    
    if not df_pokemon.empty:
        save_dataframe_to_excel(df_pokemon, EXCEL_FILE, sheet_name='Pokemon')
        
    # 5. Generate Visualizations
    generate_visualizations(df_climate, df_pokemon)
    
    # 6. Generate Overleaf/LaTeX Project
    print_header("Generating LaTeX Report")
    latex_content = generate_latex_content(df_climate, df_pokemon)
    
    # Save .tex locally just in case
    with open(os.path.join(INFORME_DIR, 'informe.tex'), 'w') as f:
        f.write(latex_content)
        
    # Create Zip
    create_overleaf_zip(BASE_DIR, GRAPHICS_DIR, latex_content)
    
    print_header("Process Complete")
    print(f"Check {EXPORT_DIR} for data and {GRAPHICS_DIR} for plots.")
    print(f"Overleaf Zip: {os.path.join(BASE_DIR, 'proyecto_overleaf.zip')}")

if __name__ == "__main__":
    main()
