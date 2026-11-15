# Caracterización de textos con spaCy

Proyecto de análisis de mensajes en español del corpus **Hatemedia**, desarrollado en Python y Google Colab. El objetivo es explorar características lingüísticas y estudiar si aportan información para distinguir mensajes con odio de mensajes sin odio.

Este repositorio documenta mi trabajo y los resultados obtenidos. **No contiene un clasificador de odio entrenado**: se centra en la extracción de características y su comparación estadística.

## Qué se ha hecho

- Lectura y validación del CSV con pandas.
- Recuento del corpus completo: **575.029 registros**.
- Procesamiento de los **primeros 10.000 comentarios** con `es_core_news_md` de spaCy, utilizando `nlp.pipe` por lotes.
- Creación de dos grupos a partir de `INTENSIDAD`:
  - **NO ODIO:** intensidad igual a 0.
  - **ODIO:** intensidad mayor que 0.
- Cálculo de palabras, oraciones y presencia de entidades nombradas.
- Extracción de cuatro características adicionales:
  1. Diversidad léxica.
  2. Proporción de adjetivos.
  3. Proporción de signos de exclamación.
  4. Longitud media de las palabras.
- Comparación mediante Mann–Whitney U y la prueba exacta de Fisher, con corrección de Holm y tamaño del efecto por rangos para las características numéricas.

## Resultados principales

La muestra analizada contiene **9.252 mensajes sin odio** y **748 con odio**.

| Medida | Sin odio | Con odio |
| --- | ---: | ---: |
| Palabras por comentario, media | 20,0569 | 21,2045 |
| Oraciones por comentario, media | 1,7796 | 1,7701 |
| Comentarios con alguna entidad nombrada | 33,9062 % | 37,5668 % |
| Diversidad léxica por comentario, media | 0,9276 | 0,9288 |
| Proporción de adjetivos por comentario, media | 0,0814 | 0,0960 |
| Proporción de exclamaciones por comentario, media | 0,0064 | 0,0086 |
| Caracteres por palabra, media de las medias por comentario | 4,6591 | 4,7473 |

Se contabilizan como palabras los tokens alfabéticos (`token.is_alpha`). Las proporciones se calculan por comentario antes de obtener la media por grupo. Las medidas que requieren palabras excluyen los comentarios sin tokens alfabéticos cuando su valor no está definido.

Solo la **proporción de adjetivos** presenta una diferencia significativa después de ajustar las siete pruebas: **p ajustado = 0,02586**, con un efecto por rangos pequeño (**0,0613**).

La significación estadística no demuestra capacidad de clasificación. Estos resultados no permiten afirmar que las características identifiquen el odio de forma fiable por sí solas.

## Cómo ejecutarlo

1. Abrir el notebook `.ipynb` del repositorio en [Google Colab](https://colab.research.google.com/).
2. Descargar el dataset desde [Zenodo](https://zenodo.org/records/17523064).
3. Subir `02Dataset_anonimizado.csv` al almacenamiento de la sesión de Colab.
4. Comprobar que `filename` apunta a `/content/02Dataset_anonimizado.csv`.
5. Ejecutar las celdas en orden. El notebook instala spaCy y descarga el modelo `es_core_news_md`.

El CSV ocupa aproximadamente **418,5 MB** y debe obtenerse por separado; no está integrado en el notebook. Los archivos subidos a una sesión de Colab son temporales.

El notebook utiliza pandas, spaCy, NumPy, SciPy y tqdm. Se conserva ejecutado, con sus resultados visibles. Al ejecutarlo de nuevo pueden cambiar contadores, identificadores y metadatos de Colab o de widgets aunque los resultados sean iguales.

## Limitaciones

- Se analizan los primeros 10.000 registros, no una muestra aleatoria del corpus completo.
- Existe desequilibrio entre los grupos.
- El archivo se lee con Latin-1 como solución provisional. Se detectaron secuencias de caracteres mal representadas que se conservaron sin reparación automática.
- La tokenización, la segmentación de oraciones y las entidades dependen del modelo; pueden contener errores.
- No se ha comprobado la independencia entre mensajes. Duplicados o mensajes del mismo autor podrían afectar a la interpretación estadística.
- No se ha evaluado el rendimiento predictivo en un conjunto de prueba independiente.

## Datos y documentación

- **Dataset:** Said-Hung, E. (2025). *Dataset ejemplo de datos recabados en Hatemedia*. [DOI: 10.5281/zenodo.17523064](https://doi.org/10.5281/zenodo.17523064).
- **Licencia del dataset:** [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Esta licencia corresponde a los datos y no establece por sí misma la licencia del código del repositorio.
- [Modelo español de spaCy](https://spacy.io/models/es#es_core_news_md).
- [Documentación de spaCy](https://spacy.io/api/doc).

---

<!-- colab-notebooks:start -->
[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/carrodher/procesamiento-lenguaje-natural/blob/main/actividad-01/caracteristicasOdio.ipynb)

Los datos externos deben descargarse y cargarse en la sesión según las instrucciones de cada actividad.
<!-- colab-notebooks:end -->
