import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig, interpolate, Easing, staticFile } from "remotion";
import { Video } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { Cutaway, LabelContext } from "./broll/kit";
import { FollowClick } from "./FollowClick";
import { SCENES } from "./scenes";

loadFont({ family: "MyBlack", url: staticFile("burmese.woff2"), weight: "900" });
loadFont({ family: "MontBlack", url: staticFile("latin.woff2"), weight: "900" });
const FONT = "MontBlack, MyBlack";
const ORANGE = "#FF8A1F";

// work/plan.json, all times in seconds
type Card = { start: number; end: number; words: { t: string; s: number; key: boolean }[] };
type Zoom = { breathe?: number; breathe_period?: number; punch?: number; ease_in?: number; ease_out?: number; lead?: number; hook?: number; hook_time?: number; anchor?: [number, number] };
export type Plan = {
  fps: number; duration: number; zoom: Zoom;
  punches: { start: number; end: number }[];
  burns: number[];
  broll: { scene: string; label?: string | null; start: number; end: number }[];
  follow: { start: number; end: number } | null;
  cards: Card[];
};

const ease = Easing.bezier(0.22, 1, 0.36, 1);

// ---------- Breathing Zoom: slow continuous push + eased punch-ins that also ease back out. No jumps. ----------
const smooth = Easing.inOut(Easing.cubic);
const scaleAt = (t: number, punches: Plan["punches"], z: Zoom) => {
  const { breathe = 0.06, breathe_period = 12, punch = 0.1, ease_in = 0.8, ease_out = 1, lead = 0.25, hook = 0.22, hook_time = 1.4 } = z;
  const base = 1 + (breathe / 2) * (1 - Math.cos((2 * Math.PI * t) / breathe_period));
  const open = interpolate(t, [0, hook_time], [hook, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: smooth });
  let p = 0;
  for (const h of punches) {
    const a = h.start - lead, b = a + ease_in, c = Math.max(h.end, b + 0.3), d = c + ease_out;
    if (t <= a || t >= d) continue;
    p = Math.max(p, t < b ? interpolate(t, [a, b], [0, 1], { easing: smooth }) : t < c ? 1 : interpolate(t, [c, d], [1, 0], { easing: smooth }));
  }
  return base + punch * p + open;
};

const Head: React.FC<{ plan: Plan }> = ({ plan }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const [ax, ay] = plan.zoom.anchor ?? [0.5, 0.25];
  return (
    <AbsoluteFill style={{ transform: `scale(${scaleAt(frame / fps, plan.punches, plan.zoom)})`, transformOrigin: `${ax * 100}% ${ay * 100}%` }}>
      <Video src={staticFile("source.mp4")} objectFit="cover" style={{ width: "100%", height: "100%",
        filter: "contrast(1.12) saturate(0.88) brightness(0.96) sepia(0.12) hue-rotate(-6deg)" }} />
    </AbsoluteFill>
  );
};

// ---------- Teal Orange Grade ----------
const Grade: React.FC = () => (
  <>
    {/* teal shadows / warm highs */}
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,60,70,0.18), rgba(0,0,0,0) 45%, rgba(0,40,50,0.22))", mixBlendMode: "multiply" }} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 30%, rgba(255,150,60,0.10), transparent 55%)", mixBlendMode: "screen" }} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 40%, transparent 50%, rgba(0,0,0,0.65) 100%)" }} />
  </>
);

// ---------- Orange Shine Keywords: white lead line, big italic orange keyword that shines in on its word, white tail line ----------
const Keywords: React.FC<{ card: Card }> = ({ card }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const ms = (card.start + frame / fps) * 1000;
  const words = card.words.map((w) => ({ ...w, startMs: w.s * 1000 }));
  const outP = interpolate(frame, [durationInFrames - 8, durationInFrames], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const keyIdx = words.findIndex((w) => w.key);
  const lead = keyIdx < 0 ? words : words.slice(0, keyIdx);
  const key = keyIdx < 0 ? undefined : words[keyIdx];
  const tail = keyIdx < 0 ? [] : words.slice(keyIdx + 1);
  const leadP = (w: { startMs: number }) => interpolate(ms, [w.startMs, w.startMs + 320], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease });
  // keyword shine
  const chars = key ? Array.from(key.t) : [];
  const perChar = Math.min(80, 700 / Math.max(1, chars.length)); // sweep takes at most 700 ms
  const glowPulse = key ? interpolate(ms, [key.startMs, key.startMs + chars.length * perChar, key.startMs + chars.length * perChar + 400], [0.4, 1.4, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 0;
  const reveal = key ? interpolate(ms, [key.startMs, key.startMs + chars.length * perChar], [0, 112], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.quad) }) : 112;
  const allIn = key ? ms > key.startMs + chars.length * perChar : true;
  return (
    <AbsoluteFill style={{ alignItems: "center", top: "50%", opacity: 1 - outP, filter: `blur(${outP * 12}px)` }}>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", lineHeight: 1.45 }}>
        {lead.length > 0 && (
          <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: key ? 60 : 76, color: "#F4F1EA", maxWidth: 900, textAlign: "center",
            textShadow: "0 4px 16px rgba(0,0,0,0.7)", marginBottom: key ? -6 : 0, zIndex: 1 }}>
            {lead.map((w, i) => {
              const p = leadP(w);
              return <span key={i} style={{ display: "inline-block", whiteSpace: "pre", opacity: 0.25 + 0.75 * p, filter: `blur(${(1 - p) * 9}px)`, color: p < 1 ? "#9a9a9a" : "#F4F1EA" }}>{w.t}</span>;
            })}
            {!key && <span style={{ color: ORANGE }}>.</span>}
          </div>
        )}
        {key && (
          <div style={{ position: "relative", fontFamily: FONT, fontWeight: 900, fontSize: Math.max(80, Math.min(118, Math.floor(1500 / Math.max(1, chars.length)))), whiteSpace: "pre",
            transform: "skewX(-10deg)", padding: "0 30px", maxWidth: 1040,
            WebkitMaskImage: `linear-gradient(90deg, #000 ${reveal - 12}%, transparent ${reveal + 6}%)`,
            maskImage: `linear-gradient(90deg, #000 ${reveal - 12}%, transparent ${reveal + 6}%)`,
            filter: `drop-shadow(0 3px 4px rgba(0,0,0,0.55)) drop-shadow(0 0 ${6 * glowPulse}px rgba(255,140,40,0.85)) drop-shadow(0 0 ${22 * glowPulse}px rgba(255,90,0,0.45))` }}>
            <span style={{ background: "linear-gradient(180deg, #FFC27A 0%, #FF8A1F 45%, #FF5A0A 100%)",
              WebkitBackgroundClip: "text", backgroundClip: "text", color: "transparent", display: "inline-block", padding: "0.12em 0.05em 0.3em" }}>
              {key.t}
            </span>
            {allIn && tail.length === 0 && <span style={{ color: ORANGE }}>.</span>}
          </div>
        )}
        {tail.length > 0 && (
          <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 56, color: "#F4F1EA", maxWidth: 900, textAlign: "center", marginTop: -10,
            textShadow: "0 4px 16px rgba(0,0,0,0.7)" }}>
            {tail.map((w, i) => {
              const p = leadP(w);
              return <span key={i} style={{ display: "inline-block", whiteSpace: "pre", opacity: p, filter: `blur(${(1 - p) * 9}px)`, transform: `translateY(${(1 - p) * 14}px)` }}>{w.t}</span>;
            })}
            {ms > tail[tail.length - 1].startMs + 300 && <span style={{ color: ORANGE }}>.</span>}
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};

// ---------- Orange Burn: full-frame orange flash at a topic turn ----------
const Burn: React.FC = () => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [0, 4, 14], [0, 0.8, 0], { extrapolateRight: "clamp" });
  return <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 40%, #FFB25C 0%, #FF6A00 55%, #E0420A 100%)", opacity: o, mixBlendMode: "screen", backdropFilter: `blur(${o * 14}px)` }} />;
};

export const OrangeShine: React.FC<Plan> = (plan) => {
  const { fps } = useVideoConfig();
  const f = (s: number) => Math.round(s * fps);
  const span = (b: { start: number; end: number }) => ({ from: f(b.start), durationInFrames: Math.max(1, f(b.end) - f(b.start)) });
  return (
    <AbsoluteFill style={{ backgroundColor: "black" }}>
      <Head plan={plan} />
      {plan.broll.map((b, i, all) => {
        const Scene = SCENES[b.scene];
        if (!Scene) throw new Error(`Unknown b-roll scene "${b.scene}". Use one of: ${Object.keys(SCENES).join(", ")}`);
        // back-to-back scenes join without a gap
        const fin = !(i > 0 && all[i - 1].end === b.start);
        const fout = !(i + 1 < all.length && all[i + 1].start === b.end);
        return (
          <Sequence key={"b" + i} {...span(b)} layout="none">
            <LabelContext.Provider value={b.label ?? undefined}><Cutaway fin={fin} fout={fout}><Scene /></Cutaway></LabelContext.Provider>
          </Sequence>
        );
      })}
      {plan.follow && <Sequence {...span(plan.follow)} layout="none"><FollowClick /></Sequence>}
      <Grade />
      {plan.cards.map((c, i) => <Sequence key={"c" + i} {...span(c)} layout="none"><Keywords card={c} /></Sequence>)}
      {plan.burns.map((t, i) => <Sequence key={"h" + i} from={f(t)} durationInFrames={14} layout="none"><Burn /></Sequence>)}
    </AbsoluteFill>
  );
};
