# Video «MindOS, tu agente personal» (fuente)

Código del video de 40 s que está en [`../mindos-agente-personal.mp4`](../mindos-agente-personal.mp4).
Está hecho con [Remotion](https://www.remotion.dev/): cada escena es un componente de React y el
video se renderiza desde el código.

| Archivo | Qué es |
|---|---|
| [`GUION.md`](GUION.md) | Texto de cada voz, en qué segundo entra y la nota de uso de IA |
| `src/Video.tsx` | Línea de tiempo: escenas, voces y efectos |
| `src/scenes/` | Las cinco escenas: Domingo, Falta, Planifica, Herramientas y Cierre |
| `public/capturas/` | Capturas reales de la consola |
| `public/voz/` | Las voces (provisionales, sintéticas) |
| `public/sfx/` | Efectos de sonido |

## Verlo y editarlo

Requiere Node 20 o más reciente.

```powershell
cd entregables/7-producto-funcionando/video/fuente
npm install
npm run dev
```

Se abre Remotion Studio en el navegador con la composición `MindOS`.

## Cambiar las voces por las del equipo

1. Cada quien graba su línea de [`GUION.md`](GUION.md) en un lugar sin eco, en WAV.
2. Reemplaza el archivo de `public/voz/` con el mismo nombre (`01-aldo.wav`, `02-jenifer.wav`,
   `03-diego.wav`, `04-israel.wav`, `05-aldo.wav`).
3. Revisa en Studio que la voz no se corte con la escena siguiente. Si dura más que la provisional,
   ajusta su `from` en `src/Video.tsx` o la duración de la escena en `src/theme.ts`.

## Exportar el MP4

```powershell
npx remotion render MindOS out/mindos.mp4
```

Sale en 1920×1080, 30 fps, 40 s. Copia el resultado a `entregables/7-producto-funcionando/video/` cuando esté aprobado.
