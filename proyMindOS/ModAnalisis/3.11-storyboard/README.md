# 3.11 Storyboard (User Interface Flow)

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

Tal como se documenta en [3.10 Flujo de navegación](../3.10-flujo-de-navegacion/README.md), para el storyboard no se dibujó una figura separada: las transiciones entre vistas están modeladas en la máquina de estados ([Fig. 14](../3.10-flujo-de-navegacion/diagramas/Fig.%2014%20-%20Flujo%20de%20navegaci%C3%B3n%20de%20la%20consola.png)), las pantallas reales de los casos de uso se muestran en la especificación de [3.7 Casos de uso](../3.07-especificacion-de-casos-de-uso/README.md) (Fig. 5 a Fig. 9) y la secuencia completa de diez pantallas de la demostración está organizada en [7.1 Capturas y diapositivas](../../VideoEntrega/7.01-capturas-y-diapositivas/README.md) y en [Capturas IU_MindOS_ZeroTokens_4BV1.pptx](../../VideoEntrega/Capturas%20IU_MindOS_ZeroTokens_4BV1.pptx).

### Recorrido visual de las pantallas principales

1. [Entrar (`/login`)](../../Implementaci%C3%B3n/manual-de-usuario/capturas/01-login.png)
2. [Inicio (`/inicio`)](../../Implementaci%C3%B3n/manual-de-usuario/capturas/02-inicio.png)
3. [Buscar (`/search`)](../../Implementaci%C3%B3n/manual-de-usuario/capturas/04-buscar.png)
4. [Grafo (`/graph`)](../../Implementaci%C3%B3n/manual-de-usuario/capturas/06-grafo.png)
5. [Línea de tiempo (`/timeline`)](../../Implementaci%C3%B3n/manual-de-usuario/capturas/07-timeline.png)
6. [Contradicciones (`/contradictions`)](../../Implementaci%C3%B3n/manual-de-usuario/capturas/08-contradicciones.png)
7. [Razonamiento (`/explain`)](../../Implementaci%C3%B3n/manual-de-usuario/capturas/09-razonamiento.png)
8. [Asistente (`/assistant`)](../../Implementaci%C3%B3n/manual-de-usuario/capturas/10-asistente.png)
9. [Capturar (`/capture`)](../../Implementaci%C3%B3n/manual-de-usuario/capturas/11-capturar.png)
10. [Rutinas (`/routines`)](../../Implementaci%C3%B3n/manual-de-usuario/capturas/12-rutinas.png)

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
