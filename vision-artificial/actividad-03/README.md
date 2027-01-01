# Análisis de la deforestación mediante segmentación de imágenes

Proyecto de Visión Artificial sobre la evolución de las zonas clasificadas como no bosque en el entorno de **Jamanxim**, en la Amazonia brasileña, entre 2000 y 2019. Se comparan técnicas de segmentación por umbral y por color a partir de una animación de imágenes Landsat en color natural publicada por NASA Earth Observatory.

El cuaderno genera máscaras, superficies estimadas, gráficos y superposiciones para su análisis. **Las áreas calculadas son estimaciones de píxeles clasificados como no bosque, no medidas validadas de pérdida forestal.**

## Qué se ha hecho

- Se han extraído los 20 fotogramas anuales del GIF original y se ha aplicado el mismo recorte para excluir los rótulos y la escala.
- Se ha definido una máscara de validez para excluir píxeles potencialmente nubosos u oscuros y una zona válida común a todos los años.
- Se han comparado cuatro métodos: **Otsu sobre exceso de verde (ExG)**, **ExG relativo a la mediana anual**, **Lab** y **HSV**.
- Se ha estimado la superficie clasificada como no bosque con la escala aproximada de **20 km por 51 píxeles** y se han calculado las variaciones netas entre años.
- Se han generado tablas CSV, gráficas, máscaras y superposiciones de las detecciones sobre las imágenes originales.

## Resultados principales

En la última ejecución analizada, la zona válida común comprende **523.738 píxeles** (el **99,65 %** del recorte). Las áreas estimadas como no bosque en 2019 son:

| Método | Superficie aproximada |
| --- | ---: |
| Otsu sobre ExG | 24.731 km² |
| ExG relativo | 13.720 km² |
| Lab | 14.560 km² |
| HSV | 8.659 km² |

La inspección visual muestra una sobreclasificación apreciable con Otsu en 2000. Los otros métodos presentan una caída de la superficie clasificada entre 2014 y 2015 y un aumento en 2016; estas diferencias no permiten por sí solas identificar cambios reales de cobertura ni atribuirlos a políticas de conservación. Las cifras de la tabla están redondeadas al kilómetro cuadrado.

## Cómo ejecutarlo

1. Abrir el [cuaderno en Google Colab](https://colab.research.google.com/drive/1jnhowgYN3ViaDUBrQWjJpuXuZio6Fdkp?usp=sharing).
2. Cargar en Colab el GIF original de la actividad con el nombre `imagen.gif`, de manera que esté disponible en `/content/imagen.gif`. Comprobar que contiene los 20 fotogramas correspondientes a 2000–2019.
3. Ejecutar las celdas en orden. El cuaderno usa NumPy, pandas, Matplotlib, Pillow y OpenCV; si fuera necesario instalarlos, ejecutar `python -m pip install numpy pandas matplotlib pillow opencv-python` en un entorno compatible.
4. Revisar las tablas, las gráficas y las superposiciones. Al finalizar se crea un ZIP con los resultados; descargarlo desde el panel de archivos de Colab antes de cerrar la sesión.

La ejecución analizada utiliza un recorte de `(0, 30, 720, 760)` y la escala `(20/51)² km²` por píxel. Los parámetros de segmentación son `DELTA_EXG = -0.22`, `D_LAB = 7.0` y `H_MIN, H_MAX, S_MIN = 0.22, 0.48, 0.20`. No se aplican apertura, cierre ni filtrado por área en la ejecución final.

## Limitaciones

- La imagen de partida es un GIF RGB cuantizado: no contiene las bandas radiométricas originales ni georreferenciación y puede presentar variaciones de iluminación y color entre años.
- El filtro de nubes y oscuridad es heurístico; puede dejar pasar nubes o excluir píxeles de bosque oscuro. La zona válida común no garantiza que el terreno esté libre de nubes.
- Las zonas clasificadas como no bosque pueden incluir otras coberturas. Sin datos de referencia independientes no se puede determinar la precisión de cada método.
- Las diferencias anuales son cambios netos de clasificación, no tasas confirmadas de deforestación o regeneración. Tampoco permiten evaluar causalmente la eficacia de las políticas de conservación.
- Los resultados dependen de los umbrales y de las características de cada fotograma; no se ha realizado una evaluación exhaustiva de sensibilidad en la ejecución final.

## Datos y documentación

- **Datos:** [Making Sense of Amazon Deforestation Patterns](https://earthobservatory.nasa.gov/images/145888/making-sense-of-amazon-deforestation-patterns), NASA Earth Observatory. Consultar las condiciones de uso antes de redistribuir imágenes.
- Otsu, N. (1979). *A threshold selection method from gray-level histograms*. IEEE Transactions on Systems, Man, and Cybernetics, 9(1), 62–66. https://doi.org/10.1109/TSMC.1979.4310076
- Woebbecke, D. M. et al. (1995). *Color indices for weed identification under various soil, residue, and lighting conditions*. Transactions of the ASAE, 38(1), 259–269. https://doi.org/10.13031/2013.27838
- [Documentación de OpenCV](https://docs.opencv.org/).
- [Documentación de NumPy](https://numpy.org/doc/).
- [Documentación de pandas](https://pandas.pydata.org/docs/).
- [Documentación de Matplotlib](https://matplotlib.org/stable/).

---

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1jnhowgYN3ViaDUBrQWjJpuXuZio6Fdkp?usp=sharing)
