# 3.10 Flujo de navegación

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Modelo de análisis |
| Responsable | Jennifer Rueda Manzano |
| Revisó | Diego Damian Canales Zendreros |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Jennifer Rueda |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Jennifer Rueda |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Modelamos la navegación como máquina de estados: cada pantalla es un estado y las flechas son lo que hace cambiar de pantalla.

![Figura 14. Flujo de navegación de la consola.](diagramas/Fig.%2014%20-%20Flujo%20de%20navegaci%C3%B3n%20de%20la%20consola.png)

*Figura 14. Flujo de navegación de la consola.*

Como hay un menú lateral, desde cualquier pantalla se llega a cualquier otra; dibujar todas esas flechas daba más de cien líneas, así que las metimos en el estado compuesto «Con sesión». Lo que sí dibujamos son los saltos que no vienen del menú: la ficha o cita que abre Explicar, y el regreso a Login cuando la sesión vence.

Para el storyboard (User Interface Flow Diagram) no hicimos otra figura: las pantallas reales están en la especificación de cada caso de uso (3.7) y las diez capturas del video están en 5.3, en el mismo orden en que se recorre la consola.

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
