# Modelo de dominio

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

El modelo de dominio tiene dos partes. El Knowledge Graph guarda lo que se sabe: objetos, versiones, relaciones y fuentes. El Thinking Graph guarda cómo se llegó a algo: episodios de razonamiento y sus pasos. La clase que más nos costó definir fue VersionDelObjeto, porque de ella depende que nada se borre.

Cómo se lee: ObjetoCognitivo es la nota que no cambia de identidad; cada cambio crea una VersionDelObjeto. Fuente guarda de dónde vino cada versión y Relacion une dos objetos con un tipo (apoya, contradice…). A la derecha, EpisodioDeRazonamiento y sus pasos guardan cómo pensó el agente.

![Diagrama de clases del modelo de dominio. Captura de draw.io.](diagramas/d-clases.png)
