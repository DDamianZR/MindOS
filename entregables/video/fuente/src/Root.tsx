import React from "react";
import { Composition } from "remotion";
import { MindOSVideo } from "./Video";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition
      id="MindOS"
      component={MindOSVideo}
      durationInFrames={1200}
      fps={30}
      width={1920}
      height={1080}
    />
  </>
);
