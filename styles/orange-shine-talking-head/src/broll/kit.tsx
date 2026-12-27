// Shared 3D kit for the 3D Icon B-roll: extruded shapes, stage, backdrop, label, cutaway wrapper.
import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, Easing } from "remotion";

export const O = "#FF8A1F";
export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// ---------- shared 3D helpers (CSS 3D, extruded by stacking layers) ----------
export const DEPTH = 16;
export const Extrude: React.FC<{ w: number; h: number; front: React.ReactNode; side: (i: number) => React.ReactNode; depth?: number; step?: number }> =
  ({ w, h, front, side, depth = DEPTH, step = 2.2 }) => (
  <div style={{ position: "relative", width: w, height: h, transformStyle: "preserve-3d" }}>
    {Array.from({ length: depth }).map((_, i) => (
      <div key={i} style={{ position: "absolute", inset: 0, transform: `translateZ(${-(i + 1) * step}px)` }}>{side(i)}</div>
    ))}
    <div style={{ position: "absolute", inset: 0, transform: "translateZ(0px)" }}>{front}</div>
  </div>
);

export const Stage: React.FC<{ children: React.ReactNode; rx?: number; ry?: number; s?: number; top?: string }> = ({ children, rx = 0, ry = 0, s = 1, top = "30%" }) => (
  <AbsoluteFill style={{ perspective: 1400, alignItems: "center" }}>
    <div style={{ position: "absolute", top, left: "50%", transformStyle: "preserve-3d",
      transform: `translate(-50%,-50%) scale(${s}) rotateX(${rx}deg) rotateY(${ry}deg)` }}>{children}</div>
  </AbsoluteFill>
);

export const Backdrop: React.FC<{ tint?: string }> = ({ tint = "rgba(255,110,20,0.22)" }) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 32%, #1c2a30 0%, #0a0f12 55%, #050708 100%)" }}>
      <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 30%, ${tint}, transparent 45%)` }} />
      {/* perspective grid floor */}
      <AbsoluteFill style={{ perspective: 900 }}>
        <div style={{ position: "absolute", left: "-50%", width: "200%", top: "52%", height: 1400,
          transform: "rotateX(72deg)", transformOrigin: "top",
          backgroundImage: "linear-gradient(rgba(255,140,50,0.22) 2px, transparent 2px), linear-gradient(90deg, rgba(255,140,50,0.22) 2px, transparent 2px)",
          backgroundSize: "90px 90px", backgroundPosition: `0 ${frame * 3}px`,
          maskImage: "linear-gradient(transparent, #000 20%, #000 50%, transparent)", WebkitMaskImage: "linear-gradient(transparent, #000 20%, #000 50%, transparent)" }} />
      </AbsoluteFill>
      {/* drifting dust */}
      {Array.from({ length: 26 }).map((_, i) => {
        const x = (i * 137) % 1080, y0 = (i * 263) % 1920;
        const y = (y0 - frame * (1 + (i % 4))) % 1920;
        return <div key={i} style={{ position: "absolute", left: x, top: y < 0 ? y + 1920 : y, width: 4 + (i % 3) * 2, height: 4 + (i % 3) * 2,
          borderRadius: 9, background: "rgba(255,170,90,0.5)", filter: "blur(1px)" }} />;
      })}
    </AbsoluteFill>
  );
};

export const sideShade = (i: number, base = [200, 80, 10]) => {
  const k = 1 - i / (DEPTH * 1.4);
  return `rgb(${Math.round(base[0] * k)},${Math.round(base[1] * k)},${Math.round(base[2] * k)})`;
};

// `label` in a config b-roll entry overrides the scene's own title.
export const LabelContext = React.createContext<string | undefined>(undefined);
export const Label: React.FC<{ text: string; color: string }> = ({ text, color }) => {
  const custom = React.useContext(LabelContext);
  const frame = useCurrentFrame();
  const p = interpolate(frame, [4, 12], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ alignItems: "center", top: "6.5%" }}>
      <div style={{ fontFamily: "MontBlack", fontSize: 40, letterSpacing: 14, color, opacity: p * 0.85, filter: `blur(${(1 - p) * 6}px)` }}>{custom ?? text}</div>
    </AbsoluteFill>
  );
};

// ---------- cutaway wrapper: zoom-blur in/out ----------
export const Cutaway: React.FC<{ children: React.ReactNode; fin?: boolean; fout?: boolean }> = ({ children, fin = true, fout = true }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const a = !fin ? 1 : interpolate(frame, [0, 9], [0, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
  const b = !fout ? 1 : interpolate(frame, [durationInFrames - 9, durationInFrames], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const v = Math.min(a, b);
  return (
    <AbsoluteFill style={{ opacity: v, transform: `scale(${1.25 - 0.25 * v})`, filter: `blur(${(1 - v) * 24}px)` }}>{children}</AbsoluteFill>
  );
};

// rounded card / chip with thickness
export const Slab: React.FC<{ w: number; h: number; face: string; edge: number[]; children?: React.ReactNode; depth?: number; r?: number | string; glow?: string }> = ({ w, h, face, edge, children, depth = 8, r = 24, glow }) => (
  <Extrude w={w} h={h} depth={depth} step={3}
    front={<div style={{ width: w, height: h, borderRadius: r, background: face, boxShadow: glow, position: "relative", overflow: "hidden" }}>{children}</div>}
    side={(i) => <div style={{ width: w, height: h, borderRadius: r, background: sideShade(i, edge) }} />} />
);

export const Person: React.FC<{ col: string; edge: number[]; s?: number }> = ({ col, edge, s = 1 }) => {
  const svg = (c: string) => (<svg width={160 * s} height={220 * s} viewBox="0 0 160 220"><circle cx={80} cy={55} r={45} fill={c} /><path d="M10 215 C10 140 40 115 80 115 C120 115 150 140 150 215 Z" fill={c} /></svg>);
  return <Extrude w={160 * s} h={220 * s} depth={10} step={2.5} front={svg(col)} side={(i) => svg(sideShade(i, edge))} />;
};
