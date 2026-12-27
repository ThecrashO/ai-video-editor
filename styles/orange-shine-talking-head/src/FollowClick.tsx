import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, spring, Easing } from "remotion";
import { Slab, O, clamp } from "./broll/kit";

// ---------- end CTA: 3D Follow button with click (overlay, face stays visible) ----------
export const FollowClick: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const inn = spring({ frame, fps, config: { damping: 11 } });
  const clickAt = Math.round(fps * 1.0);
  const press = interpolate(frame, [clickAt, clickAt + 3, clickAt + 8], [0, 1, 0], clamp);
  const followed = frame > clickAt + 3;
  const cursor = interpolate(frame, [8, clickAt], [1, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  const out = interpolate(frame, [durationInFrames - 6, durationInFrames], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ perspective: 1200, alignItems: "center", opacity: out }}>
      <div style={{ position: "absolute", top: "74%", transformStyle: "preserve-3d", transform: `translateY(-50%) scale(${inn}) rotateX(${12 - 12 * inn}deg) rotateY(${Math.sin(frame / 15) * 8}deg)` }}>
        <div style={{ transform: `translateZ(${-14 * press}px)`, transformStyle: "preserve-3d" }}>
          <Slab w={520} h={140} r={70} depth={12} face={followed ? "linear-gradient(135deg,#2c3f48,#1a262d)" : `linear-gradient(135deg,#FFB35C,${O} 60%,#FF5A0A)`} edge={followed ? [30, 45, 55] : [200, 90, 15]}
            glow={followed ? "0 0 0 4px #FF8A1F inset" : "0 0 50px rgba(255,140,40,0.8)"}>
            <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", gap: 20, fontFamily: "MontBlack", fontSize: 60, color: followed ? O : "#1b0b00", letterSpacing: 2 }}>
              <span style={{ fontSize: 64 }}>{followed ? "✓" : "+"}</span>{followed ? "FOLLOWING" : "FOLLOW"}
            </div>
            {/* shine sweep */}
            <div style={{ position: "absolute", top: 0, bottom: 0, width: 90, left: interpolate(frame, [4, 22], [-120, 620], clamp), background: "linear-gradient(90deg,transparent,rgba(255,255,255,0.65),transparent)", transform: "skewX(-20deg)" }} />
          </Slab>
        </div>
        <svg width={90} height={110} viewBox="0 0 90 110" style={{ position: "absolute", left: 330 + 200 * cursor, top: 70 + 160 * cursor, transform: `translateZ(60px) scale(${1 - 0.15 * press})`, filter: "drop-shadow(0 6px 10px rgba(0,0,0,0.6))" }}>
          <path d="M8 4 L8 88 L30 68 L46 104 L62 96 L46 62 L76 62 Z" fill="#fff" stroke="#111" strokeWidth={5} strokeLinejoin="round" />
        </svg>
      </div>
    </AbsoluteFill>
  );
};
