# Clasificación de textos con embeddings y transformers

Proyecto de clasificación multiclase de mensajes del corpus **20 Newsgroups**, desarrollado en Python y Google Colab. El objetivo es explorar el preprocesamiento de textos y comparar una red neuronal clásica con un modelo basado en transformers.

Este repositorio documenta las ejecuciones y pruebas realizadas sobre los notebooks facilitados en la asignatura. Los modelos se entrenan desde cero en los notebooks; **no se utiliza un transformer preentrenado**. Los resultados mostrados corresponden a ejecuciones concretas y no constituyen una evaluación en un conjunto de prueba independiente.

## Qué se ha hecho

- Descarga y lectura del corpus 20 Newsgroups, con textos principalmente en inglés.
- Selección de **15 categorías** y lectura de **14.997 mensajes**.
- Exploración de una muestra de 15 archivos de `comp.graphics` mediante el tokenizador de inglés de spaCy.
- Eliminación de las diez primeras líneas de cada mensaje antes del entrenamiento.
- Mezcla y separación de los datos en conjuntos de entrenamiento y validación.
- Creación de un vocabulario con `TextVectorization`, limitado a **20.000 entradas**, y representación de cada texto mediante una secuencia de **200 posiciones**.
- Entrenamiento durante **20 épocas** de dos arquitecturas:
  - Una red clásica con `Embedding`, `Flatten` y capas densas.
  - Un transformer con embeddings de tokens y posiciones y atención multicabeza.
- Comparación adicional del transformer con dos proporciones de validación: **20 % y 30 %**.
- Pruebas cualitativas de clasificación y exploración de una frase en español.

### Notebooks

| Archivo | Contenido |
| --- | --- |
| [`red_clasica.ipynb`](red_clasica.ipynb) | Exploración de los datos, muestra con spaCy y entrenamiento de la red clásica con un 20 % de validación. |
| [`red_transformers.ipynb`](red_transformers.ipynb) | Entrenamiento y evaluación del transformer con un 20 % de validación. |
| [`red_transformers_validation_split.ipynb`](red_transformers_validation_split.ipynb) | Ejecución del transformer con un 30 % de validación y pruebas adicionales de textos y vocabulario. |

## Resultados principales

En la época 20, las ejecuciones guardadas muestran los siguientes resultados:

| Modelo | Validación | Textos de entrenamiento | Textos de validación | Precisión durante el entrenamiento | Precisión en validación |
| --- | ---: | ---: | ---: | ---: | ---: |
| Red clásica | 20 % | 11.998 | 2.999 | 95,87 % | 68,92 % |
| Transformer | 20 % | 11.998 | 2.999 | 96,07 % | 82,76 % |
| Transformer | 30 % | 10.498 | 4.499 | 96,74 % | 82,48 % |

La precisión de entrenamiento es la registrada **durante la última época**, no una evaluación posterior del modelo final. En estas ejecuciones, el transformer con un 20 % de validación obtuvo **13,84 puntos porcentuales** más de precisión de validación que la red clásica. La pérdida de validación aumentó en las últimas épocas de ambos modelos, lo que, junto con la diferencia respecto al entrenamiento, apunta a posible sobreajuste.

Los repartos de los dos notebooks con un 20 % de validación no se verificaron como idénticos, por lo que la comparación es orientativa. Tampoco puede atribuirse la diferencia entre las ejecuciones con 20 % y 30 % únicamente al cambio de proporción.

Como exploración adicional:

- En los **15 primeros archivos ordenados por nombre** de `comp.graphics`, spaCy contó una media de **297,20 tokens por archivo**. Se procesaron archivos completos, incluidas las cabeceras y los saltos de línea que spaCy reconoce como tokens; no se trató de una muestra aleatoria.
- En una prueba con el transformer y un 30 % de validación, la frase «Los astronautas están viajando por el espacio» se clasificó como `comp.sys.mac.hardware`; **5 de sus 7 tokens** fueron desconocidos para el vectorizador. Es un solo ejemplo y no permite evaluar de forma general el rendimiento en español.

## Cómo ejecutarlo

1. Abrir uno de los notebooks del repositorio en [Google Colab](https://colab.research.google.com/), o descargarlo y abrirlo en un entorno Jupyter compatible.
2. Ejecutar las celdas en orden. El notebook descarga y descomprime automáticamente el dataset desde la URL indicada en el código; se necesita conexión a internet.
3. Comprobar que la celda de rutas encuentra la carpeta `20_newsgroup` y muestra las 20 categorías disponibles.
4. Continuar con la preparación de las 15 categorías, la vectorización, el entrenamiento y las pruebas. El entrenamiento puede tardar varios minutos.

Los notebooks utilizan **NumPy, TensorFlow y Keras**; `red_clasica.ipynb` utiliza también **spaCy** para la exploración inicial. En un entorno local hay que instalar esas dependencias. Para la prueba con spaCy se usa `spacy.blank("en")`; no se descarga un modelo entrenado de spaCy.

Las salidas se conservan visibles en los notebooks. El dataset descargado y los modelos entrenados durante una sesión de Colab se almacenan en su entorno temporal; si la sesión se reinicia, habrá que volver a ejecutar las celdas necesarias. Las versiones de las bibliotecas, el hardware y el orden de lectura de los archivos pueden influir en la reproducción de los resultados.

## Limitaciones

- Se usan **15 de las 20 categorías** del corpus. La evaluación se realiza con datos de validación procedentes del mismo corpus, sin un conjunto de prueba independiente.
- Descartar siempre las diez primeras líneas puede conservar metadatos o eliminar parte del contenido, ya que las cabeceras no tienen todas la misma longitud.
- Los textos largos se recortan a 200 posiciones y los términos fuera del vocabulario se representan como `[UNK]`.
- Los datos son principalmente mensajes en inglés de grupos de noticias; no se ha evaluado el comportamiento general con otros idiomas, épocas o tipos de texto.
- Aunque se establece una semilla, la lectura mediante `os.listdir` no fija por sí sola el orden inicial de los archivos. No se ha comprobado que las ejecuciones compartan exactamente los mismos textos de entrenamiento y validación.
- La red clásica conserva una capa final de **20 salidas**, aunque se entrenó con 15 categorías. Una predicción con índice superior al último índice de `class_names` no tendría una categoría correspondiente en esa lista.
- En el transformer, la llamada al bloque se realiza con `training=False`; esto desactiva el *dropout* interno de ese bloque también durante el entrenamiento. Las capas `Dropout` externas son independientes de esa configuración.
- Las tres frases cualitativas y la prueba en español son ejemplos puntuales, no una evaluación representativa.

## Datos y documentación

- **Dataset:** 20 Newsgroups. Los notebooks descargan el archivo desde [la URL utilizada en el código](http://www.cs.cmu.edu/afs/cs.cmu.edu/project/theo-20/www/data/news20.tar.gz).
- **Material de partida:** notebooks de la actividad de Procesamiento del Lenguaje Natural. Su introducción indica que las cuestiones se basan en un notebook de François Chollet.
- [Documentación de `TextVectorization` de Keras](https://keras.io/api/layers/preprocessing_layers/text/text_vectorization/).
- [Documentación de spaCy](https://spacy.io/api/doc).
- [Documentación de TensorFlow](https://www.tensorflow.org/api_docs).

-------------

### Abrir en Google Colab

Las copias enlazadas desde la página de la actividad son:

- [Abrir en Colab · red clasica](https://colab.research.google.com/drive/1Sw075ZUAeh1xpvzqgk8INuztwFch9NvD?usp=sharing)
- [Abrir en Colab · transformer 20%](https://colab.research.google.com/drive/1Fwh1QSXYNsvlpkGVb2OeSCvdF-NW9Imr?usp=sharing)
- [Abrir en Colab · transformer 30%](https://colab.research.google.com/drive/1KGwUpO3_XbfvpG0hLpwBinrgslFxIBkC?usp=sharing)

