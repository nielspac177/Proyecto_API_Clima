# Informe Ejecutivo: Análisis de Datos Mediante APIs

**Fecha:** 9 de Diciembre de 2025
**Curso:** Programación para Machine Learning

---

## 1. Objetivo del Proyecto

El objetivo principal de este proyecto es demostrar la capacidad de interactuar con APIs públicas utilizando Python, procesar los datos obtenidos (limpieza y estructuración), realizar un análisis exploratorio básico mediante estadísticas descriptivas y visualizaciones, y finalmente exportar los resultados consolidados para su uso posterior. Se busca integrar conocimientos de librerías como `requests`, `pandas`, `matplotlib` y `seaborn`.

---

## 2. Descripción de las APIs Utilizadas

### API 1: Open-Meteo (Datos Climáticos)
- **Descripción:** API gratuita de pronóstico del tiempo.
- **Datos Extraídos:** Temperatura (2m) y Humedad Relativa (2m) por hora.
- **Ubicación:** Lima, Perú.
- **Justificación:** Provee datos de series temporales ideales para visualizar tendencias.

### API 2: PokéAPI (Datos de Pokémon)
- **Descripción:** API RESTful que provee datos sobre el universo Pokémon.
- **Datos Extraídos:** Nombre, Altura, Peso y Experiencia Base de los primeros 50 Pokémon.
- **Justificación:** Estructura JSON anidada que requiere extracción específica, ideal para practicar manipulación de datos.

---

## 3. Resultados Clave y Estadísticas

*(Inserte aquí captura de pantalla de la consola mostrando `df.describe()` para ambos datasets)*

### Resumen Climático:
Se observó la variación de temperatura y humedad en un periodo de pronóstico. Los datos permiten identificar ciclos diarios de temperatura.

### Resumen Pokémon:
Se analizaron las características físicas de una muestra de Pokémon. Se calculó la correlación entre peso y altura, y la distribución de experiencia base.

---

## 4. Visualizaciones Generadas

Las siguientes visualizaciones se encuentran en la carpeta `graficos/`:

### Gráfico 1: Variación de Temperatura (Line Plot)
Muestra la evolución de la temperatura (°C) a lo largo del tiempo pronosticado.
![Temperatura](graficos/graf1.png)

### Gráfico 2: Distribución de Humedad (Histograma)
Muestra la frecuencia de los distintos niveles de humedad relativa.
![Humedad](graficos/graf2.png)

### Gráfico 3: Relación Altura vs Peso (Scatter Plot)
Muestra la relación entre la altura y el peso de los Pokémon, coloreados por su experiencia base.
![Pokemon](graficos/graf3.png)

---

## 5. Exportación de Datos

Los datos procesados han sido exportados exitosamente al archivo Excel:
`datos_exportados/resultados.xlsx`

El archivo contiene dos hojas:
1. **Clima:** Datos horarios de temperatura y humedad.
2. **Pokemon:** Lista de Pokémon con sus atributos físicos.

*(Inserte aquí captura de pantalla del archivo Excel abierto)*

---

## 6. Conclusiones

1.  **Comparación de APIs:**
    - **Open-Meteo:** Es una API muy eficiente para datos numéricos y series temporales. No requiere autenticación compleja, lo que facilita su integración rápida. La estructura de respuesta es compacta (arrays paralelos).
    - **PokéAPI:** Requiere múltiples llamadas (una por ítem para detalles) o manejo de paginación. La estructura es más jerárquica y verbosa, lo que exige un procesamiento más cuidadoso para aplanar los datos en un DataFrame.

2.  **Aprendizajes:**
    - La automatización de la recolección de datos permite análisis en tiempo real o programados.
    - `pandas` es fundamental para transformar JSONs crudos en estructuras tabulares analizables.
    - La visualización es clave para detectar patrones (e.g., ciclos día/noche en clima, correlación positiva peso/altura en Pokémon).

---
*Generado automáticamente por el Asistente de IA.*

