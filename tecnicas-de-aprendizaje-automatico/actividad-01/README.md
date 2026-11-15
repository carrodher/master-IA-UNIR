# Regresión lineal y árboles de decisión

Proyecto de regresión desarrollado en Python y Google Colab como actividad de Técnicas de Aprendizaje Automático. El objetivo es analizar el dataset **Air Quality** y comparar distintos modelos para predecir la concentración de benceno.

El repositorio contiene un notebook con el análisis exploratorio de los datos, su preparación, el entrenamiento de los modelos y la interpretación de los resultados. **La comparación se refiere al conjunto de test utilizado en la actividad** y no demuestra por sí sola el rendimiento de los modelos en otras condiciones.

## Qué se ha hecho

- Carga y exploración del dataset con pandas.
- Identificación de valores ausentes, distribuciones, posibles valores atípicos y correlaciones.
- Selección de `C6H6(GT)` como variable objetivo.
- Separación temporal de los datos: **80 % para entrenamiento y 20 % para test**.
- Entrenamiento y comparación de tres modelos:
  - Regresión lineal simple con `PT08.S2(NMHC)` como predictora.
  - Regresión lineal múltiple con todas las variables predictoras disponibles.
  - Árbol de decisión para regresión con criterio `poisson`.
- Evaluación mediante el error absoluto medio (MAE). Para el árbol también se calculan R² y RMSLE y se comparan las métricas de entrenamiento y test.
- Comparación de los tiempos de entrenamiento, predicción y CPU de los tres modelos.

Los valores ausentes codificados como `-200` se reemplazan por `NaN`. En los modelos que utilizan varias predictoras, los valores ausentes se rellenan con las medianas calculadas sobre entrenamiento. Las variables se escalan utilizando también únicamente información de entrenamiento.

## Resultados principales

En la ejecución incluida en el notebook, los modelos obtuvieron los siguientes resultados sobre el conjunto de test:

| Modelo | MAE (µg/m³) |
| --- | ---: |
| Regresión lineal simple | 1,12 |
| Regresión lineal múltiple | 0,72 |
| Árbol de decisión | 0,0122 |

El árbol obtuvo el menor MAE en esta comparación. Sus errores de entrenamiento y test fueron similares, aunque esto no garantiza que mantenga el mismo rendimiento con datos de otras condiciones.

El R² del árbol se muestra como **1,0000** al redondear a cuatro decimales; esto no implica necesariamente que todas sus predicciones sean perfectas.

## Cómo ejecutarlo

1. Abrir [`regresion-lineal-arboles-decision.ipynb`](regresion-lineal-arboles-decision.ipynb) en [Google Colab](https://colab.research.google.com/github/carrodher/master-IA-UNIR/blob/main/tecnicas-de-aprendizaje-automatico/actividad-01/regresion-lineal-arboles-decision.ipynb).
2. Descargar el dataset [Air Quality](https://archive.ics.uci.edu/dataset/360/air+quality) y extraer `AirQualityUCI.csv`.
3. Subir el CSV al almacenamiento de la sesión de Colab y comprobar que se encuentra en `/content/AirQualityUCI.csv`.
4. Ejecutar todas las celdas en orden para cargar los datos, entrenar los modelos y generar las gráficas y métricas.

El notebook utiliza **pandas, NumPy, Matplotlib y scikit-learn**. Los archivos subidos a Colab son temporales y deben volver a cargarse en una nueva sesión. Si se ejecuta en otro entorno, hay que adaptar la ruta del CSV en la primera celda.

Los tiempos de ejecución pueden variar según el equipo y las condiciones del entorno.

## Limitaciones

- La predictora de la regresión simple se seleccionó a partir del EDA sobre el conjunto completo. Para una evaluación más rigurosa, la selección debería basarse únicamente en entrenamiento.
- El árbol obtiene un error especialmente bajo y existe una relación muy estrecha entre `PT08.S2(NMHC)` y la variable objetivo. Conviene investigar el origen de esa relación y comprobar que las mediciones utilizadas estarían disponibles en el momento de hacer una predicción real.
- Los modelos múltiple y de árbol utilizan otras mediciones de concentración, que podrían no estar disponibles en una aplicación práctica.
- Las gráficas de regresión múltiple y del árbol muestran la predicción al variar el sensor y mantener las demás variables en su media; no representan todas las combinaciones posibles de las predictoras.
- La comparación entre entrenamiento y test no descarta por completo el sobreajuste ni sustituye una evaluación en otros periodos o datasets.

## Datos y documentación

- **Dataset:** [Air Quality — UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/360/air+quality).
- [Documentación de pandas](https://pandas.pydata.org/docs/).
- [Documentación de NumPy](https://numpy.org/doc/).
- [Documentación de Matplotlib](https://matplotlib.org/stable/).
- [Regresión lineal en scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html).
- [Árboles de decisión para regresión en scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeRegressor.html).

---

<!-- colab-notebooks:start -->
[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/carrodher/master-IA-UNIR/blob/main/tecnicas-de-aprendizaje-automatico/actividad-01/regresion-lineal-arboles-decision.ipynb)

El dataset debe descargarse y cargarse en la sesión siguiendo las instrucciones anteriores.
<!-- colab-notebooks:end -->
