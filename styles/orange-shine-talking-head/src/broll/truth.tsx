import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, spring, Easing } from "remotion";
import { Extrude, Stage, Backdrop, sideShade, Label, clamp } from "./kit";

// ---------- 1. check mark that turns into a question mark ----------
const CHECK = "M60 210 L160 310 L350 100";
export const CheckToQuestion: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const inn = spring({ frame, fps, config: { damping: 13 } });
  const flipAt = Math.round(durationInFrames * 0.48);
  const flip = interpolate(frame, [flipAt, flipAt + 8], [0, 180], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.cubic) });
  const showQ = flip > 90;
  const glitch = frame > flipAt - 6 && frame < flipAt ? Math.sin(frame * 7) * 14 : 0;
  const ry = -25 + inn * 25 + flip + Math.sin(frame / 12) * 10;
  const strokeCol = showQ ? "#FF4D2E" : "#FF8A1F";
  const svg = (col: string, glow = false) => showQ ? (
    <svg width={400} height={400} viewBox="0 0 400 400" style={{ transform: "scaleX(-1)", filter: glow ? "drop-shadow(0 0 18px rgba(255,80,40,0.9))" : undefined }}>
      <text x="200" y="330" textAnchor="middle" fontSize="380" fontWeight="900" fontFamily="MontBlack" fill={col}>?</text>
    </svg>
  ) : (
    <svg width={400} height={400} viewBox="0 0 400 400" style={{ filter: glow ? "drop-shadow(0 0 18px rgba(255,140,40,0.9))" : undefined }}>
      <path d={CHECK} stroke={col} strokeWidth={64} strokeLinecap="round" strokeLinejoin="round" fill="none" />
    </svg>
  );
  return (
    <AbsoluteFill>
      <Backdrop tint={showQ ? "rgba(255,60,30,0.25)" : undefined} />
      <Stage ry={ry} rx={8} s={inn * 1.25} top="31%">
        <div style={{ transform: `translateX(${glitch}px)`, transformStyle: "preserve-3d" }}>
          <Extrude w={400} h={400} front={svg(showQ ? "#FF6A4A" : "#FFB35C", true)} side={(i) => svg(sideShade(i, showQ ? [210, 50, 30] : [210, 95, 15]))} />
        </div>
      </Stage>
      <Label text={showQ ? "100% ?" : "100%"} color={strokeCol} />
    </AbsoluteFill>
  );
};

// ---------- 2. warning triangle ----------
export const Warning: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inn = spring({ frame, fps, config: { damping: 11 } });
  const pulse = 0.6 + 0.4 * Math.abs(Math.sin(frame / 5));
  const svg = (col: string, ex: string, glow = false) => (
    <svg width={420} height={380} viewBox="0 0 420 380" style={{ filter: glow ? `drop-shadow(0 0 ${22 * pulse}px rgba(255,90,30,0.95))` : undefined }}>
      <path d="M210 20 L400 355 L20 355 Z" fill={col} stroke={col} strokeWidth={30} strokeLinejoin="round" />
      <rect x="190" y="120" width="40" height="140" rx="16" fill={ex} />
      <circle cx="210" cy="305" r="24" fill={ex} />
    </svg>
  );
  return (
    <AbsoluteFill>
      <Backdrop tint="rgba(255,70,20,0.3)" />
      <Stage ry={-30 + inn * 30 + Math.sin(frame / 9) * 18} rx={10} s={inn * 1.2} top="31%">
        <Extrude w={420} h={380} front={svg("#FF7A1F", "#1a0c05", true)} side={(i) => svg(sideShade(i, [200, 70, 10]), sideShade(i, [200, 70, 10]))} />
      </Stage>
      <Label text="ERROR" color="#FF5A2A" />
    </AbsoluteFill>
  );
};

// ---------- 3. ghost document (made-up facts) ----------
const Doc: React.FC<{ col: string; line: string; dashed?: boolean }> = ({ col, line, dashed }) => (
  <svg width={320} height={420} viewBox="0 0 320 420">
    <path d="M20 20 H230 L300 90 V400 H20 Z" fill={dashed ? "rgba(255,150,60,0.08)" : col} stroke={dashed ? "#FFA050" : col}
      strokeWidth={8} strokeDasharray={dashed ? "22 14" : undefined} strokeLinejoin="round" />
    {[140, 190, 240, 290, 340].map((y, i) => <rect key={y} x={60} y={y} width={i % 2 ? 150 : 200} height={18} rx={9} fill={line} />)}
  </svg>
);
export const GhostDoc: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inn = spring({ frame, fps, config: { damping: 14 } });
  const flicker = 0.55 + 0.45 * Math.abs(Math.sin(frame * 1.7) * Math.cos(frame * 0.6));
  return (
    <AbsoluteFill>
      <Backdrop />
      <Stage ry={-20 + Math.sin(frame / 14) * 22} rx={12} s={inn * 1.2} top="31%">
        <div style={{ opacity: flicker, transformStyle: "preserve-3d" }}>
          <Extrude w={320} h={420} depth={8} step={4} front={<Doc col="" line="rgba(255,170,90,0.7)" dashed />} side={() => <Doc col="" line="transparent" dashed />} />
        </div>
      </Stage>
      <Label text="FAKE SOURCE" color="#FFA050" />
    </AbsoluteFill>
  );
};

// ---------- 4. magnifier scanning source cards ----------
export const Magnifier: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const inn = spring({ frame, fps, config: { damping: 14 } });
  const scan = interpolate(frame, [6, durationInFrames - 8], [-260, 260], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.sin) });
  const cards = [-260, 0, 260];
  return (
    <AbsoluteFill>
      <Backdrop />
      <Stage rx={18} ry={Math.sin(frame / 16) * 8} s={inn} top="30%">
        <div style={{ position: "relative", width: 900, height: 420, transformStyle: "preserve-3d" }}>
          {cards.map((x, i) => {
            const checked = scan > x + 40;
            return (
              <div key={i} style={{ position: "absolute", left: 450 + x - 120, top: 60, transform: `translateZ(${i === 1 ? 40 : 0}px) rotateY(${-x / 18}deg)`, transformStyle: "preserve-3d" }}>
                <Extrude w={240} h={315} depth={6} step={3} front={
                  <svg width={240} height={315} viewBox="0 0 320 420"><path d="M20 20 H230 L300 90 V400 H20 Z" fill="#20303a" stroke="#4d6a78" strokeWidth={8} strokeLinejoin="round" />
                    {[140, 190, 240].map((y) => <rect key={y} x={60} y={y} width={190} height={18} rx={9} fill="#5f7f8d" />)}
                    <circle cx={160} cy={330} r={42} fill={checked ? (i === 1 ? "#FF4D2E" : "#3CD27A") : "#34474f"} />
                    {checked && (i === 1 ? <path d="M140 310 L180 350 M180 310 L140 350" stroke="#fff" strokeWidth={12} strokeLinecap="round" /> : <path d="M138 330 L154 346 L184 314" stroke="#fff" strokeWidth={12} fill="none" strokeLinecap="round" />)}
                  </svg>} side={(k) => <div style={{ width: "100%", height: "100%", background: sideShade(k, [40, 60, 70]), borderRadius: 10 }} />} />
              </div>
            );
          })}
          {/* magnifier */}
          <div style={{ position: "absolute", left: 450 + scan - 130, top: 20, transform: "translateZ(140px)", transformStyle: "preserve-3d" }}>
            <Extrude w={260} h={360} depth={10} step={3} front={
              <svg width={260} height={360} viewBox="0 0 260 360" style={{ filter: "drop-shadow(0 0 16px rgba(255,140,40,0.8))" }}>
                <circle cx={130} cy={130} r={100} fill="rgba(255,200,140,0.12)" stroke="#FF8A1F" strokeWidth={26} />
                <rect x={115} y={235} width={30} height={115} rx={14} fill="#FF8A1F" />
              </svg>} side={(k) => (
              <svg width={260} height={360} viewBox="0 0 260 360"><circle cx={130} cy={130} r={100} fill="none" stroke={sideShade(k)} strokeWidth={26} /><rect x={115} y={235} width={30} height={115} rx={14} fill={sideShade(k)} /></svg>)} />
          </div>
        </div>
      </Stage>
      <Label text="CHECK THE SOURCE" color="#FF8A1F" />
    </AbsoluteFill>
  );
};

// ---------- 5. lightbulb (your own experience) ----------
export const Bulb: React.FC<{ label?: string }> = ({ label = "EXPERIENCE" }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inn = spring({ frame, fps, config: { damping: 12 } });
  const on = interpolate(frame, [10, 16], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const svg = (col: string, base: string, glow = false) => (
    <svg width={300} height={440} viewBox="0 0 300 440" style={{ filter: glow ? `drop-shadow(0 0 ${40 * on}px rgba(255,170,60,${on}))` : undefined }}>
      <path d="M150 20 C70 20 25 80 25 150 C25 210 70 245 92 290 H208 C230 245 275 210 275 150 C275 80 230 20 150 20 Z" fill={col} />
      <rect x={95} y={300} width={110} height={30} rx={10} fill={base} />
      <rect x={100} y={338} width={100} height={30} rx={10} fill={base} />
      <rect x={118} y={376} width={64} height={34} rx={14} fill={base} />
    </svg>
  );
  const glass = `rgb(${Math.round(90 + 165 * on)},${Math.round(80 + 120 * on)},${Math.round(60 + 20 * on)})`;
  return (
    <AbsoluteFill>
      <Backdrop tint={`rgba(255,160,60,${0.15 + 0.25 * on})`} />
      <Stage ry={-20 + inn * 20 + Math.sin(frame / 11) * 14} rx={6} s={inn * 1.15} top="31%">
        <Extrude w={300} h={440} front={svg(glass, "#8a9aa3", true)} side={(i) => svg(sideShade(i, [180, 120, 40]), sideShade(i, [90, 100, 110]))} />
      </Stage>
      <Label text={label} color="#FFB35C" />
    </AbsoluteFill>
  );
};
