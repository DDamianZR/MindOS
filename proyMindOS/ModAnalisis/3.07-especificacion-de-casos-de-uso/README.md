# Especificación de requerimientos de los casos de uso

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Análisis |
| Responsable | Aldo (con Jennifer para la GUI) |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** 3.7 Especificación de requerimientos  
> **Historial de revisiones**
>
> 🟦 **A4 · Aldo Zamora** (aportación 4 de 4): Dominio, diccionario de datos y especificación de casos de uso  
> 🟪 **J2 · Jennifer Rueda** (aportación 2 de 4): Especificación de casos de uso (con Aldo)

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora y Jennifer Rueda (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora y Jennifer Rueda (con IA) |

## Contenido

Cada caso de uso va en formato casual (Jacobson y Cockburn): flujo básico y alternativas. Luego se corta en historias de usuario, cada historia se prueba con pruebas de aceptación (condición, pasos, resultado esperado, como en Letelier) y se cierra con su pantalla y sus datos. Al final van los no funcionales con su métrica.

<!-- word-table: caption=Casos de uso especificados; widths=1.5,4.4,5.6,4.9 -->
| CU | Nombre | Requerimientos | Historias |
|---|---|---|---|
| CU-01 | Capturar conocimiento | RF-04 a RF-06, RF-09, RF-24, RF-26, RF-30 | HU-03, 04, 07, 14, 18, 19, 21, 24, 25 |
| CU-02 | Buscar conocimiento | RF-10, RF-11 | HU-04, 09, 24 |
| CU-03 | Preguntar al asistente | RF-18 a RF-21, RF-25 | HU-20, 26, 27, 30 |
| CU-04 | Resolver una aprobación | RF-03, RF-16 | HU-17, 22 |
| CU-05 | Programar una rutina | RF-03, RF-22, RF-23 | HU-17, 28 |

### Especificación de los requerimientos no funcionales

Solo ponemos los que tocan a los casos de uso anteriores; la lista completa está en el SRS (2.4).

<!-- word-table: caption=Requerimientos no funcionales y su métrica; widths=1.6,5.6,6.6,2.6 -->
| ID | Requerimiento | Métrica y cómo se comprueba | Estado |
|---|---|---|---|
| RNF-01 | Máximo 120 peticiones por minuto por IP. | Desde la misma IP, la petición 121 en 60 s recibe 429. Prueba automática del Gateway. | Prueba automática (pasa) |
| RNF-02 | Ninguna petición espera más de 30 s a un servicio. | Con el servicio detenido, el error llega en ≤ 30 s (`curl -w %{time_total}`). | Por ejecutar |
| RNF-03 | La búsqueda responde en ≤ 2 s con los datos demo. | Diez búsquedas medidas con `curl -w %{time_total}`; ninguna pasa de 2 s. | Sin medir todavía |
| RNF-10 | Un token alterado no da acceso. | 100 % de peticiones con token alterado responden 401. Pruebas del Gateway. | Prueba automática (pasa) |
| RNF-13 | Citas de memoria entre «» y web con título y sitio. | En diez preguntas de prueba, 10 de 10 citas con el formato correcto. | Por ejecutar |
| RNF-14 | Toda vista a dos clics o menos. | Contar clics desde la barra hasta cada vista. Revisado en `dashboard/src/components/TopNav.tsx`: las 13 vistas están a un clic y Producción a dos (desde Diagramas). | Cumple (revisado en el código) |
| RNF-18 | La memoria completa no sale del equipo. | Revisar lo que manda un turno a Claude: solo el mensaje y los fragmentos citados. | Por ejecutar |

## Archivos

- [CU-01 Capturar conocimiento](cu-01-capturar.md)
- [CU-02 Buscar conocimiento](cu-02-buscar.md)
- [CU-03 Preguntar al asistente](cu-03-preguntar-asistente.md)
- [CU-04 Resolver una aprobación](cu-04-resolver-aprobacion.md)
- [CU-05 Programar una rutina](cu-05-programar-rutina.md)
