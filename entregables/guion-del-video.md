# Guion del video ejecutivo

Requisitos del curso: **5 ± 2 minutos** (entre 3 y 7), **cámara abierta** de quienes presentan y
**no más de 10 capturas** de la interfaz organizadas en diapositivas. El video sirve para validar
que el software funciona, así que lo central es la demostración en vivo, no las diapositivas.

> Esta es una plantilla. Cada quien escribe su parte con sus palabras en los `[[PENDIENTE]]`; no se
> lee un texto generado. Ensayen con cronómetro.

## Preparación (una hora antes)

- [ ] Israel levanta el sistema siguiendo el modelo de despliegue (`dev_stack.py`, la consola y la memoria de demostración).
- [ ] Probar el bot de Telegram desde el celular de quien hará esa parte.
- [ ] Las 10 capturas en diapositivas (Jenifer) por si algo falla en vivo.
- [ ] Cámaras, micrófonos y quién comparte pantalla en cada parte.
- [ ] Un ensayo completo con cronómetro.

## Estructura (≈ 6 min)

| Tiempo | Quién | Qué se ve | Qué cuenta |
|---|---|---|---|
| 0:00–0:40 | Aldo | Cámara + diapositiva de visión | El problema, para quién es MindOS y la visión en una frase. |
| 0:40–1:30 | Aldo | Requerimientos y un caso de uso | Cómo pasaron de la visión a requerimientos; un CU con su HU y su prueba de aceptación. |
| 1:30–2:40 | Jenifer | Consola en vivo | Recorrido del usuario: inicio, buscar, preguntar al asistente con fuentes; una decisión de diseño. |
| 2:40–3:20 | Jenifer o Israel | Celular con Telegram | Capturar una nota desde Telegram y verla aparecer en la consola. |
| 3:20–4:30 | Diego | Diagramas y código | Del modelo de robustez a las clases; la parte de código más interesante y cómo se prueba. |
| 4:30–5:30 | Israel | Diagramas de arquitectura y despliegue | Estilo arquitectónico, cómo se despliega hoy y cómo sería en el servidor. |
| 5:30–6:00 | Todos | Cámara | Qué aprendió cada uno en una frase, cómo usaron la IA y qué sigue. |

## Guion por persona

### Aldo: apertura y requerimientos

- Saludo y presentación del equipo: [[PENDIENTE]]
- El problema, en tus palabras: [[PENDIENTE]]
- La visión del producto en una frase: [[PENDIENTE]]
- Un caso de uso de ejemplo (cuál y por qué): [[PENDIENTE]]
- Lo más difícil de los requerimientos: [[PENDIENTE]]

### Jenifer: experiencia de usuario

- Qué va a ver el público y por qué en ese orden: [[PENDIENTE]]
- Pregunta que le harás al asistente en vivo: [[PENDIENTE]]
- Una decisión de diseño que tomaste y por qué: [[PENDIENTE]]
- Qué rediseñarías: [[PENDIENTE]]

### Diego: diseño de software, código y pruebas

- Cómo conecta el modelo de robustez con el código: [[PENDIENTE]]
- La parte de código que vas a mostrar y qué tiene de interesante: [[PENDIENTE]]
- Cómo sabemos que funciona (pruebas): [[PENDIENTE]]

### Israel: arquitectura y despliegue

- El estilo arquitectónico en dos frases: [[PENDIENTE]]
- Cómo está desplegado para esta demo: [[PENDIENTE]]
- Qué haría falta para tenerlo 24/7 en el servidor: [[PENDIENTE]]

### Cierre (todos)

- Aldo: lo que aprendí… [[PENDIENTE]]
- Jenifer: lo que aprendí… [[PENDIENTE]]
- Diego: lo que aprendí… [[PENDIENTE]]
- Israel: lo que aprendí… [[PENDIENTE]]
- Una frase sobre cómo usamos la IA y cómo lo declaramos: [[PENDIENTE]]

## Plan B si algo falla en vivo

| Falla | Qué hacer |
|---|---|
| El asistente no responde | Mostrar la captura de esa pantalla y seguir; explicar en una frase qué debería verse. |
| Telegram no contesta | Pedirle al asistente de la consola «guarda que…»: lo guarda con su propia herramienta. Ojo: la pantalla Memoria → Capturar usa Comms, que `dev_stack.py` no levanta, así que en esta demo no funciona. |
| Se reinició la memoria | `python scripts/demo_escom.py` antes de grabar; si ya se está grabando, usar las capturas. |
| Se pasa de 7 minutos | Recortar primero el bloque de diagramas: el de la demo en vivo es el que valida. |
