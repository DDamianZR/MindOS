# 4.4 Modelo de interacción

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Modelo de diseño |
| Responsable | Israel Arguello Ruelas |
| Revisó | Diego Damian Canales Zendreros |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Israel Arguello |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Para la parte dinámica elegimos el diagrama de secuencia y el de comunicación (los dos salen del análisis de robustez de 4.3) y una máquina de estados de un objeto.

![Figura 18. Diagrama de secuencia de CU-01.](diagramas/Fig.%2018%20-%20Secuencia%20CU-01%20Capturar%20conocimiento.png)

*Figura 18. Diagrama de secuencia de CU-01.*

Los nombres de los mensajes son las rutas y métodos reales. El punto clave es el 4: Comms publica el evento y contesta 201 sin esperar a Memory. Si Redis no responde, Comms devuelve 503 en vez de fingir que guardó, porque en ese momento el evento es el único registro del mensaje. Del 11 en adelante todo es asíncrono. En el 16 se busca el vecino más cercano para detectar duplicados y en el 18 se reutiliza el mismo vector, para no calcularlo dos veces.

![Figura 19. Diagrama de comunicación de CU-01.](diagramas/Fig.%2019%20-%20Comunicaci%C3%B3n%20CU-01%20Capturar%20conocimiento.png)

*Figura 19. Diagrama de comunicación de CU-01.*

Mostramos el flujo principal del mismo escenario, pero ordenado por quién habla con quién.

![Figura 20. Diagrama de estados de una rutina.](diagramas/Fig.%2020%20-%20Estados%20de%20una%20rutina.png)

*Figura 20. Diagrama de estados de una rutina.*

La rutina empieza en un estado distinto según quién la crea (RN-09 y RN-10). Las dos autotransiciones no cambian el estado pero sí hacen algo: en Activa se ejecuta y se calcula la próxima hora; en Pausada solo se permite una ejecución manual. Archivada no tiene salidas.

- Archivo editable StarUML: [MindOs.mdj](../diagramas-staruml/MindOs.mdj)

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
