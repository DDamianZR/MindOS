# Modelo de comportamiento

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Análisis |
| Responsable | Diego |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** 3.8 Modelo de comportamiento  
> **Historial de revisiones**
>
> 🟧 **D2 · Diego Canales** (aportación 2 de 4): Modelo de comportamiento

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Diego Canales (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Diego Canales (con IA) |

## Contenido

Hicimos diagramas de actividades para los dos escenarios con más caminos, CU-01 y CU-03, y una máquina de estados para el objeto cognitivo. La rutina también tiene máquina de estados, pero la pusimos en el modelo de interacción (4.4) porque ahí explica cómo reacciona el objeto a los eventos del planificador.

![Diagrama de actividades de CU-01 Capturar conocimiento](diagramas/d-actividades-capturar.png "max_h=19")

La barra de bifurcación después de «Recibir la captura» refleja lo que pasa en el código: Comms contesta al instante y el procesamiento sigue en otro servicio. Por eso el dueño ve «Capturado» aunque todavía no se calcule el embedding, y si después resulta que el archivo no tenía texto, la captura se descarta sin avisarle.

![Diagrama de actividades de CU-03 Preguntar al asistente](diagramas/d-actividades-preguntar.png "max_h=17")

El ciclo de herramientas es el centro del asistente: el modelo puede pedir buscar en la memoria, después guardar, después volver a buscar, y cada vez se le regresa el resultado. El detalle de cuándo se corta ese ciclo está en el algoritmo (3.9).

![Diagrama de estados del objeto cognitivo](diagramas/d-estados-objeto.png)

El estado es de la última versión. Una versión nueva no cambia de estado al objeto, solo le suma uno al número. En el catálogo existe también «reemplazado», pero ninguna parte del código lo asigna todavía, así que no lo dibujamos.

