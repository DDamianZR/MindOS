# Diálogo para presentar el avance: Aldo, Diego e Israel

> **Borrador generado con IA, pendiente de revisión.** Cada uno lo reescribe con sus palabras
> antes de presentarlo; no es para leerse tal cual.

**Duración:** 7 a 8 minutos. **Qué hay en pantalla:** la consola de MindOS abierta en la PC donde
corre el servidor (en Vercel, <https://mindos-five.vercel.app>, o en <http://localhost:3000>), en la
vista **Telegram**, y un celular con el bot **@MindOS_escom_bot**.

**Antes de empezar:** el servidor está corriendo (`python scripts/dev_stack.py`), la memoria de
demostración de la ESCOM está cargada, ya entraron a la consola y el celular está en el chat del bot.

| Quién | Su perspectiva |
|---|---|
| **Aldo** | Qué problema resolvemos y qué tiene que hacer el sistema: visión, actores, casos de uso y reglas de negocio |
| **Diego** | Cómo está hecho por dentro: los servicios, el asistente y las pruebas |
| **Israel** | Dónde y cómo corre: servidor, base de datos, Telegram y la web en Vercel |

---

## 1. Apertura (40 s)

**Aldo:** Buenas tardes. Somos Aldo, Diego e Israel, del equipo de MindOS.

**Aldo:** Empiezo con el problema. Un estudiante anota cosas en todas partes: en el chat del grupo, en
el correo, en libretas. Cuando necesita recordar qué decidió o qué le pidieron, no sabe dónde quedó, y
a veces dos fuentes dicen cosas distintas. MindOS es un agente personal que guarda todo eso, lo
relaciona y te contesta diciendo de dónde sacó cada dato.

**Diego:** Cada uno va a contar su parte. Aldo, qué tiene que hacer el sistema; yo, cómo está
construido; e Israel, dónde corre.

---

## 2. La parte de Aldo: qué tiene que hacer (1 min 30 s)

**Aldo:** Partimos de una visión: MindOS es para **una sola persona**, el dueño de su memoria, que
captura lo que piensa y decide desde los canales que ya usa y necesita recuperarlo después, sin perder
la versión anterior.

**Aldo:** De ahí salieron los **actores**: la persona dueña, el asistente que actúa por ella y los
canales por los que llega la información, como Telegram. Y cinco **casos de uso** principales:
capturar, buscar, preguntarle al asistente, aprobar lo que el agente propone y programar rutinas.

**Diego:** ¿Y cómo se decide qué puede hacer y qué no?

**Aldo:** Con **reglas de negocio**. Dos ejemplos que van a ver ahorita: la primera, **nada de lo
capturado se borra**; si algo cambia, se guarda una versión nueva y la anterior se conserva. La
segunda, si dos notas se contradicen, **el sistema no escoge una**: te avisa de la contradicción.

**Aldo:** Lo que vamos a mostrar en vivo es el caso de uso **«Preguntar al asistente»**, pero
entrando por Telegram en lugar de la consola.

---

## 3. La demostración en vivo (1 min 30 s)

**Diego:** Le escribo al bot desde mi celular.

*(Diego escribe en Telegram: «¿Qué decidí sobre el TT y cuándo es la entrega del TT1?»)*

**Israel:** Mientras responde, miren la pantalla. Es la consola en la vista **Telegram**; se actualiza
sola cada cinco segundos.

*(Aparece la conversación con el nombre de Diego y la etiqueta «Telegram».)*

**Diego:** Aquí sale mi pregunta con mi nombre, y la respuesta de MindOS. Dice qué decidí, por
ejemplo usar YOLOv8s como detector, y cita las notas de donde lo sacó.

**Aldo:** Y fíjense en la fecha del TT1: un mensaje de WhatsApp dice el 12 y el correo oficial dice
del 8 al 10. El asistente no inventa una: avisa que no coinciden. Eso es la regla de negocio que les
contaba.

---

## 4. La parte de Diego: cómo está hecho (1 min 30 s)

**Diego:** Por dentro, MindOS son servicios separados: **Memory** guarda el conocimiento, **Agents**
tiene al asistente y las rutinas, **Comms** recibe lo que llega de fuera y el **canal de Telegram** es
un servicio aparte.

**Aldo:** ¿Por qué Telegram va aparte y no dentro del asistente?

**Diego:** Porque cada servicio tiene una sola responsabilidad. El de Telegram solo lee los mensajes
del bot y se los pasa al asistente; no sabe nada de la base de datos. Si mañana agregamos WhatsApp, se
hace otro canal igual sin tocar al asistente. Es lo que está en el diagrama de componentes y en el
modelo de dominio.

**Diego:** Para esta entrega agregué que cada conversación guarde **por qué canal llegó** y **quién
escribió**, y la vista que acaban de ver. También corregí la búsqueda de decisiones: si había muchas
notas sobre el mismo tema, las decisiones se quedaban fuera de los resultados.

**Israel:** ¿Y cómo saben que no se rompió nada?

**Diego:** Con pruebas automáticas; tenemos más de 300. Para estos cambios agregué pruebas que
revisan que la conversación de Telegram se guarde con su canal y su autor, y que una decisión
aparezca aunque haya muchas notas parecidas. Se corren en cada cambio que entra al repositorio.

---

## 5. La parte de Israel: dónde corre (1 min 30 s)

**Israel:** Hoy todo corre en una PC con Windows, sin Docker. Un script levanta los cuatro servicios y
el canal de Telegram, cada uno en su puerto.

**Aldo:** ¿Y si se apaga la PC, se pierde la memoria?

**Israel:** No. La memoria se guarda en un **PostgreSQL propio con pgvector**, que también sirve
para buscar por significado y no solo por palabras. Si reiniciamos, la memoria y las conversaciones
siguen ahí.

**Israel:** Cuidamos la seguridad. Telegram funciona con *long polling*: nuestra PC le pregunta a
Telegram si hay mensajes nuevos, en vez de que Telegram entre a la PC. Así **no abrimos ningún puerto
a internet**, y el bot solo responde a los usuarios autorizados del equipo.

**Diego:** ¿Y la página de Vercel cómo ve los datos, si la PC no está expuesta?

**Israel:** La página vive en Vercel, pero los datos no salen de la PC: el navegador de esta misma
máquina se conecta al servidor local, y el servidor solo acepta peticiones de la consola. Desde otra
computadora la consola aparece como vista previa, sin datos.

**Israel:** El siguiente paso es un servidor de verdad. El diseño ya está en `/produccion`: Traefik al
frente, los servicios en contenedores, PostgreSQL, Redis y respaldos.

---

## 6. Cierre (30 s)

**Aldo:** En resumen: tenemos definidos el problema, los actores, los casos de uso y las reglas, y lo
que acaban de ver cumple uno de esos casos de uso de punta a punta.

**Diego:** Está construido en servicios separados, con pruebas que lo respaldan.

**Israel:** Y corre de forma estable, guarda todo en una base de datos y no expone la máquina. Lo que
sigue es llevarlo a un servidor.

**Aldo:** Gracias. ¿Preguntas?

---

## Si preguntan

| Pregunta | Quién responde | Idea de respuesta |
|---|---|---|
| ¿Para quién es el sistema? | Aldo | Para una sola persona, el dueño de su memoria; no es una red social ni un sistema multiusuario |
| ¿Cuáles son los requerimientos más importantes? | Aldo | Capturar sin perder versiones, responder con fuentes y avisar las contradicciones |
| ¿Qué modelo usa el asistente? | Diego | La API de Claude. Sin clave funciona en modo demostración |
| ¿Cuánto cuesta cada respuesta? | Diego | Unos centavos de dólar; la consola lleva la cuenta en Inicio |
| ¿Qué pasa si alguien que no es del equipo le escribe al bot? | Israel | No le contesta nada de la memoria: le dice que no está autorizado y le muestra su ID |
| ¿Por qué no está ya en un servidor? | Israel | Para no exponer la PC sin antes tener respaldos probados y credenciales propias; el plan está en `/produccion` |
| ¿Cómo se organizaron? | Los tres | Cada uno tiene su disciplina y hace commit desde su cuenta; el historial está en GitHub |

## Si algo falla en vivo

- **El bot no contesta:** revisar la terminal del servidor. Si no se recupera, mostrar una
  conversación anterior en la vista Telegram (botón «Todos los canales»).
- **La consola dice «Vista previa» o «No se pudieron cargar las cifras»:** entrar de nuevo con el
  usuario y la contraseña, o usar <http://localhost:3000>, que es la misma consola.
- **El asistente dice «No se pudo conectar con la API de Claude»:** revisar la conexión a internet de
  la PC y reiniciar el servidor.
- **Nada funciona:** usar el video de 40 s y las capturas.

## Uso de IA

Este diálogo lo redactó un asistente de IA a partir del repositorio, de los borradores de
`entregables/2-requerimientos/` y de la guía `entregables/equipo/como-mostrar-el-avance.md`. Aldo, Diego e Israel lo
revisan, lo reescriben con sus palabras y lo ensayan una vez con el sistema corriendo.
