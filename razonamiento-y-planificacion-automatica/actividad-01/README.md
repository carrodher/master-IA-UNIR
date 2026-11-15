# Resolución de problemas mediante búsqueda heurística

Proyecto de búsqueda de rutas en un mapa con obstáculos, desarrollado en Python y Google Colab. El objetivo es comparar algoritmos de búsqueda y estudiar cómo influyen los costes de movimiento y las funciones heurísticas en la solución y en el esfuerzo de búsqueda.

El cuaderno parte del código proporcionado para la actividad y lo adapta para ejecutar los experimentos y mostrar las rutas. **No genera automáticamente la memoria ni sustituye el análisis de los resultados**.

## Qué se ha hecho

- Representación del problema mediante un mapa de texto: `T` identifica el origen, `P` el destino y `#` los obstáculos.
- Comparación de búsqueda en amplitud y en profundidad con costes unitarios.
- Comparación de amplitud, coste uniforme y A* cuando desplazarse a la izquierda tiene un coste mayor.
- Prueba adicional con costes inferiores a 1 para mostrar que A* puede devolver una ruta no óptima si la heurística sobreestima el coste.
- Comparación de A* con tres heurísticas:
  1. Distancia Manhattan.
  2. Distancia Chebyshev.
  3. El doble de la distancia Manhattan.
- Prueba de las tres heurísticas en un mapa alternativo con un único camino.
- Visualización de la ruta, su coste y las estadísticas recogidas por el visor de `simpleai`.

## Resultados principales

En el mapa original, los resultados guardados en el cuaderno son:

| Experimento | Algoritmo | Movimientos | Coste | Nodos expandidos |
| --- | --- | ---: | ---: | ---: |
| Costes unitarios | Amplitud | 9 | 9 | 26 |
| Costes unitarios | Profundidad | 15 | 15 | 19 |
| Izquierda con coste 4 | Amplitud | 9 | 15 | 26 |
| Izquierda con coste 4 | Coste uniforme | 11 | 14 | 33 |
| Izquierda con coste 4 | A* con Manhattan | 11 | 14 | 26 |
| Izquierda con coste 4 | A* con Chebyshev | 11 | 14 | 30 |
| Izquierda con coste 4 | A* con doble Manhattan | 9 | 15 | 13 |

Con costes unitarios, amplitud encuentra una ruta más corta que profundidad. Al aumentar el coste de desplazamiento a la izquierda, la ruta con menos movimientos deja de ser la de menor coste: coste uniforme y A* con Manhattan encuentran una ruta de coste **14**, frente al coste **15** de amplitud.

En el experimento con costes inferiores a 1, coste uniforme obtiene un coste de **2**, mientras que A* con la heurística Manhattan sin escalar devuelve **2,375**. En esa configuración, la heurística puede sobreestimar el coste restante, por lo que A* pierde la garantía de optimalidad.

La heurística doble Manhattan también devuelve una ruta no óptima en el mapa original con coste 4 hacia la izquierda. En cambio, en el mapa alternativo de un único camino, las tres heurísticas y coste uniforme encuentran la misma solución de coste **6**. Esto no demuestra que doble Manhattan sea admisible en general: muestra que una heurística que puede sobreestimar no necesariamente produce una solución no óptima en todos los casos.

La salida `Total length of solution` cuenta los **estados de la ruta**, incluido el inicial. Por tanto, el número de movimientos es esa longitud menos uno. La tabla utiliza movimientos para facilitar la comparación.

## Cómo ejecutarlo

1. Abrir [`Actividad_1_Carlos_Rodriguez_Hernandez.ipynb`](<Actividad_1_Carlos_Rodriguez_Hernandez.ipynb>) en Jupyter o subirlo a [Google Colab](<https://colab.research.google.com/>).
2. Ejecutar la primera celda para instalar `simpleai`, `flask`, `pydot` y `graphviz`.
3. Ejecutar las demás celdas en orden. El mapa, los costes y las configuraciones de los experimentos están definidos en el propio cuaderno; no se necesitan archivos de datos externos.
4. Revisar las rutas y estadísticas impresas para cada caso. Las celdas finales incluyen la prueba con costes inferiores a 1 y el mapa alternativo.

Para ejecutarlo en local también se necesita Jupyter. Por ejemplo:

```bash
python -m pip install jupyter
jupyter notebook
```

El cuaderno utiliza `BaseViewer` para recoger estadísticas. `WebViewer` está pensado para ejecución local y no se abre directamente en Colab con la configuración incluida.

## Limitaciones

- Los resultados corresponden a los mapas, costes, orden de acciones y configuraciones del cuaderno. No deben generalizarse a todos los problemas de búsqueda.
- Los nodos expandidos se calculan en el cuaderno como `visited nodes − 1`; esta convención debe tenerse en cuenta al comparar con otras implementaciones.
- Los recuentos y las rutas elegidas ante empates pueden depender de la implementación y de la versión de las bibliotecas.
- El mapa alternativo tiene un único camino: sirve para ilustrar un caso en el que A* con doble Manhattan obtiene la solución óptima, pero no permite concluir que esa heurística garantice la optimalidad.
- El código asume un mapa rodeado de obstáculos; modificar su estructura puede requerir comprobar los límites antes de acceder a las casillas.
- El análisis e interpretación de los resultados se desarrollan por separado en la memoria de la actividad.

## Código y documentación

- **Código de partida:** cuaderno proporcionado para la actividad, que incluye la indicación «Modified by: Alejandro Cervantes» en 2024.
- [Documentación de simpleai](<https://simpleai.readthedocs.io/>).
- [Documentación de Jupyter](<https://docs.jupyter.org/>).
- [Google Colab](<https://colab.research.google.com/>).

---

<!-- colab-notebooks:start -->
[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/carrodher/master-IA-UNIR/blob/main/razonamiento-y-planificacion-automatica/actividad-01/busqueda_rutas.ipynb)

El dataset debe descargarse y cargarse en la sesión siguiendo las instrucciones anteriores.
<!-- colab-notebooks:end -->
