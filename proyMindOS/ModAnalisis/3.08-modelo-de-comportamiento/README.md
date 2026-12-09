# Modelo de comportamiento

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Análisis |
| Responsable | Diego |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | [[PENDIENTE: autor]] | Primera versión a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué se revisó o cambió]] |

## Contenido

Para el comportamiento hicimos diagramas de actividades de los escenarios de los casos de uso y una máquina de estados del ciclo de vida de un objeto. Un objeto empieza vigente y puede pasar a reemplazado por una versión nueva o a archivado, pero ningún estado lo elimina.

Cómo se lee: el estado «Vigente» agrupa los estados de cada versión (activo, borrador, hipótesis, hecho…). Cuando llega una versión nueva la nota sigue vigente. «Archivado» la esconde de las búsquedas, pero se puede restaurar. No hay un estado de borrado.

![Máquina de estados del ciclo de vida de un objeto cognitivo. Captura de draw.io.](diagramas/d-estados.png)
