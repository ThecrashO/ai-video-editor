import React from "react";
import { Composition } from "remotion";
import { OrangeShine, Plan } from "./OrangeShine";

const empty: Plan = { fps: 30, duration: 1, zoom: {}, punches: [], burns: [], broll: [], follow: null, cards: [] };

// One composition for every video: length and frame rate come from work/plan.json (passed as props).
export const Root: React.FC = () => (
  <Composition id="OrangeShine" component={OrangeShine} width={1080} height={1920} fps={30} durationInFrames={30}
    defaultProps={empty}
    calculateMetadata={({ props }) => ({ fps: props.fps, durationInFrames: Math.max(1, Math.floor(props.duration * props.fps)) })} />
);
