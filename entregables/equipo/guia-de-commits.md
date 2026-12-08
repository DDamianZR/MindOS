# Guía de commits del equipo

El historial del repositorio es parte de la entrega: la profesora lo revisa para ver quién hizo qué
y cómo avanzó el proyecto. Un buen historial no necesita ser perfecto, necesita ser **verdadero y
legible**: cada commit lo hace quien hizo el cambio, desde su cuenta, y dice qué cambió.

## 1. Antes del primer commit: tu identidad

Cada quien configura su nombre y correo en su computadora, los mismos de su cuenta de GitHub:

```powershell
git config --global user.name "Tu Nombre"
git config --global user.email "tu-correo@ejemplo.com"
```

Comprueba con `git config user.name` y `git config user.email`. Si trabajas en una computadora
prestada, configura la identidad solo para el repo (sin `--global`) y quítala al terminar.

**Nunca** hagas commits con el nombre de otra persona ni subas trabajo ajeno como tuyo. Si alguien
te ayudó, dilo en el mensaje (ver «Coautoría» abajo).

## 2. La convención: tipo + descripción

```text
tipo(área): qué cambió, en presente y en minúscula
```

- **tipo:** qué clase de cambio es (tabla de abajo).
- **área** (opcional): la parte del sistema o el entregable: `srs`, `gui`, `despliegue`, `memory`.
- **descripción:** máximo ~70 caracteres. Qué hace el commit, no qué hiciste tú: «agrega reglas de
  negocio de versionado», no «hice las reglas».

Si hace falta explicar el porqué, deja una línea en blanco y escríbelo en el cuerpo.

| Tipo | Cuándo usarlo | Ejemplo |
|---|---|---|
| `feat` | Funcionalidad nueva del sistema. | `feat(telegram): responde con las fuentes consultadas` |
| `fix` | Corrige algo que **estaba mal** y se puede describir el error. | `fix(gateway): la API key ya no puede activar rutinas` |
| `docs` | Documentación y artefactos del curso (casi todo lo de `entregables/`). | `docs(srs): agrega RNF de seguridad con su forma de medición` |
| `refactor` | Cambia cómo está hecho el código sin cambiar lo que hace. | `refactor(memory): separa el cálculo de similitud en su propia función` |
| `test` | Agrega o corrige pruebas. | `test(agents): prueba de reintentos del turno del asistente` |
| `style` | Formato del código sin cambiar comportamiento (espacios, orden de imports). | `style(dashboard): ordena los imports de la vista de rutinas` |
| `chore` | Mantenimiento que no es código ni docs: dependencias, configuración. | `chore: ignora la carpeta de capturas temporales` |

## 3. Cómo no ponerle `fix` a todo

Antes de escribir `fix`, contesta: **¿cuál era el error?** Si no puedes decirlo en una frase
(«el botón no hacía nada», «la consulta devolvía notas archivadas»), no es un `fix`.

| Lo que hiciste | No | Sí |
|---|---|---|
| Completaste una sección del SRS | `fix srs` | `docs(srs): completa los requerimientos funcionales RF-01 a RF-12` |
| Corregiste un dato equivocado en un diagrama | `fix` | `docs(despliegue): corrige el puerto de Traefik en el diagrama` |
| Cambiaste redacción después de la revisión | `fix cambios` | `docs(vision): aplica comentarios de la revisión de Israel` |
| Arreglaste un error real del código | `fix bug` | `fix(capture): la cola offline no reintentaba tras reconectar` |
| Moviste el borrador a su carpeta final | `fix` | `docs(actores): pasa el borrador revisado a requerimientos/` |
| Subiste varias cosas sin relación | `fix varias cosas` | Haz un commit por cada cosa. |

Otros mensajes que conviene evitar: «cambios», «update», «ya quedó», «asdf», «avance», «final»,
«final2». No dicen qué cambió.

## 4. Tamaño de un commit

- **Un commit = un cambio con sentido propio.** Si en el mensaje necesitas un «y» para unir dos cosas
  que no tienen relación, son dos commits.
- Haz commit cuando termines una sección, no al final del día con todo junto. Varios commits pequeños
  muestran cómo avanzó el trabajo; uno gigante no muestra nada.
- Revisa qué vas a subir antes de cada commit: `git status` y `git diff --staged`.

## 5. Ramas y pull requests

```powershell
git switch master
git pull
git switch -c docs/reglas-de-negocio
# ... trabajar y hacer commits ...
git push -u origin docs/reglas-de-negocio
```

Abre el pull request en GitHub y pide que **otra persona** lo revise. Quien revisa deja comentarios
concretos («RN-03 no dice de dónde sale el 0,92») y el autor los atiende con nuevos commits
(`docs(reglas): agrega la fuente de RN-03`). La revisión queda registrada y cuenta como evidencia de
trabajo en equipo.

Nombres de rama: `tipo/tema-corto`, por ejemplo `docs/srs`, `docs/storyboard`, `feat/telegram-fotos`.

## 6. Coautoría (cuando dos personas trabajaron juntas)

Si Jenifer hizo la GUI de un caso de uso que integra Aldo, Aldo puede reconocerlo en su commit:

```text
docs(cu-03): agrega el diseño de GUI del asistente

Co-authored-by: Jenifer <correo-de-jenifer@ejemplo.com>
```

Úsalo solo cuando la otra persona de verdad participó en ese cambio.

## 7. Errores frecuentes y cómo arreglarlos

| Problema | Solución |
|---|---|
| Me equivoqué en el mensaje del **último** commit y **no lo he subido** | `git commit --amend -m "mensaje correcto"` |
| Ya lo subí | Déjalo; el siguiente commit sí, bien escrito. No reescribas historia compartida. |
| Subí un archivo que no iba | `git rm --cached archivo` y agrégalo a `.gitignore`, en un commit `chore`. |
| Trabajé en `master` por error | `git switch -c mi-rama` antes de hacer commit: los cambios se van contigo. |
| Conflicto al hacer `pull` | Abre el archivo, elige qué se queda entre las marcas `<<<<<<<` y `>>>>>>>`, guarda, `git add` y `git commit`. Si no entiendes el conflicto, pide ayuda antes de borrar algo. |
