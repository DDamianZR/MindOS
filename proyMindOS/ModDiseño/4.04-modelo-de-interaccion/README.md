# Modelo de interacción y dinámico

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Diseño |
| Responsable | Israel |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** 4.4 Modelo de interacción  
> **Historial de revisiones**
>
> 🟩 **I3 · Israel Arguello** (aportación 3 de 4): Modelo de interacción, contenedores y componentes

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

## Contenido

Para la parte dinámica elegimos el diagrama de secuencia y el de comunicación (los dos salen del análisis de robustez de 4.3) y una máquina de estados de un objeto.

![Diagrama de secuencia de CU-01](diagramas/d-secuencia-capturar.png "max_h=17")

Los nombres de los mensajes son las rutas y métodos reales. El punto clave es el 4: Comms publica el evento y contesta 201 sin esperar a Memory. Si Redis no responde, Comms devuelve 503 en vez de fingir que guardó, porque en ese momento el evento es el único registro del mensaje. Del 8 en adelante todo es asíncrono. En el 13 se busca el vecino más cercano para detectar duplicados y en el 15 se reutiliza el mismo vector, para no calcularlo dos veces.

![Diagrama de comunicación de CU-01](diagramas/d-comunicacion-capturar.png "max_h=12")

Mostramos el mismo escenario con la misma numeración, pero ordenado por quién habla con quién. Así se ve que la consola nunca habla con PostgreSQL ni con Ollama.

![Diagrama de estados de una rutina](diagramas/d-estados-rutina.png)

La rutina empieza en un estado distinto según quién la crea (RN-09 y RN-10). Las dos autotransiciones no cambian el estado pero sí hacen algo: en Activa se ejecuta y se calcula la próxima hora; en Pausada solo se permite una ejecución manual. Archivada no tiene salidas.

