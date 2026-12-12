# 3.7 Especificación de requerimientos

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Modelo de análisis |
| Responsable | Aldo Hermilo Zamora Gonzalez (con Jennifer Rueda Manzano en GUI y Diego Damian Canales Zendreros en pruebas) |
| Revisó | Diego Damian Canales Zendreros |

## Carátula de versiones

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador asistido con IA a partir del código y del plan. | Aldo Zamora y Jennifer Rueda |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora y Jennifer Rueda |
| 10/12/2026 | 1.1 | Versión resumida y diagramas con una plantilla común; redacción asistida con IA. | Diego Canales |

## Contenido

Cada caso de uso va en formato casual (Jacobson y Cockburn): flujo básico y alternativas. Luego se corta en historias de usuario, cada historia se prueba con pruebas de aceptación (condición, pasos, resultado esperado, como en Letelier) y se cierra con su pantalla y sus datos. Al final van los no funcionales con su métrica.

**Tabla 15. Casos de uso especificados**

| CU | Nombre | Requerimientos | Historias |
|---|---|---|---|
| CU-01 | Capturar conocimiento | RF-04 a RF-06, RF-09, RF-24, RF-26, RF-30 | HU-03, 04, 07, 14, 18, 19, 21, 24, 25 |
| CU-02 | Buscar conocimiento | RF-10, RF-11 | HU-04, 09, 24 |
| CU-03 | Preguntar al asistente | RF-18 a RF-21, RF-25 | HU-20, 26, 27, 30 |
| CU-04 | Resolver una aprobación | RF-03, RF-16 | HU-17, 22 |
| CU-05 | Programar una rutina | RF-03, RF-22, RF-23 | HU-17, 28 |

### Casos de uso detallados

- [3.7.1 CU-01 Capturar conocimiento](cu-01-capturar.md)
- [3.7.2 CU-02 Buscar conocimiento](cu-02-buscar.md)
- [3.7.3 CU-03 Preguntar al asistente](cu-03-preguntar-asistente.md)
- [3.7.4 CU-04 Resolver una aprobación](cu-04-resolver-aprobacion.md)
- [3.7.5 CU-05 Programar una rutina](cu-05-programar-rutina.md)

### 3.7.6 Requerimientos no funcionales

Solo ponemos los que tocan a los casos de uso anteriores; la lista completa está en el SRS (2.4).

**Tabla 31. Requerimientos no funcionales y su métrica**

| ID | Requerimiento | Métrica y cómo se comprueba | Estado |
|---|---|---|---|
| RNF-01 | Máximo 120 peticiones por minuto por IP. | Desde la misma IP, la petición 121 en 60 s recibe 429. Prueba automática del Gateway. | Prueba automática (pasa) |
| RNF-02 | Ninguna petición espera más de 30 s a un servicio. | Timeouts verificados en gateway/src/main.py: timeout=30.0 s para clientes HTTP a servicios y 3.0 s para /health (streaming SSE con connect=10.0 s, read=None). | Cumple (verificado en código) |
| RNF-03 | La búsqueda responde en ≤ 2 s con los datos demo. | Diez búsquedas medidas contra el stack local con datos demo; todas ≤ 2 s. | Pendiente de medición en local (demo_escom.py excedió timeout de ingesta en este entorno) |
| RNF-10 | Un token alterado no da acceso. | 100 % de peticiones con token alterado responden 401. Pruebas del Gateway. | Prueba automática (pasa) |
| RNF-13 | Citas de memoria entre «» y web con título y sitio. | Reglas explícitas en agents/src/application/assistant/system_prompt.py («» para memoria; título y dominio entre paréntesis para web), verificadas en test_claude_personal_agent.py y capturas (10-asistente.png, v-asistente-web.png). | Pasa (pruebas y capturas) |
| RNF-14 | Toda vista a dos clics o menos. | Contar clics desde la barra hasta cada vista. Revisado en dashboard/src/components/TopNav.tsx: las 13 vistas están a un clic y Producción a dos (desde Diagramas). | Cumple (revisado en el código) |
| RNF-18 | La memoria completa no sale del equipo. | agents/src/infrastructure/adapters/claude_personal_agent.py solo envía system, tools, historial y los fragmentos recuperados por search_memory; nunca la memoria completa (verificado en test_claude_personal_agent.py). | Pasa (verificado en código y pruebas) |

## Declaración de uso de IA

Usamos Claude (Anthropic) en Claude Code como apoyo para redactar los borradores iniciales a partir del código y del plan del proyecto y para sintetizar esta entrega; los diagramas finales de arquitectura, análisis y diseño se modelaron manualmente en StarUML. Los datos (requerimientos, reglas, pruebas y cifras) provienen del código y del repositorio, y el equipo revisó y validó cada artefacto antes de la entrega. Debido a que los cuatro integrantes trabajaron desde la cuenta de Diego en GitHub y Claude Code, la autoría individual de cada artefacto se registra en su carátula de versiones.
