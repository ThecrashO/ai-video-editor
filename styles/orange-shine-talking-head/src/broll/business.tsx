import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, spring, Easing } from "remotion";
import { Extrude, Stage, Backdrop, sideShade, Label, Slab, Person, O, clamp } from "./kit";

const useIn = (damping = 13) => { const frame = useCurrentFrame(); const { fps } = useVideoConfig(); return spring({ frame, fps, config: { damping } }); };

// 

// ---------- daily repetitive tasks: clipboard checklist being written ----------
export const Checklist: React.FC = () => {
  const frame = useCurrentFrame();
  const inn = useIn();
  const items = 4;
  return (
    <AbsoluteFill>
      <Backdrop />
      <Stage ry={-18 + Math.sin(frame / 14) * 12} rx={10} s={inn * 1.05} top="31%">
        <Slab w={440} h={560} face="linear-gradient(160deg,#24343c,#16222a)" edge={[30, 45, 55]} depth={10}>
          <div style={{ position: "absolute", top: -6, left: 150, width: 140, height: 44, borderRadius: 12, background: O }} />
          {Array.from({ length: items }).map((_, i) => {
            const t0 = 8 + i * 12;
            const p = interpolate(frame, [t0, t0 + 10], [0, 1], clamp);
            const tick = interpolate(frame, [t0 + 6, t0 + 12], [0, 1], clamp);
            return (
              <div key={i} style={{ position: "absolute", left: 50, top: 100 + i * 105, display: "flex", alignItems: "center", gap: 26 }}>
                <svg width={58} height={58}><rect x={4} y={4} width={50} height={50} rx={12} fill="none" stroke="#5f7f8d" strokeWidth={6} />
                  <path d="M16 30 L26 40 L44 18" stroke={O} strokeWidth={8} fill="none" strokeLinecap="round" strokeDasharray={50} strokeDashoffset={50 * (1 - tick)} /></svg>
                <div style={{ width: 240 * p, height: 20, borderRadius: 10, background: "#7d9aa6" }} />
              </div>
            );
          })}
          {/* loop arrows: "every day, again and again" */}
          <svg width={120} height={120} viewBox="0 0 120 120" style={{ position: "absolute", right: 20, bottom: 18, transform: `rotate(${frame * 6}deg)` }}>
            <path d="M60 15 A45 45 0 1 1 18 45" stroke={O} strokeWidth={10} fill="none" strokeLinecap="round" />
            <path d="M8 30 L18 50 L36 38" stroke={O} strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" />
          </svg>
        </Slab>
      </Stage>
      <Label text="EVERY DAY" color={O} />
    </AbsoluteFill>
  );
};

// ---------- customer replies: chat bubbles ----------
export const ChatScene: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const bubbles = [{ left: true, w: 330 }, { left: false, w: 260 }, { left: true, w: 380 }];
  return (
    <AbsoluteFill>
      <Backdrop />
      <Stage ry={Math.sin(frame / 12) * 14 - 10} rx={8} top="30%">
        <div style={{ position: "relative", width: 620, height: 520, transformStyle: "preserve-3d" }}>
          {bubbles.map((b, i) => {
            const s = spring({ frame: frame - i * 8, fps, config: { damping: 12 } });
            return (
              <div key={i} style={{ position: "absolute", top: i * 160, left: b.left ? 0 : 620 - b.w, transform: `translateZ(${i * 30}px) scale(${s})`, transformOrigin: b.left ? "left center" : "right center", transformStyle: "preserve-3d" }}>
                <Slab w={b.w} h={120} r={40} face={b.left ? "#22333b" : `linear-gradient(135deg,#FFB35C,${O})`} edge={b.left ? [30, 45, 55] : [200, 90, 15]} depth={6}
                  glow={b.left ? undefined : "0 0 30px rgba(255,140,40,0.6)"}>
                  {[0, 1].map((k) => <div key={k} style={{ position: "absolute", left: 34, top: 34 + k * 32, width: (b.w - 80) * (k ? 0.6 : 1), height: 16, borderRadius: 8, background: b.left ? "#6f8c98" : "rgba(40,15,0,0.55)" }} />)}
                </Slab>
              </div>
            );
          })}
        </div>
      </Stage>
      <Label text="CUSTOMER" color={O} />
    </AbsoluteFill>
  );
};

// ---------- content writing: document with a pen ----------
export const ContentScene: React.FC = () => {
  const frame = useCurrentFrame();
  const inn = useIn();
  const prog = interpolate(frame, [4, 28], [0, 1], clamp);
  return (
    <AbsoluteFill>
      <Backdrop />
      <Stage ry={-16 + Math.sin(frame / 10) * 10} rx={12} s={inn * 1.05} top="31%">
        <div style={{ position: "relative", width: 420, height: 520, transformStyle: "preserve-3d" }}>
          <Slab w={400} h={500} face="linear-gradient(160deg,#24343c,#16222a)" edge={[30, 45, 55]} depth={8}>
            <div style={{ position: "absolute", left: 40, top: 40, width: 320, height: 150, borderRadius: 16, background: "rgba(255,140,40,0.25)" }} />
            {[0, 1, 2, 3].map((k) => <div key={k} style={{ position: "absolute", left: 40, top: 230 + k * 55, height: 18, borderRadius: 9, background: "#7d9aa6", width: 320 * Math.max(0, Math.min(1, prog * 4 - k)) * (k === 3 ? 0.6 : 1) }} />)}
          </Slab>
          <div style={{ position: "absolute", left: 40 + 300 * ((prog * 4) % 1), top: 160 + 55 * Math.min(3, Math.floor(prog * 4)), transform: "translateZ(80px) rotate(-35deg)" }}>
            <svg width={70} height={240} viewBox="0 0 70 240" style={{ filter: "drop-shadow(0 0 14px rgba(255,140,40,0.8))" }}>
              <rect x={15} y={0} width={40} height={180} rx={10} fill={O} /><path d="M15 180 L35 235 L55 180 Z" fill="#FFD3A0" />
            </svg>
          </div>
        </div>
      </Stage>
      <Label text="CONTENT" color={O} />
    </AbsoluteFill>
  );
};

// ---------- sales check: 3D bar chart ----------
export const ChartScene: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const vals = [0.35, 0.55, 0.45, 0.8, 1];
  return (
    <AbsoluteFill>
      <Backdrop />
      <Stage ry={-28 + Math.sin(frame / 14) * 10} rx={14} top="33%">
        <div style={{ position: "relative", width: 560, height: 460, transformStyle: "preserve-3d" }}>
          {vals.map((v, i) => {
            const g = spring({ frame: frame - i * 3, fps, config: { damping: 14 } });
            const h = 420 * v * g;
            return (
              <div key={i} style={{ position: "absolute", left: i * 112, top: 460 - Math.max(2, h), transformStyle: "preserve-3d" }}>
                <div>
                  <Slab w={80} h={Math.max(2, h)} r={10} face={i === 4 ? `linear-gradient(180deg,#FFC27A,${O})` : "linear-gradient(180deg,#5f7f8d,#2c3f48)"} edge={i === 4 ? [200, 90, 15] : [40, 60, 70]} depth={10} glow={i === 4 ? "0 0 30px rgba(255,140,40,0.7)" : undefined} />
                </div>
              </div>
            );
          })}
        </div>
      </Stage>
      <Label text="SALES" color={O} />
    </AbsoluteFill>
  );
};

// ---------- staff: team of person icons ----------
export const TeamScene: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const xs = [-200, 0, 200];
  return (
    <AbsoluteFill>
      <Backdrop />
      <Stage ry={Math.sin(frame / 12) * 16} rx={8} top="31%">
        <div style={{ position: "relative", width: 560, height: 420, transformStyle: "preserve-3d" }}>
          {xs.map((x, i) => {
            const s = spring({ frame: frame - i * 5, fps, config: { damping: 12 } });
            const center = i === 1;
            return (
              <div key={i} style={{ position: "absolute", left: 200 + x, top: center ? 40 : 100, transform: `translateZ(${center ? 80 : 0}px) scale(${s * (center ? 1.15 : 1)})`, transformStyle: "preserve-3d" }}>
                <Person col={center ? O : "#5f7f8d"} edge={center ? [200, 90, 15] : [40, 60, 70]} />
              </div>
            );
          })}
          {/* task cards flying from leader to team */}
          {[-1, 1].map((d, k) => {
            const p = interpolate(frame, [14 + k * 6, 34 + k * 6], [0, 1], clamp);
            return <div key={k} style={{ position: "absolute", left: 250 + d * 170 * p, top: 120 + 40 * Math.sin(p * Math.PI) * -1, width: 60, height: 44, borderRadius: 8, background: "#FFC27A", opacity: p > 0 && p < 1 ? 1 : 0, transform: "translateZ(140px)", boxShadow: "0 0 18px rgba(255,140,40,0.8)" }} />;
          })}
        </div>
      </Stage>
      <Label text="TEAM" color={O} />
    </AbsoluteFill>
  );
};

// ---------- choose the most time-consuming task ----------
export const SelectTask: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const pick = interpolate(frame, [durationInFrames * 0.45, durationInFrames * 0.6], [0, 1], clamp);
  const hours = ["1h", "4h", "2h"];
  return (
    <AbsoluteFill>
      <Backdrop />
      <Stage rx={14} ry={Math.sin(frame / 14) * 10} top="31%">
        <div style={{ position: "relative", width: 520, height: 500, transformStyle: "preserve-3d" }}>
          {hours.map((h, i) => {
            const s = spring({ frame: frame - i * 4, fps, config: { damping: 13 } });
            const sel = i === 1;
            const z = sel ? 140 * pick : -40 * pick;
            return (
              <div key={i} style={{ position: "absolute", left: 30, top: i * 165, transform: `translateZ(${z}px) scale(${s})`, opacity: sel ? 1 : 1 - 0.6 * pick, transformStyle: "preserve-3d" }}>
                <Slab w={460} h={130} r={26} face={sel && pick > 0.3 ? `linear-gradient(135deg,#FFB35C,${O})` : "#22333b"} edge={sel && pick > 0.3 ? [200, 90, 15] : [30, 45, 55]} depth={7}
                  glow={sel && pick > 0.3 ? "0 0 40px rgba(255,140,40,0.8)" : undefined}>
                  <svg width={70} height={70} viewBox="0 0 70 70" style={{ position: "absolute", left: 30, top: 30 }}>
                    <circle cx={35} cy={35} r={28} fill="none" stroke={sel && pick > 0.3 ? "#2a1200" : "#7d9aa6"} strokeWidth={7} />
                    <path d={`M35 35 L35 15 M35 35 L${35 + 14 * Math.cos(frame / 4)} ${35 + 14 * Math.sin(frame / 4)}`} stroke={sel && pick > 0.3 ? "#2a1200" : "#7d9aa6"} strokeWidth={6} strokeLinecap="round" />
                  </svg>
                  <div style={{ position: "absolute", left: 130, top: 56, width: 180, height: 18, borderRadius: 9, background: sel && pick > 0.3 ? "rgba(40,15,0,0.5)" : "#6f8c98" }} />
                  <div style={{ position: "absolute", right: 34, top: 34, fontFamily: "MontBlack", fontSize: 54, color: sel && pick > 0.3 ? "#2a1200" : "#9fb4bd" }}>{h}</div>
                </Slab>
              </div>
            );
          })}
        </div>
      </Stage>
      <Label text="MOST TIME" color={O} />
    </AbsoluteFill>
  );
};

// ---------- many tools: floating app tiles that get crossed out ----------
export const ToolsScene: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const cross = interpolate(frame, [durationInFrames * 0.55, durationInFrames * 0.75], [0, 1], clamp);
  const tiles = Array.from({ length: 9 });
  return (
    <AbsoluteFill>
      <Backdrop />
      <Stage rx={16} ry={-14 + Math.sin(frame / 10) * 14} top="31%">
        <div style={{ position: "relative", width: 480, height: 480, transformStyle: "preserve-3d", opacity: 1 - 0.45 * cross }}>
          {tiles.map((_, i) => {
            const s = spring({ frame: frame - i * 2, fps, config: { damping: 12 } });
            const x = (i % 3) * 165, y = Math.floor(i / 3) * 165;
            const z = Math.sin(frame / 8 + i) * 30;
            const glyph = ["M20 50 L50 20 L80 50 L50 80Z", "M20 20 H80 V80 H20Z", "M50 15 A35 35 0 1 1 49 15Z"][i % 3];
            return (
              <div key={i} style={{ position: "absolute", left: x, top: y, transform: `translateZ(${z}px) scale(${s})`, transformStyle: "preserve-3d" }}>
                <Slab w={140} h={140} r={32} face="linear-gradient(150deg,#2c3f48,#1a262d)" edge={[30, 45, 55]} depth={6}>
                  <svg width={140} height={140} viewBox="0 0 100 100"><path d={glyph} fill="none" stroke={i === 4 ? O : "#7d9aa6"} strokeWidth={8} strokeLinejoin="round" /></svg>
                </Slab>
              </div>
            );
          })}
        </div>
        <svg width={520} height={520} viewBox="0 0 520 520" style={{ position: "absolute", left: -20, top: -20, transform: "translateZ(160px)", filter: "drop-shadow(0 0 20px rgba(255,80,40,0.9))" }}>
          <path d="M60 60 L460 460 M460 60 L60 460" stroke="#FF4D2E" strokeWidth={34} strokeLinecap="round" strokeDasharray={570} strokeDashoffset={570 * (1 - cross)} />
        </svg>
      </Stage>
      <Label text="TOO MANY TOOLS" color={O} />
    </AbsoluteFill>
  );
};

// ---------- know your problem: target with arrow ----------
export const TargetScene: React.FC = () => {
  const frame = useCurrentFrame();
  const inn = useIn();
  const hit = interpolate(frame, [6, 14], [0, 1], { ...clamp, easing: Easing.in(Easing.quad) });
  const shake = hit >= 1 ? Math.sin(frame * 3) * Math.max(0, 1 - (frame - 14) / 10) * 6 : 0;
  const rings = (c1: string, c2: string) => (
    <svg width={420} height={420} viewBox="0 0 420 420">{[200, 150, 100, 50].map((r, i) => <circle key={r} cx={210} cy={210} r={r} fill={i % 2 ? c2 : c1} />)}</svg>
  );
  return (
    <AbsoluteFill>
      <Backdrop />
      <Stage ry={-25 + inn * 15 + Math.sin(frame / 12) * 8} rx={6} s={inn} top="31%">
        <div style={{ position: "relative", transformStyle: "preserve-3d", transform: `translateX(${shake}px)` }}>
          <Extrude w={420} h={420} depth={12} step={2.5} front={rings(O, "#1d2a31")} side={(i) => rings(sideShade(i, [200, 90, 15]), sideShade(i, [30, 45, 55]))} />
          <div style={{ position: "absolute", left: 200, top: 190, transform: `translateZ(${20 + 600 * (1 - hit)}px) rotateY(-60deg)`, transformOrigin: "left center" }}>
            <svg width={260} height={40} viewBox="0 0 260 40"><rect x={0} y={16} width={220} height={8} fill="#F4F1EA" /><path d="M220 6 L260 20 L220 34 Z" fill="#F4F1EA" /></svg>
          </div>
        </div>
      </Stage>
      <Label text="YOUR PROBLEM" color={O} />
    </AbsoluteFill>
  );
};
