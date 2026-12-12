# Modelo de objetos

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Diseño |
| Responsable | Diego |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** 4.2 Modelo de objetos  
> **Historial de revisiones**
>
> 🟧 **D3 · Diego Canales** (aportación 3 de 4): Modelo de objetos y modelo de robustez

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Diego Canales (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Diego Canales (con IA) |

## Contenido

Un diagrama de objetos (Weitzenfeld, cap. 4) con un caso real de los datos de demostración: una decisión que se corrigió una vez y tiene una evidencia.

![Diagrama de objetos](diagramas/d-objetos.png)

Aquí se ve por qué separamos objeto y versión: `nodo` es siempre el mismo (id 00a1) y lo que cambió fue la confianza, de 0.7 a 0.9, en una versión nueva que apunta a la anterior. La evidencia no es un campo de la decisión sino otro objeto, unido por una relación `EVIDENCES` con su fecha de inicio; si mañana deja de valer se le pone `valid_to` y no se borra.

