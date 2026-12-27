import React from "react";
import { CheckToQuestion, Warning, GhostDoc, Magnifier, Bulb } from "./broll/truth";
import { Checklist, ChatScene, ContentScene, ChartScene, TeamScene, SelectTask, ToolsScene, TargetScene } from "./broll/business";
import { ExplainScene, AskBackScene, ShopScene, QuestionsScene, AnswerMachine, PartnerScene } from "./broll/dialogue";
import { OnboardScene, BriefScene } from "./broll/people";
import { TypingScene, VoiceScene, OrganizeScene, ScriptScene, WorkflowScene } from "./broll/creator";

// 3D Icon B-roll library: the "scene" names a config can use.
export const SCENES: Record<string, React.FC> = {
  // truth and checking
  check: CheckToQuestion, warning: Warning, ghost: GhostDoc, magnifier: Magnifier, bulb: Bulb,
  // business
  checklist: Checklist, chat: ChatScene, content: ContentScene, chart: ChartScene, team: TeamScene,
  select: SelectTask, tools: ToolsScene, target: TargetScene, shop: ShopScene,
  // talking with AI
  explain: ExplainScene, askback: AskBackScene, questions: QuestionsScene, answermachine: AnswerMachine, partner: PartnerScene,
  // people and process
  onboard: OnboardScene, briefA: () => <BriefScene rows={[0, 1]} />, briefB: () => <BriefScene rows={[2, 3]} />, workflow: WorkflowScene,
  // making content
  typing: TypingScene, voice: VoiceScene, organize: OrganizeScene, script: ScriptScene,
};
