import React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, Sequence, staticFile, Track } from "remotion";
import { COLOR, SCENES, s } from "./theme";
import { Domingo } from "./scenes/Domingo";
import { Falta } from "./scenes/Falta";
import { Planifica } from "./scenes/Planifica";
import { Herramientas } from "./scenes/Herramientas";
import { Cierre } from "./scenes/Cierre";

// Voces provisionales (sintéticas): cada integrante reemplaza su archivo de public/voz con su grabación.
export const MindOSVideo: React.FC = () => (
  <AbsoluteFill style={{ background: COLOR.paper }}>
    <Track name="Escenas">
      <Sequence name="Domingo" from={s(SCENES.domingo.from)} durationInFrames={s(SCENES.domingo.duration)}>
        <Domingo />
      </Sequence>
      <Sequence name="Qué falta" from={s(SCENES.falta.from)} durationInFrames={s(SCENES.falta.duration)}>
        <Falta />
      </Sequence>
      <Sequence name="Planifica" from={s(SCENES.planifica.from)} durationInFrames={s(SCENES.planifica.duration)}>
        <Planifica />
      </Sequence>
      <Sequence name="Herramientas" from={s(SCENES.herramientas.from)} durationInFrames={s(SCENES.herramientas.duration)}>
        <Herramientas />
      </Sequence>
      <Sequence name="Cierre" from={s(SCENES.cierre.from)} durationInFrames={s(SCENES.cierre.duration)}>
        <Cierre />
      </Sequence>
    </Track>
    <Track name="Voces">
      <Audio name="Aldo 1" src={staticFile("voz/01-aldo.wav")} from={s(0.4)} />
      <Audio name="Jenifer" src={staticFile("voz/02-jenifer.wav")} from={s(6.4)} />
      <Audio name="Diego" src={staticFile("voz/03-diego.wav")} from={s(15.6)} />
      <Audio name="Israel" src={staticFile("voz/04-israel.wav")} from={s(25.6)} />
      <Audio name="Aldo 2" src={staticFile("voz/05-aldo.wav")} from={s(35.6)} />
    </Track>
    <Track name="Efectos">
      <Audio name="Notificación" src={staticFile("sfx/notificacion.mp3")} from={s(0.15)} trimBefore={s(1.75)} durationInFrames={s(2)} volume={0.5} />
      <Audio name="Clic activar" src={staticFile("sfx/clic.mp3")} from={s(24.0)} volume={0.7} />
      <Audio name="Golpe contradicción" src={staticFile("sfx/golpe.mp3")} from={s(12.15)} volume={0.4} />
      <Audio name="Subida marca" src={staticFile("sfx/subida.mp3")} from={s(33.65)} volume={0.4} />
    </Track>
  </AbsoluteFill>
);
