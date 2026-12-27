import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, spring, Easing } from "remotion";
import { Extrude, Stage, Backdrop, sideShade, Label, Slab, O, clamp } from "./kit";

// long typing: keyboard + endless text lines scrolling, tired
export const TypingScene: React.FC = () => {
  const frame = useCurrentFrame(); const { fps } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 13 } });
  const scroll = frame * 6;
  return (
    <AbsoluteFill><Backdrop />
      <Stage ry={-16 + Math.sin(frame / 14) * 8} rx={22} s={s} top="32%">
        <div style={{ position: "relative", width: 560, height: 520, transformStyle: "preserve-3d" }}>
          <Slab w={520} h={300} r={20} face="linear-gradient(160deg,#24343c,#16222a)" edge={[30, 45, 55]} depth={8}>
            <div style={{ position: "absolute", left: 30, right: 30, top: 20 - (scroll % 40), bottom: 0 }}>
              {Array.from({ length: 12 }).map((_, i) => <div key={i} style={{ height: 14, borderRadius: 7, margin: "12px 0", width: `${60 + ((i * 37) % 40)}%`, background: "#6f8c98" }} />)}
            </div>
          </Slab>
          <div style={{ position: "absolute", top: 330, transform: "translateZ(40px) rotateX(35deg)", transformStyle: "preserve-3d" }}>
            <Slab w={520} h={170} r={18} face="#1a262d" edge={[30, 45, 55]} depth={10}>
              {Array.from({ length: 30 }).map((_, i) => {
                const hit = (Math.floor(frame / 2) * 7 + 3) % 30 === i;
                return <div key={i} style={{ position: "absolute", left: 14 + (i % 10) * 50, top: 14 + Math.floor(i / 10) * 50, width: 42, height: 42, borderRadius: 8, background: hit ? O : "#34474f", transform: hit ? "translateY(4px)" : undefined }} />;
              })}
            </Slab>
          </div>
        </div>
      </Stage>
      <Label text="TYPING..." color={O} />
    </AbsoluteFill>
  );
};

// voice: 3D mic with waveform rings
export const VoiceScene: React.FC = () => {
  const frame = useCurrentFrame(); const { fps } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 12 } });
  const mic = (c: string, g: string) => (
    <svg width={220} height={400} viewBox="0 0 220 400"><rect x={50} y={10} width={120} height={210} rx={60} fill={c} /><path d="M20 160 A90 90 0 0 0 200 160" stroke={g} strokeWidth={18} fill="none" /><rect x={100} y={250} width={20} height={80} fill={g} /><rect x={50} y={330} width={120} height={22} rx={11} fill={g} /></svg>
  );
  return (
    <AbsoluteFill><Backdrop tint="rgba(255,140,40,0.3)" />
      <Stage ry={-20 + Math.sin(frame / 12) * 16} rx={6} s={s} top="31%">
        <div style={{ position: "relative", width: 220, height: 400, transformStyle: "preserve-3d" }}>
          {[0, 1, 2].map((k) => {
            const p = ((frame + k * 12) % 36) / 36;
            return <div key={k} style={{ position: "absolute", left: 110 - 140 - 200 * p, top: 120 - 140 - 200 * p, width: 280 + 400 * p, height: 280 + 400 * p, borderRadius: "50%", border: `6px solid ${O}`, opacity: 1 - p, transform: "translateZ(-30px)" }} />;
          })}
          <Extrude w={220} h={400} depth={12} step={2.5} front={<div style={{ filter: "drop-shadow(0 0 24px rgba(255,140,40,0.9))" }}>{mic(O, "#F4F1EA")}</div>} side={(i) => mic(sideShade(i, [200, 90, 15]), sideShade(i, [150, 150, 150]))} />
        </div>
        <div style={{ position: "absolute", left: -220, top: 430, display: "flex", gap: 10, alignItems: "center", transform: "translateZ(40px)" }}>
          {Array.from({ length: 22 }).map((_, i) => <div key={i} style={{ width: 18, borderRadius: 9, background: i % 5 === 2 ? O : "#9fb4bd", height: 20 + 70 * Math.abs(Math.sin(frame / 3 + i * 0.8)) }} />)}
        </div>
      </Stage>
      <Label text="JUST TALK" color={O} />
    </AbsoluteFill>
  );
};

// messy notes -> organized list
export const OrganizeScene: React.FC = () => {
  const frame = useCurrentFrame(); const { durationInFrames } = useVideoConfig();
  const p = interpolate(frame, [durationInFrames * 0.2, durationInFrames * 0.65], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const chips = Array.from({ length: 5 });
  return (
    <AbsoluteFill><Backdrop />
      <Stage ry={Math.sin(frame / 15) * 12} rx={10} top="31%">
        <div style={{ position: "relative", width: 520, height: 520, transformStyle: "preserve-3d" }}>
          {chips.map((_, i) => {
            const mx = (i * 173) % 380, my = (i * 97) % 360, mr = ((i * 53) % 50) - 25, mz = ((i * 41) % 120) - 40;
            const tx = 40, ty = 30 + i * 96;
            const x = mx + (tx - mx) * p, y = my + (ty - my) * p, r = mr * (1 - p), z = mz * (1 - p);
            return <div key={i} style={{ position: "absolute", left: x, top: y, transform: `translateZ(${z}px) rotate(${r}deg)`, transformStyle: "preserve-3d" }}>
              <Slab w={440} h={78} r={18} face={p > 0.95 && i === 0 ? `linear-gradient(135deg,#FFB35C,${O})` : "#22333b"} edge={[30, 45, 55]} depth={5}>
                <div style={{ position: "absolute", left: 22, top: 18, fontFamily: "MontBlack", fontSize: 36, color: p > 0.95 && i === 0 ? "#1b0b00" : O, opacity: p }}>{i + 1}</div>
                <div style={{ position: "absolute", left: 80, top: 31, width: 240 - (i % 3) * 40, height: 16, borderRadius: 8, background: "#6f8c98" }} />
              </Slab>
            </div>;
          })}
        </div>
      </Stage>
      <Label text="ORGANIZED" color={O} />
    </AbsoluteFill>
  );
};

// main points -> video script
export const ScriptScene: React.FC = () => {
  const frame = useCurrentFrame(); const { fps, durationInFrames } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 13 } });
  const flip = interpolate(frame, [durationInFrames * 0.5, durationInFrames * 0.62], [0, 180], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const back = flip > 90;
  return (
    <AbsoluteFill><Backdrop />
      <Stage ry={-14 + Math.sin(frame / 15) * 8} rx={8} s={s} top="31%">
        <div style={{ transform: `scaleX(${Math.max(0.02, Math.abs(Math.cos((flip * Math.PI) / 180)))})`, transformStyle: "preserve-3d" }}>
          <Slab w={440} h={560} r={24} face={back ? `linear-gradient(160deg,#FFC27A,${O})` : "linear-gradient(160deg,#24343c,#16222a)"} edge={back ? [200, 90, 15] : [30, 45, 55]} depth={10}
            glow={back ? "0 0 40px rgba(255,140,40,0.7)" : undefined}>
            <div style={{ position: "absolute", left: 36, top: 30, fontFamily: "MontBlack", fontSize: 40, color: back ? "#1b0b00" : O }}>{back ? "▶ SCRIPT" : "MAIN POINTS"}</div>
            {(back ? [0, 1, 2, 3, 4, 5] : [0, 1, 2]).map((k) => (
              <div key={k} style={{ position: "absolute", left: 36, top: 120 + k * (back ? 66 : 120), display: "flex", gap: 18, alignItems: "center" }}>
                {!back && <div style={{ width: 30, height: 30, borderRadius: 15, background: O }} />}
                <div style={{ width: back ? 340 - (k % 3) * 50 : 280, height: back ? 16 : 22, borderRadius: 10, background: back ? "rgba(40,15,0,0.5)" : "#7d9aa6" }} />
              </div>
            ))}
          </Slab>
        </div>
      </Stage>
      <Label text={back ? "VIDEO SCRIPT" : "MAIN POINTS"} color={O} />
    </AbsoluteFill>
  );
};

export const WorkflowScene: React.FC = () => {
  const frame = useCurrentFrame(); const { durationInFrames } = useVideoConfig();
  const steps = ["WHO", "STEP 1", "STEP 2", "AI"];
  const span = durationInFrames * 0.7;
  return (
    <AbsoluteFill><Backdrop />
      <Stage ry={Math.sin(frame / 18) * 10} rx={12} s={1.35} top="30%">
        <div style={{ position: "relative", width: 520, height: 600, transformStyle: "preserve-3d" }}>
          {steps.map((s, i) => {
            const t0 = 4 + (i * span) / steps.length;
            const p = interpolate(frame, [t0, t0 + 12], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
            const last = i === steps.length - 1;
            return <React.Fragment key={i}>
              <div style={{ position: "absolute", left: 60, top: i * 150, opacity: p, transform: `translateZ(${(1 - p) * 160}px) translateY(${(1 - p) * 30}px)`, transformStyle: "preserve-3d" }}>
                <Slab w={400} h={100} r={22} face={last ? `linear-gradient(135deg,#FFB35C,${O})` : "#22333b"} edge={[30, 45, 55]} depth={6} glow={last ? `0 0 50px ${O}` : undefined}>
                  <div style={{ position: "absolute", left: 26, top: 28, width: 44, height: 44, borderRadius: 22, background: last ? "#1b0b00" : O, color: last ? O : "#1b0b00", fontFamily: "MontBlack", fontSize: 26, textAlign: "center", lineHeight: "44px" }}>{i + 1}</div>
                  <div style={{ position: "absolute", left: 96, top: 30, fontFamily: "MontBlack", fontSize: 36, letterSpacing: 4, color: last ? "#1b0b00" : "#e8f1f4" }}>{s}</div>
                </Slab>
              </div>
              {i > 0 && <div style={{ position: "absolute", left: 254, top: i * 150 - 48, width: 12, height: 44 * p, borderRadius: 6, background: O, boxShadow: `0 0 16px ${O}` }} />}
            </React.Fragment>;
          })}
        </div>
      </Stage>
      <Label text="MAP YOUR WORKFLOW" color={O} />
    </AbsoluteFill>
  );
};
