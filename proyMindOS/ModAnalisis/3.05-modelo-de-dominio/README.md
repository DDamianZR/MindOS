# Modelo de dominio

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Análisis |
| Responsable | Aldo |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** 3.5 Modelo de dominio  
> **Historial de revisiones**
>
> 🟦 **A4 · Aldo Zamora** (aportación 4 de 4): Dominio, diccionario de datos y especificación de casos de uso

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

## Contenido

Diagrama de clases UML conceptual: atributos principales y asociaciones con su multiplicidad, sin métodos ni detalles de la base.

![Modelo de dominio (versión 1)](diagramas/d-dominio.png)

Hay dos partes. Arriba está lo que se sabe: un `ObjetoCognitivo` se compone de una o más versiones, y cada versión puede venir de una `Fuente` y tener evidencias. La identidad está en el objeto y el contenido en la versión; así un cambio nunca pisa lo anterior (RN-01). Abajo está cómo se llegó a algo: un episodio del agente con sus pasos, y cada paso cita los objetos que usó. `Relacion` une dos objetos y tiene su propia vigencia, por eso es una clase y no solo una línea.

