import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, spring, Easing } from "remotion";
import { Stage, Backdrop, Label, Slab, Person, O, clamp } from "./kit";

// new employee being onboarded: manager -> new hire with "NEW" badge, explanation cards flow over
export const OnboardScene: React.FC = () => {
  const frame = useCurrentFrame(); const { fps } = useVideoConfig();
  const a = spring({ frame, fps, config: { damping: 13 } });
  const b = spring({ frame: frame - 8, fps, config: { damping: 12 } });
  return (
    <AbsoluteFill><Backdrop />
      <Stage ry={Math.sin(frame / 16) * 12} rx={8} top="31%">
        <div style={{ position: "relative", width: 640, height: 440, transformStyle: "preserve-3d" }}>
          <div style={{ position: "absolute", left: 0, top: 170, transform: `scale(${a})`, transformStyle: "preserve-3d" }}><Person col="#5f7f8d" edge={[40, 60, 70]} /></div>
          <div style={{ position: "absolute", left: 470, top: 170, transform: `scale(${b})`, transformStyle: "preserve-3d" }}>
            <Person col={O} edge={[200, 90, 15]} />
            <div style={{ position: "absolute", left: 40, top: 150, transform: "translateZ(30px)", padding: "6px 16px", borderRadius: 10, background: "#F4F1EA", fontFamily: "MontBlack", fontSize: 30, color: "#1b0b00" }}>NEW</div>
          </div>
          {[0, 1, 2].map((k) => {
            const p = ((frame - 12 - k * 14) % 42) / 30;
            if (frame < 12 + k * 14 || p < 0 || p > 1) return null;
            return <div key={k} style={{ position: "absolute", left: 150 + 300 * p, top: 150 - 90 * Math.sin(p * Math.PI), width: 70, height: 50, borderRadius: 10, background: "#FFC27A",
              transform: "translateZ(120px)", boxShadow: "0 0 18px rgba(255,140,40,0.8)", opacity: Math.min(1, (1 - p) * 4) }} />;
          })}
        </div>
      </Stage>
      <Label text="ONBOARDING" color={O} />
    </AbsoluteFill>
  );
};

// AI brief profile card: 4 rows fill in; `rows` says which rows are active in this cutaway
const ROWS = [{ k: "BUSINESS", ic: "🏪" }, { k: "CUSTOMERS", ic: "👥" }, { k: "WRITING STYLE", ic: "✍️" }, { k: "DON'T", ic: "⛔" }];
export const BriefScene: React.FC<{ rows: number[] }> = ({ rows }) => {
  const frame = useCurrentFrame(); const { fps, durationInFrames } = useVideoConfig();
  const inn = spring({ frame, fps, config: { damping: 14 } });
  const per = durationInFrames / rows.length;
  return (
    <AbsoluteFill><Backdrop />
      <Stage ry={-14 + Math.sin(frame / 16) * 10} rx={10} s={inn} top="31%">
        <Slab w={520} h={600} r={28} face="linear-gradient(160deg,#24343c,#16222a)" edge={[30, 45, 55]} depth={12}>
          <div style={{ position: "absolute", left: 40, top: 30, fontFamily: "MontBlack", fontSize: 40, color: O, letterSpacing: 4 }}>AI BRIEF</div>
          {ROWS.map((r, i) => {
            const idx = rows.indexOf(i);
            const done = idx >= 0 ? interpolate(frame, [idx * per, idx * per + 12], [0, 1], clamp) : (i < Math.min(...rows) ? 1 : 0);
            const active = idx >= 0 && frame >= idx * per && frame < (idx + 1) * per;
            return (
              <div key={i} style={{ position: "absolute", left: 30, top: 110 + i * 118, width: 460, height: 96, borderRadius: 20,
                background: active ? `linear-gradient(135deg,#FFB35C,${O})` : "#1c2a31", boxShadow: active ? "0 0 36px rgba(255,140,40,0.7)" : undefined,
                transform: `scale(${active ? 1.04 : 1})`, display: "flex", alignItems: "center", gap: 20, padding: "0 24px" }}>
                <span style={{ fontSize: 44 }}>{r.ic}</span>
                <div style={{ flex: 1 }}>
                  <div style={{ fontFamily: "MontBlack", fontSize: 26, color: active ? "#1b0b00" : "#9fb4bd" }}>{r.k}</div>
                  <div style={{ marginTop: 8, height: 14, borderRadius: 7, width: `${90 * done}%`, background: active ? "rgba(40,15,0,0.55)" : "#5f7f8d" }} />
                </div>
              </div>
            );
          })}
        </Slab>
      </Stage>
      <Label text="TELL AI ABOUT YOU" color={O} />
    </AbsoluteFill>
  );
};
