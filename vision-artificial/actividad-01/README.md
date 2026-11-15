# Mejora de imagen: operaciones elementales

Proyecto de mejora de imágenes nocturnas de la base de datos **The Dark Face**, desarrollado como actividad de Visión Artificial. El objetivo es estudiar técnicas de ajuste de intensidad, procesamiento del histograma y operaciones aritméticas, y comparar su efecto en la visibilidad de los detalles.

Este repositorio reúne el material de partida y documentará el procedimiento y los resultados. **El cuaderno genera datos y figuras para el análisis, pero no redacta la memoria ni selecciona automáticamente los resultados finales**: parte de los ejemplos docentes y utiliza imágenes de Dark Face.

## Qué se ha hecho

- Se dispone de cuatro imágenes en [`imagenes_originales/`](imagenes_originales/): `1013.png`, `1245.png`, `1430.png` y `1455.png`.
- Se ha incorporado el cuaderno de referencia [`Laboratorio VA.ipynb`](<Laboratorio VA.ipynb>), con ejemplos de lectura, visualización y procesamiento de imágenes.
- El cuaderno inspecciona las cuatro imágenes y compara, para cada una, el original, ajuste lineal, gamma, ecualización global, CLAHE y dos cadenas de operaciones.

## Resultados principales

El cuaderno genera imágenes procesadas, comparaciones visuales, histogramas, indicadores descriptivos y un registro de parámetros y versiones para cada ejecución. La selección justificada y la interpretación crítica de los resultados siguen pendientes.

## Cómo ejecutarlo

1. Abrir [`Laboratorio VA.ipynb`](<Laboratorio VA.ipynb>) en Jupyter o en [Google Colab](https://colab.research.google.com/github/carrodher/vision-artificial/blob/main/actividad-01/Laboratorio%20VA.ipynb).
2. En un entorno local, instalar Jupyter, NumPy, Matplotlib y OpenCV: `python -m pip install jupyter numpy matplotlib opencv-python`.
3. En Colab, ejecutar la primera celda y seleccionar exactamente cuatro archivos PNG en el diálogo de subida. Sus nombres pueden variar; el cuaderno los ordena alfabéticamente y utiliza el primero en los ejemplos. En Jupyter local, ejecutar desde `actividad-01` o la raíz del repositorio, con exactamente cuatro PNG en `actividad-01/imagenes_originales/`. Las imágenes subidas a Colab son temporales.
4. Ejecutar todas las celdas, revisar los parámetros iniciales y estudiar las alternativas de cada imagen. Se genera un ZIP con imágenes, figuras, indicadores y configuración; en Colab, descargarlo desde el panel Archivos antes de cerrar la sesión.

Al visualizar imágenes leídas con OpenCV mediante Matplotlib, hay que revisar la conversión de BGR a RGB y utilizar escalas comparables.

## Limitaciones

- Las alternativas son exploratorias: hay que seleccionar y justificar un tratamiento adecuado para cada imagen e interpretar visualmente los resultados.
- Las pruebas de mejora usan escala de grises, por lo que no conservan la información de color.
- Los parámetros son orientativos; las métricas de intensidad, contraste, entropía y extremos no demuestran por sí solas una mejora de calidad. Las imágenes deben tener 8 bits por canal.
- Un cambio de brillo o contraste no demuestra por sí solo una mejora global; habrá que considerar también el ruido, la saturación y los artefactos.

## Datos y documentación

- **Dataset:** [The Dark Face en Kaggle](https://www.kaggle.com/datasets/soumikrakshit/dark-face-dataset), indicado en el enunciado. Consulta las condiciones de uso de los datos antes de redistribuirlos.
- Yang, W. et al. (2020). *Advancing Image Understanding in Poor Visibility Environments: A Collective Benchmark Study*. IEEE Transactions on Image Processing, 29, 5737–5752.
- [Documentación de OpenCV](https://docs.opencv.org/).
- [Documentación de NumPy](https://numpy.org/doc/).
- [Documentación de Matplotlib](https://matplotlib.org/stable/).

---

<!-- colab-notebooks:start -->
[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/carrodher/vision-artificial/blob/main/actividad-01/Laboratorio%20VA.ipynb)

El cuaderno requiere que las imágenes seleccionadas estén disponibles en el entorno de ejecución.
<!-- colab-notebooks:end -->
