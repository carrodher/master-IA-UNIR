# Planificación para un rover marciano

Proyecto de planificación automática desarrollado en PDDL 1.2. El objetivo es generar planes para que uno o más rovers se desplacen, recojan muestras, tomen imágenes y transmitan los datos a través de un módulo de descenso (*lander*). La actividad compara cómo cambian los planes al modificar el escenario y al ampliar las acciones del dominio.

El proyecto parte del dominio y del problema proporcionados para la actividad. Los archivos PDDL definen los escenarios y las acciones; **no generan la memoria ni sustituyen el análisis de los resultados**.

## Qué se ha hecho

- Análisis del caso base mediante encadenamiento hacia delante y hacia atrás, y ejecución con BFWS.
- Incorporación de un nuevo punto de paso con muestras de suelo y roca. El rover debe comunicar ambas muestras y terminar en `waypoint1`.
- Incorporación de un segundo rover con cámara y batería propias, sin modificar `rover0`. El problema pide comunicar todas las muestras y las imágenes de ambos objetivos en los tres modos disponibles.
- Comparación de los planes de ambos problemas con el caso base, teniendo en cuenta el coste y los nodos generados y expandidos.
- Ampliación del dominio para que el *lander* solo se pueda usar en puntos aptos y dos rovers puedan remolcarlo conjuntamente. Cada tramo de remolque consume un nivel de batería en cada rover.

## Resultados principales

Los resultados registrados en las ejecuciones son:

| Caso | Planificador | Coste del plan | Nodos generados | Nodos expandidos |
| --- | --- | ---: | ---: | ---: |
| Original | BFWS-FF | 12 | 166 | 113 |
| 2.1: nuevo punto de paso | BFWS-FF | 22 | 398 | 227 |
| 2.2: segundo rover | BFWS-FF | 45 | 772 | 393 |
| 2.2: segundo rover | LAMA-first | 40 | 178 632 | 11 572 |
| Parte 4: remolque del *lander* | BFWS-FF | 17 | 387 | 305 |
| Parte 4: remolque del *lander* | LAMA-first | 19 | 207 | 35 |

En el **caso 2.1**, el plan encontrado por BFWS vuelve a `waypoint1` después de recargar en `waypoint2` antes de ir al punto nuevo. Ese recorrido hace seis desplazamientos y dos recargas.

En el **caso 2.2**, ambos planificadores usan `rover1` para tomar imágenes sin moverlo de su posición inicial. BFWS le asigna las dos imágenes `low_res`, que su cámara es la única que admite. LAMA-first le asigna también dos imágenes que podría tomar `rover0`. LAMA-first devuelve el plan de menor coste observado (**40** frente a **45**), aunque en esas ejecuciones genera y expande más nodos.

En la **parte 4**, el plan de BFWS remolca el *lander* de `waypoint2` a `waypoint3` pasando por `waypoint1`. Los dos rovers llegan al primer remolque con carga `b2` y terminan el segundo con `b0`. Una vez que el *lander* está en `waypoint3`, `rover0` puede recargar y usarlo para transmitir los datos de la misión.

## Cómo ejecutarlo

1. Descomprimir el ZIP de la actividad, si los archivos todavía están empaquetados, y abrir la carpeta en Visual Studio Code.
2. Instalar la [extensión PDDL de Jan Dolejsi](https://marketplace.visualstudio.com/items?itemName=jan-dolejsi.pddl) y configurar el servicio remoto `https://solver.planning.domains:5001/package`.
3. Abrir el par dominio–problema correspondiente:

   | Caso | Dominio | Problema |
   | --- | --- | --- |
   | Original | `rovers_dominio.pddl` | `rovers_problema.pddl` |
   | 2.1 | `rovers_dominio.pddl` | `rovers_parte2.1_problema.pddl` |
   | 2.2 | `rovers_dominio.pddl` | `rovers_parte2.2_problema.pddl` |
   | Parte 4 | `rovers_parte4_dominio.pddl` | `rovers_parte4_problema.pddl` |

4. Con el archivo del problema activo, pulsar `Alt+P` y seleccionar `dual-bfws-ffparser` o `lama-first`. Las ejecuciones de referencia no añaden opciones al planificador.
5. Revisar la secuencia de acciones en **Planner output** y el coste y las estadísticas de búsqueda en la salida de texto.

El ZIP de entrega contiene los cuatro PDDL modificados. Los archivos `rovers_dominio.pddl` y `rovers_problema.pddl` son los originales del aula y **no van en el ZIP**. Si no están en el repositorio, hay que obtenerlos del material de la asignatura para ejecutar el caso original y las variantes 2.1 y 2.2. La parte 4 se puede ejecutar con su propio par de archivos.

## Limitaciones

- BFWS-FF y LAMA-first buscan planes que satisfagan las metas; los costes observados **no demuestran optimalidad**.
- Los nodos generados y expandidos corresponden a cada planificador y configuración. No son una medida directa del coste ni de la duración del plan.
- La batería se representa mediante niveles discretos (`b0` a `b5`), no con fluentes numéricos. El modelo tampoco representa la ejecución simultánea de acciones independientes.
- Las marcas de tiempo de la salida no representan la duración física de la misión. Para comparar estas ejecuciones, se usa el coste del plan y las estadísticas de búsqueda.
- El análisis detallado y las capturas de las ejecuciones se recogen por separado en la memoria de la actividad.

## Código y documentación

- **Código de partida:** dominio y problema proporcionados para la Actividad 2 de Razonamiento y Planificación Automática, basados en el dominio Rovers de la [International Planning Competition 2006](https://ipc06.icaps-conference.org/deterministic/).
- [PDDL 1.2 — Planning Wiki](https://planning.wiki/ref/pddl).
- [Planning Domains](https://planning.domains/) y [extensión PDDL para Visual Studio Code](https://marketplace.visualstudio.com/items?itemName=jan-dolejsi.pddl).
- [Lipovetzky y Geffner (2017) — Best-First Width Search](https://doi.org/10.1609/aaai.v31i1.11027).
- [Richter y Westphal (2010) — The LAMA Planner](https://doi.org/10.1613/jair.2972).
