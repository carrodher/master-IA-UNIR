# Clasificación con SVM y árboles de decisión

Proyecto de clasificación desarrollado en Python y Google Colab como actividad de Técnicas de Aprendizaje Automático. El objetivo es analizar el dataset **Forest CoverType** y entrenar modelos para predecir el tipo de cubierta forestal a partir de variables cartográficas.

El repositorio contiene un notebook con el análisis exploratorio de los datos, su preparación, el entrenamiento de los modelos y la interpretación de los resultados. **Los árboles de decisión y las máquinas de vectores de soporte se han evaluado con conjuntos de test diferentes**, por lo que sus resultados no permiten establecer una comparación directa entre ambas técnicas.

## Qué se ha hecho

- Carga del dataset mediante `fetch_covtype` de scikit-learn.
- Análisis del número de instancias, las variables, la distribución de clases, los valores ausentes y las correlaciones.
- Identificación de posibles variables relacionadas con el tipo de cubierta forestal.
- Selección de `Cover_Type` como variable objetivo.
- Separación de los datos en **80 % para entrenamiento y 20 % para test**.
- Entrenamiento y evaluación de cinco árboles de decisión con profundidades máximas de 5, 10, 20, 50 y 100 niveles.
- Reducción del dataset a los primeros 10.000 registros para entrenar los modelos SVM y comprobación de la distribución de clases en ese subconjunto.
- Estandarización de los datos para SVM, ajustando el escalador únicamente con el conjunto de entrenamiento.
- Entrenamiento de cinco modelos SVM con kernel RBF y valores de `C` entre 0,1 y 1.000.
- Evaluación mediante matrices de confusión, exactitud, precisión, recall y F1 para cada clase.
- Revisión de un artículo científico que utiliza árboles de decisión para clasificar el desenlace de pacientes con COVID-19.

El dataset completo contiene **581.012 instancias** y siete clases de cubierta forestal. Su distribución está desbalanceada: algunas clases tienen muchos más ejemplos que otras.

## Resultados principales

En la ejecución incluida en el notebook, los modelos seleccionados obtuvieron los siguientes resultados:

| Modelo | Exactitud en test | Datos utilizados |
| --- | ---: | --- |
| Árbol de decisión, profundidad máxima 50 | 93,32 % | Dataset completo |
| SVM con kernel RBF y C = 1.000 | 82,15 % | Primeros 10.000 registros |

El árbol de profundidad 50 obtuvo la mayor exactitud entre los árboles evaluados. No obstante, su rendimiento no fue igual para todas las clases: las clases 4 y 5 obtuvieron un F1 de 0,83, frente a 0,94 para las clases 2 y 7.

Entre los modelos SVM, el de C = 1.000 obtuvo la mayor exactitud. Sus mejores resultados fueron para las clases 4 y 7, con un F1 de 0,95 y 0,94, respectivamente. Las clases 1 y 2 fueron las más difíciles de distinguir.

Aunque el árbol obtuvo una exactitud global mayor, **no puede afirmarse que sea mejor que el SVM a partir de estos resultados**, ya que se entrenaron y evaluaron con datos diferentes.

## Cómo ejecutarlo

1. Abrir [`arboles-decision-svm.ipynb`](arboles-decision-svm.ipynb) en [Google Colab](https://colab.research.google.com/github/carrodher/master-IA-UNIR/blob/main/tecnicas-de-aprendizaje-automatico/actividad-02/arboles-decision-svm.ipynb).
2. Ejecutar todas las celdas en orden. El dataset se descarga automáticamente mediante `fetch_covtype` si no está disponible en la caché del entorno.
3. Esperar a que se complete el entrenamiento de los árboles y los modelos SVM, y revisar las matrices y métricas generadas.

El notebook utiliza **pandas, Matplotlib y scikit-learn**. La descarga inicial del dataset y el entrenamiento pueden tardar varios minutos, según la conexión y las características del equipo.

## Limitaciones

- Los árboles se entrenan con el dataset completo, mientras que los SVM utilizan los primeros 10.000 registros. Para compararlos de forma justa habría que evaluarlos sobre un mismo conjunto de test.
- Los primeros 10.000 registros presentan una distribución de clases más equilibrada, pero no constituyen una muestra aleatoria y podrían no ser representativos del dataset completo.
- La exactitud global puede ocultar diferencias entre clases, especialmente en el dataset completo, que está desbalanceado. Por eso también se analizan precisión, recall y F1 por clase.
- La correlación de Pearson con `Cover_Type` debe interpretarse con cautela, ya que los números de la variable objetivo son etiquetas de categorías.
- Los modelos ganadores se seleccionan usando el conjunto de test. Para una evaluación más rigurosa, convendría seleccionar los hiperparámetros con validación y reservar un test independiente para la evaluación final.
- Los árboles no tienen fijado `random_state`, por lo que sus resultados pueden variar ligeramente entre ejecuciones.

## Datos y documentación

- **Dataset:** [Forest CoverType — UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/31/covertype).
- [Carga de Forest CoverType en scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_covtype.html).
- [Documentación de pandas](https://pandas.pydata.org/docs/).
- [Documentación de Matplotlib](https://matplotlib.org/stable/).
- [Árboles de decisión para clasificación en scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeClassifier.html).
- [Support Vector Classifier en scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.svm.SVC.html).
- **Artículo:** [Moslehi et al. (2022) — Application of machine learning models based on decision trees](https://doi.org/10.1186/s12911-022-01939-x).

---

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/carrodher/master-IA-UNIR/blob/main/tecnicas-de-aprendizaje-automatico/actividad-02/arboles-decision-svm.ipynb)
