import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, spring, Easing } from "remotion";
import { Extrude, Stage, Backdrop, sideShade, Label, Slab, Person, O, clamp } from "./kit";

const Chip: React.FC<{ glow?: number }> = ({ glow = 1 }) => (
  <Slab w={200} h={200} r={40} face={`linear-gradient(135deg,#FFB35C,${O})`} edge={[200, 90, 15]} depth={12} glow={`0 0 ${50 * glow}px rgba(255,140,40,0.8)`}>
    <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: "MontBlack", fontSize: 84, color: "#1b0b00" }}>AI</div>
  </Slab>
);
const Bubble: React.FC<{ w: number; text?: string; orange?: boolean; dots?: number }> = ({ w, text, orange, dots }) => (
  <Slab w={w} h={110} r={44} depth={6} face={orange ? `linear-gradient(135deg,#FFB35C,${O})` : "#22333b"} edge={orange ? [200, 90, 15] : [30, 45, 55]} glow={orange ? "0 0 26px rgba(255,140,40,0.6)" : undefined}>
    <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", gap: 14, fontFamily: "MontBlack", fontSize: 58, color: orange ? "#1b0b00" : "#cfe0e6" }}>
      {text}{dots !== undefined && [0, 1, 2].map((k) => <span key={k} style={{ width: 18, height: 18, borderRadius: 9, background: "#9fb4bd", opacity: 0.3 + 0.7 * Math.abs(Math.sin(dots / 5 - k)) }} />)}
    </div>
  </Slab>
);

// You tell the AI what you are doing first
export const ExplainScene: React.FC = () => {
  const frame = useCurrentFrame(); const { fps } = useVideoConfig();
  const a = spring({ frame, fps, config: { damping: 13 } });
  const b = spring({ frame: frame - 10, fps, config: { damping: 13 } });
  const fly = interpolate(frame, [14, 34], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  return (
    <AbsoluteFill><Backdrop />
      <Stage ry={Math.sin(frame / 16) * 12} rx={8} top="31%">
        <div style={{ position: "relative", width: 640, height: 440, transformStyle: "preserve-3d" }}>
          <div style={{ position: "absolute", left: 0, top: 150, transform: `scale(${a})`, transformStyle: "preserve-3d" }}><Person col="#5f7f8d" edge={[40, 60, 70]} /></div>
          <div style={{ position: "absolute", left: 440, top: 160, transform: `scale(${b}) translateZ(20px)`, transformStyle: "preserve-3d" }}><Chip glow={fly} /></div>
          <div style={{ position: "absolute", left: 40 + 300 * fly, top: 20 + 40 * Math.sin(fly * Math.PI) * -1, transform: `translateZ(${80}px) scale(${a})`, transformStyle: "preserve-3d" }}>
            <Bubble w={300} dots={frame} />
          </div>
        </div>
      </Stage>
      <Label text="CONTEXT FIRST" color={O} />
    </AbsoluteFill>
  );
};

// AI asks you questions back
export const AskBackScene: React.FC = () => {
  const frame = useCurrentFrame(); const { fps } = useVideoConfig();
  const c = spring({ frame, fps, config: { damping: 12 } });
  return (
    <AbsoluteFill><Backdrop />
      <Stage ry={-12 + Math.sin(frame / 14) * 12} rx={10} top="31%">
        <div style={{ position: "relative", width: 640, height: 480, transformStyle: "preserve-3d" }}>
          <div style={{ position: "absolute", left: 30, top: 140, transform: `scale(${c})`, transformStyle: "preserve-3d" }}><Chip /></div>
          {[0, 1, 2].map((i) => {
            const s = spring({ frame: frame - 8 - i * 9, fps, config: { damping: 11 } });
            return <div key={i} style={{ position: "absolute", left: 290 + (i % 2) * 70, top: 20 + i * 150, transform: `translateZ(${40 + i * 30}px) scale(${s})`, transformOrigin: "left center", transformStyle: "preserve-3d" }}>
              <Bubble w={240} text="?" orange={i === 1} />
            </div>;
          })}
        </div>
      </Stage>
      <Label text="ASK ME BACK" color={O} />
    </AbsoluteFill>
  );
};

// Your shop + marketing plan
export const ShopScene: React.FC = () => {
  const frame = useCurrentFrame(); const { fps } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 13 } });
  const plan = spring({ frame: frame - 12, fps, config: { damping: 12 } });
  const awning = (c1: string, c2: string) => (
    <svg width={460} height={110} viewBox="0 0 460 110">{Array.from({ length: 6 }).map((_, i) => <path key={i} d={`M${i * 76.6} 0 H${(i + 1) * 76.6} V70 A38.3 38.3 0 0 1 ${i * 76.6} 70 Z`} fill={i % 2 ? c2 : c1} />)}</svg>
  );
  return (
    <AbsoluteFill><Backdrop />
      <Stage ry={-22 + Math.sin(frame / 15) * 10} rx={8} s={s * 0.9} top="34%">
        <div style={{ position: "relative", width: 460, height: 460, transformStyle: "preserve-3d" }}>
          <div style={{ position: "absolute", top: 90 }}><Slab w={460} h={340} r={18} face="linear-gradient(160deg,#24343c,#16222a)" edge={[30, 45, 55]} depth={14}>
            <div style={{ position: "absolute", left: 40, top: 120, width: 170, height: 220, borderRadius: "12px 12px 0 0", background: "#3a5260" }} />
            <div style={{ position: "absolute", left: 250, top: 120, width: 170, height: 120, borderRadius: 12, background: "rgba(255,170,90,0.35)" }} />
          </Slab></div>
          <div style={{ position: "absolute", top: 40, transform: "translateZ(30px)" }}><Extrude w={460} h={110} depth={6} step={3} front={awning(O, "#F4F1EA")} side={(i) => awning(sideShade(i, [200, 90, 15]), sideShade(i, [150, 150, 150]))} /></div>
          {/* marketing plan doc rising */}
          <div style={{ position: "absolute", left: 300, top: -10 - 30 * plan, transform: `translateZ(120px) rotate(8deg) scale(${plan})`, transformStyle: "preserve-3d" }}>
            <Slab w={200} h={250} r={16} face={`linear-gradient(160deg,#FFC27A,${O})`} edge={[200, 90, 15]} depth={6} glow="0 0 30px rgba(255,140,40,0.7)">
              <svg width={200} height={250} viewBox="0 0 200 250"><path d="M30 190 L80 140 L115 165 L170 90" stroke="#1b0b00" strokeWidth={12} fill="none" strokeLinecap="round" strokeLinejoin="round" />
                {[40, 70].map((y) => <rect key={y} x={30} y={y - 10} width={y === 40 ? 140 : 90} height={14} rx={7} fill="rgba(40,15,0,0.55)" />)}</svg>
            </Slab>
          </div>
        </div>
      </Stage>
      <Label text="MARKETING PLAN" color={O} />
    </AbsoluteFill>
  );
};

// Questions about your business
export const QuestionsScene: React.FC = () => {
  const frame = useCurrentFrame(); const { fps } = useVideoConfig();
  const qs = ["Q1", "Q2", "Q3"];
  return (
    <AbsoluteFill><Backdrop />
      <Stage rx={14} ry={Math.sin(frame / 16) * 10} top="31%">
        <div style={{ position: "relative", width: 520, height: 500, transformStyle: "preserve-3d" }}>
          {qs.map((q, i) => {
            const s = spring({ frame: frame - i * 10, fps, config: { damping: 13 } });
            return <div key={i} style={{ position: "absolute", left: 30, top: i * 165, transform: `translateZ(${(2 - i) * 20}px) translateX(${(1 - s) * 200}px)`, opacity: s, transformStyle: "preserve-3d" }}>
              <Slab w={460} h={130} r={26} face={i === qs.length - 1 && frame > 30 ? `linear-gradient(135deg,#FFB35C,${O})` : "#22333b"} edge={[30, 45, 55]} depth={7}>
                <div style={{ position: "absolute", left: 30, top: 30, fontFamily: "MontBlack", fontSize: 58, color: O }}>{q}</div>
                <div style={{ position: "absolute", left: 140, top: 46, width: 200, height: 18, borderRadius: 9, background: "#6f8c98" }} />
                <div style={{ position: "absolute", right: 34, top: 22, fontFamily: "MontBlack", fontSize: 72, color: "#F4F1EA" }}>?</div>
              </Slab>
            </div>;
          })}
        </div>
      </Stage>
      <Label text="QUESTIONS FIRST" color={O} />
    </AbsoluteFill>
  );
};

// AI as just an answer machine -> crossed out
export const AnswerMachine: React.FC = () => {
  const frame = useCurrentFrame(); const { fps, durationInFrames } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 13 } });
  const cross = interpolate(frame, [durationInFrames * 0.5, durationInFrames * 0.72], [0, 1], clamp);
  const pop = interpolate(frame % 18, [0, 9, 18], [0, 1, 0]);
  return (
    <AbsoluteFill><Backdrop />
      <Stage ry={-20 + Math.sin(frame / 12) * 12} rx={8} s={s} top="31%">
        <div style={{ position: "relative", width: 380, height: 460, transformStyle: "preserve-3d", opacity: 1 - 0.4 * cross }}>
          <Slab w={380} h={460} r={30} face="linear-gradient(160deg,#2c3f48,#1a262d)" edge={[30, 45, 55]} depth={16}>
            <div style={{ position: "absolute", left: 50, top: 50, width: 280, height: 160, borderRadius: 18, background: "#0f171b", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: "MontBlack", fontSize: 60, color: O }}>ANSWER</div>
            <div style={{ position: "absolute", left: 120, top: 300, width: 140, height: 40, borderRadius: 12, background: "#0f171b" }} />
          </Slab>
          <div style={{ position: "absolute", left: 140, top: 300 + 80 * pop, width: 100, height: 70, borderRadius: 10, background: "#F4F1EA", transform: "translateZ(30px)", opacity: 1 - pop * 0.3 }} />
        </div>
        <svg width={460} height={520} viewBox="0 0 460 520" style={{ position: "absolute", left: -40, top: -30, transform: "translateZ(160px)", filter: "drop-shadow(0 0 20px rgba(255,80,40,0.9))" }}>
          <path d="M50 50 L410 470 M410 50 L50 470" stroke="#FF4D2E" strokeWidth={34} strokeLinecap="round" strokeDasharray={560} strokeDashoffset={560 * (1 - cross)} />
        </svg>
      </Stage>
      <Label text="NOT JUST A TOOL" color={O} />
    </AbsoluteFill>
  );
};

// You + AI thinking together
export const PartnerScene: React.FC = () => {
  const frame = useCurrentFrame(); const { fps } = useVideoConfig();
  const a = spring({ frame, fps, config: { damping: 13 } });
  const link = interpolate(frame, [10, 26], [0, 1], clamp);
  const pulse = 0.6 + 0.4 * Math.abs(Math.sin(frame / 8));
  return (
    <AbsoluteFill><Backdrop tint={`rgba(255,150,60,${0.2 + 0.15 * link})`} />
      <Stage ry={Math.sin(frame / 15) * 14} rx={8} top="31%">
        <div style={{ position: "relative", width: 680, height: 460, transformStyle: "preserve-3d" }}>
          <div style={{ position: "absolute", left: 0, top: 170, transform: `scale(${a})`, transformStyle: "preserve-3d" }}><Person col="#5f7f8d" edge={[40, 60, 70]} /></div>
          <div style={{ position: "absolute", left: 480, top: 190, transform: `scale(${a})`, transformStyle: "preserve-3d" }}><Chip /></div>
          <svg width={680} height={460} viewBox="0 0 680 460" style={{ position: "absolute", inset: 0, transform: "translateZ(40px)" }}>
            <path d="M120 230 Q340 -10 570 240" stroke={O} strokeWidth={10} fill="none" strokeLinecap="round" strokeDasharray="20 16" strokeDashoffset={-frame * 3} opacity={link} />
          </svg>
          <div style={{ position: "absolute", left: 290, top: 40, transform: `translateZ(100px) scale(${link})`, filter: `drop-shadow(0 0 ${30 * pulse}px rgba(255,170,60,0.9))` }}>
            <svg width={110} height={150} viewBox="0 0 300 440"><path d="M150 20 C70 20 25 80 25 150 C25 210 70 245 92 290 H208 C230 245 275 210 275 150 C275 80 230 20 150 20 Z" fill="#FFD08A" /><rect x={95} y={300} width={110} height={30} rx={10} fill="#8a9aa3" /><rect x={110} y={340} width={80} height={30} rx={10} fill="#8a9aa3" /></svg>
          </div>
        </div>
      </Stage>
      <Label text="THINKING PARTNER" color={O} />
    </AbsoluteFill>
  );
};
