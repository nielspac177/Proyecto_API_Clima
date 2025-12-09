# Análisis de Datos Mediante APIs - Programación para ML

Este proyecto consume dos APIs públicas (Open-Meteo y PokéAPI) para obtener, procesar y visualizar datos utilizando Python.

## Estructura del Proyecto

```
Proyecto_API_Clima/
│── main.py                  # Script principal
│── api_clima.py             # Cliente API Open-Meteo
│── api_segunda.py           # Cliente PokéAPI
│── helpers/                 # Utilidades y generador de reportes
│── datos_exportados/        # Archivos Excel generados
│── graficos/                # Visualizaciones (PNG)
│── informe/                 # Informe ejecutivo y proyecto LaTeX/Overleaf
└── venv/                    # Entorno virtual (no subir a git)
```

## Requisitos

Instalar las dependencias:

```bash
pip install requests pandas matplotlib seaborn openpyxl
```

## Ejecución

Para ejecutar el pipeline completo:

```bash
python main.py
```

## Resultados

El script generará:
1.  Estadísticas en consola.
2.  Un archivo Excel con dos hojas (`Clima`, `Pokemon`).
3.  6 gráficos comparativos en `graficos/`.
4.  Un archivo ZIP listo para Overleaf en `proyecto_overleaf.zip`.

