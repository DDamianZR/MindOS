# Preguntas de defensa

Para ensayar antes del video y de cualquier revisión con la profesora. La regla para contestar: **si
no lo puedes explicar con tus palabras y señalarlo en el sistema, todavía no es tuyo.** No se trata de
memorizar respuestas, sino de que cada quien sepa qué hizo, por qué y qué aprendió.

Cada persona ensaya en voz alta sus preguntas y, al menos una vez, las de otra persona: en el video
cualquiera puede recibir una pregunta sobre el sistema completo.

---

## Preguntas para todo el equipo

1. ¿Qué problema resuelve MindOS y para quién? Dilo en una frase, sin palabras técnicas.
2. ¿Qué lo hace distinto de guardar notas en una app o de chatear con un asistente?
3. ¿Qué parte del sistema hizo cada uno y cómo se repartieron el trabajo?
4. ¿Cómo usaron la IA? ¿Qué generó, qué cambiaron ustedes y cómo comprobaron que lo generado era
   correcto?
5. ¿Qué decisión de diseño cambiarían si empezaran de nuevo?
6. ¿Qué falta para que MindOS esté en producción de verdad?

---

## Aldo: requerimientos y análisis

**Sobre sus artefactos**

1. ¿Cuál es la visión del producto? ¿Qué quedó explícitamente fuera del alcance y por qué?
2. ¿Cómo decidiste qué es un requerimiento funcional y qué uno no funcional? Da un ejemplo de cada uno.
3. Elige un RNF: ¿cómo se mide o se comprueba? ¿Qué valor tiene hoy el sistema?
4. ¿Qué diferencia hay entre un stakeholder y un actor? ¿Hay alguien que sea uno pero no el otro?
5. ¿Cuál regla de negocio te parece más importante y qué pasaría si el sistema no la cumpliera?
6. ¿Por qué elegiste esos 5 casos de uso para especificar y no otros?
7. Explica el flujo alterno más interesante de un caso de uso. ¿Qué ve el usuario cuando ocurre?
8. ¿Cómo se relaciona una historia de usuario con su caso de uso y con sus pruebas de aceptación?
9. ¿Cómo priorizaste el backlog? ¿Qué quedó como «Could» o «Won't» y por qué?

**Sobre su proceso**

10. ¿Qué artefacto te costó más trabajo y por qué?
11. ¿Qué cambiaste del borrador generado con IA? Da un ejemplo de algo que estaba mal o que no te
    convencía.
12. ¿Qué cambiarías de la especificación si tuvieras una semana más?

---

## Jenifer: UX/UI

**Sobre sus artefactos**

1. ¿Cómo navega una persona desde que entra hasta que hace su primera pregunta al asistente?
2. ¿Por qué modelar la navegación como máquina de estados? ¿Qué estados o transiciones no eran
   evidentes al principio?
3. En el storyboard, ¿cuál es el momento en que el usuario entiende el valor del producto?
4. ¿Qué pasa en la interfaz cuando algo falla (sin conexión, error del servidor, sesión vencida)?
5. ¿Qué decisiones tomaste para que la consola se use bien en el celular?
6. ¿Qué hiciste para la accesibilidad (contraste, foco, lectores de pantalla)?
7. ¿Por qué el canal de Telegram es parte de la experiencia y no solo un detalle técnico?
8. ¿Cómo elegiste las 10 capturas del video?

**Sobre su proceso**

9. ¿Qué pantalla rediseñarías y cómo?
10. ¿Qué cambiaste de los borradores generados con IA y por qué?
11. ¿Qué te costó más: definir los flujos o decidir qué mostrar en cada pantalla?

---

## Diego: programación, clases y pruebas

**Sobre sus artefactos**

1. Elige una tarjeta CRC: ¿qué responsabilidades tiene la clase y con quién colabora? ¿Por qué no
   le diste más responsabilidades?
2. En el modelo de robustez, ¿qué es un objeto frontera, uno de control y uno de entidad en el caso
   «Preguntar al asistente»?
3. ¿Cómo pasaste del análisis de robustez a los diagramas de secuencia?
4. Explica una de las tres partes de código que elegiste como la más compleja o elegante. ¿Qué
   alternativa descartaste?
5. ¿Cómo evita el sistema guardar notas duplicadas? ¿De dónde sale el umbral de 0,92?
6. ¿Qué pasa si el asistente falla a la mitad de una respuesta? ¿Cómo se deshace el turno?
7. ¿Cuántas pruebas automáticas tiene el sistema y qué cubren? ¿Qué no cubren?
8. Muestra una prueba de aceptación: ¿se prueba automáticamente o a mano? ¿Por qué?

**Sobre su proceso**

9. ¿Qué error de programación te costó más encontrar?
10. ¿Qué cambiaste del borrador generado con IA? ¿Encontraste algo que no coincidía con el código?
11. ¿Qué refactorizarías si tuvieras tiempo?

---

## Israel: servidores, componentes y despliegue

**Sobre sus artefactos**

1. ¿Qué estilo arquitectónico usa MindOS? ¿A qué estilo de referencia se parece y en qué se distingue?
2. ¿Por qué microservicios y no una sola aplicación? ¿Qué costo trajo esa decisión?
3. ¿Qué es un puerto y qué es un adaptador en este sistema? Da un ejemplo real.
4. En el modelo de ambiente, ¿con qué sistemas externos convive MindOS y qué pasa si uno falla?
5. ¿Cómo se despliega hoy para la presentación y cómo se desplegaría en el servidor?
6. ¿Por qué el bot de Telegram no necesita abrir puertos ni tener dominio?
7. ¿Qué se expone a internet en el despliegue objetivo y qué queda en la red interna? ¿Por qué?
8. ¿Cómo se respaldan los datos y cómo se restauran?

**Sobre su proceso**

9. ¿Qué falló la primera vez que levantaron el sistema y cómo lo resolviste?
10. ¿Qué cambiaste del borrador generado con IA?
11. ¿Qué pondrías primero si mañana el sistema tuviera que vivir 24/7?

---

## Preguntas difíciles que conviene tener listas

- «¿Esto lo hizo la IA?» → Contesten con la verdad y con detalle: qué se generó, qué rehicieron, qué
  decidieron ustedes y dónde está declarado (sección «Uso de IA» de cada artefacto).
- «Muéstrame en el código dónde pasa eso.» → Sepan abrir el archivo que citan en sus artefactos.
- «¿Por qué este diagrama y no otro?» → Relaciónenlo con la pregunta que contesta: el de robustez
  conecta casos de uso con diseño; el de despliegue, diseño con infraestructura.
- «¿Qué no funciona todavía?» → Díganlo sin rodeos (ver la sección «Pendiente» del plan).
