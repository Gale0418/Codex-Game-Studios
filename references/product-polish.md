# Game Product Excellence | 四天王遊戲精修

This is a game-specific extension of existing team-polish, Visual Lab and OVERLORD verification. It does not replace the control plane, approval, six-slot wave model, release gates or Mission Center. If the Mission Center Skill is already available and active, its Product Excellence / Full Capability policy governs task lifecycle and general polish; this file supplies game-domain practice. Otherwise this reference is self-contained; never fetch/install a second Skill or scan another repo just to polish a game.

## Routing and original intent

Opt in only for explicit final product refinement or an authorized redesign, not routine QA or every task. Natural phrases 四天王、極致審美、極致體驗、極致行銷、極致樂趣 and `/product-excellence` select the full or relevant individual pass within the invoked studio. `/polish-visual`, `/polish-ux`, `/polish-value`, `/polish-delight` are semantic shorthand for the same lane. These are not native host commands or new registry entries. Use the registered `/team-polish` route. Original user intent is aesthetic freedom, an elegant sellable product, value worth recommending and interaction worth repeating. Named inspirations are analytical lenses, not actual professional reviewers or endorsements.

Read-only/quoted/negative requests do not permit writes. Scope-changing redesign or monetization needs the existing approval; do not erase core mechanics, assets, accessibility or save compatibility to make a prettier demo. Keep normal team-polish lightweight. Four passes are implementation lenses, not four required agents. Independent reviewers remain separate from implementers.

## Freeze the baseline

Identify target audience, core loop, art direction, build/revision, hardware, supported inputs/displays, accessibility, must-keep behavior, save schema, scope, budget and stop criteria. Launch real build if available; record comparable screenshots/render/audio, input trace, settings, seed, isolated save, success/failure journeys and frame-time evidence. Unknown baseline is not parity. Use existing evidence ledger, no duplicate task database. For major changes compare status quo, strongest candidate and different alternative; keep reversible branches/commits/artifacts. A bold aesthetic redesign may be tried within authorized scope, not mandatory.

## Four cumulative passes (full mode in order)

### 1. Aesthetics | 極致審美

Prompt: 以你的審美重新構思本遊戲，讓畫面、構圖、排版、材質與動態具有一致而獨特的藝術方向。不要只把介面換成通用漸層卡片。請直接實作、渲染、觀察，保留玩法、可讀性、效能與設定。

Vocabulary: art direction; silhouette readability; value grouping; negative space; visual hierarchy; optical alignment; design tokens; focal point; depth cues; motion choreography; diegetic UI. Load only relevant cards in [visual techniques](overlord/visual-techniques.md) and use [Visual Lab](../workflows/visual-lab.md). For 3D, compare silhouette, clay and multi-angle renders when relevant. Inspect actual game camera, motion, HUD, narrow/large supported viewports and real lighting. No claim of beauty based on screenshot existence. Keep contrast, focus and reduced-motion options.

### 2. Experience | 極致體驗

Prompt: 把遊戲改善到敢交給陌生玩家的程度。讓佈局和操作說話，簡潔而功能完整，不必讀長篇教學。保留必要標籤、警告、可及性及前輪美術優點，讓第一次操作、失敗、重試、設定、存檔和退出都合理。直接修改並實際遊玩。

Vocabulary: affordance; signifier; recognition rather than recall; progressive disclosure; cognitive load; natural mapping; time to first value; onboarding; invisible tutorial; input remapping; error recovery. Exercise first launch, core interaction, failure/retry, pause, save/load, settings and exit as applicable in disposable test state. Test keyboard/controller/touch as supported, focus, captions, color-independent cues and accessibility settings. Use [UX review](../workflows/ux-review.md), [empirical verify](../workflows/empirical-verify.md). Familiar icons may still need labels; no blanket text removal. Automated input is not proof a real novice understands the game.

### 3. Desirability | 極致價值

Prompt: 把遊戲改善到敢推薦給朋友的程度。不要靠空洞口號、虛假宣傳或裝飾，讓玩家在第一個可玩片段就感受到真實特色。保留前兩輪優點，實作並操作驗證每項承諾。

Vocabulary: competitive alternatives; player fantasy; positioning; differentiated value; unique selling proposition; feature discoverability; aha moment; first-session hook; honest demo; promise-to-evidence. Identify actual target audience, comparable alternatives when authorized, and the distinctive gameplay outcome. Demonstrate it in the real build (input -> behavior -> outcome), not a fabricated trailer or mock. Check store/demo claims against actual content. No fake reviews, unapproved publication, purchase funnels, telemetry or price changes. Market success and willingness to recommend remain unassessed without user evidence.

### 4. Delight | 極致樂趣

Prompt: 讓核心玩法本身令人願意自願再玩一次。先改善最常做的動作、操控、回饋與節奏；再增加有意義的選擇及探索驚喜，避免單純堆粒子、無聊重複、硬塞遊戲化或操弄式留存。保留前三輪優點，直接實作和測試。

Vocabulary: game feel; input latency; action-feedback loop; anticipation and follow-through; input buffering; coyote time (only applicable genres); meaningful choice; skill ceiling; flow/pacing; risk-reward; discovery loop; systemic interaction; audio feedback; juice. Read matching [game-feel cards](overlord/game-feel.md) and genre guidance only as needed. Test most frequent action, repeated core loop, failure/retry, alternate strategies and reward exploits. If a boring optimal route might invalidate the core loop, run the [Boring Path Red Team](overlord/boring-path-audit.md) through existing adversarial-playtest. Protect intentional speedruns, idle/automation games and accessibility routes; do not punish efficiency without counterevidence. Separate mechanics from effects; use matched on/off ablation, camera/input recordings and frame-time measurements. Use existing [adversarial playtest](../workflows/adversarial-playtest.md), [invariants](../workflows/invariant-check.md), and [performance profile](../workflows/perf-profile.md) when relevant. Preserve mute/reduced motion and stop/exit control. Bots expose problems, not proof of fun. A human playtest is required for claims about actual player enjoyment.

For games explicitly promising long-term variety, optionally inspect [long-horizon replayability](design-mechanics/long-horizon-replayability.md); for pixel art inspect [pixel-perfect audit](design-mechanics/pixel-perfect.md); for risky resource loops use [risk-reward](design-mechanics/risk-reward-gate.md). These are specialized lenses, not mandatory new four-kings passes.

Designer-only proverbs follow [Diegetic Strategy Cues](design-mechanics/diegetic-strategy-design.md). Do not spoil a choice by adding a moral caption, 'correct route', explicit chances or unwanted bank dialog. Verify first-time comprehension of environmental cues separately from displaying the answer; maintain accessibility.

## FULL CAPABILITY | 全能力動員

Exact natural-language trigger: **盡可能把你所有能力都用上**. Apply this overlay to the current task when requested, even outside polish. Do not automatically change the task, enable OVERLORD, increase effort or launch all four passes. No extra permissions or hidden model power.

Inventory relevant available and authorized capabilities before choosing work: existing workspace/canon and lessons; research/skills; actual engine/editor/browser; code/build/test; image/render/video/audio inspection; local deterministic bots/fixtures and replay; profiling; independent subagents; accessibility and recovery checks. For each relevant class record used + actual evidence, not applicable + reason, or unavailable/unauthorized + substitute and unresolved gap. Use cheapest reliable evidence first; CPU runs repeated deterministic tests rather than asking models to simulate each one. Use actual agent capabilities, bounded waves and independent review; serial fallback is not independent. Don't call every tool just to show activity. Do not invent access or remaining quota; respect user caps and platform limits. Never expand to live load, real user saves, purchases, external services, publishing, paid calls or global config without applicable authorization. Offline alternative when external lookup not permitted. Read-only scope remains read-only.

## Acceptance and final handoff

For each selected pass, record actual gap, evidence, alternative, approved change or justified no-change, prior criteria, actual result, regression check, risk and next action. Compare matched build/settings; preserve earlier accepted strengths and hard constraints. Repair or revert a later pass that breaks them. Re-run affected checks after each pass and required checks on final build; no aesthetic score can waive correctness, accessibility, performance or save integrity. No unverified candidate is accepted. Use [empirical protocol](overlord/empirical-protocol.md): PASS/FAIL/BLOCKED/NOT ASSESSED; required unknowns block PASS. Headless FPS is not physical GPU evidence, and recordings are not interaction evidence alone. No fabricated screenshot, audio, playtest or market metric. Stop on criteria met, explicit stop, resource/platform limit, material blocker or no meaningful verified progress; checkpoint, not endless edits.

Use the existing team-polish plan and ordinary handoff fields. After implementation, independent QA reviews actual final artifacts without creator defenses. If Mission Center is active, hand off to its existing applicable local verification/CodeRabbit/Completion Council/Passport; no alternate Done verdict, no task-state writes by reviewers. Do not relaunch creative redesign during required adversarial closeout without authorized scope and refreshed evidence.

## Sources (reviewed 2026-12-21)

Original synthesis from user's prompts, no external prompt pack or code imported. Optional reference reads; community reports are not benchmarks.

- [Apple HIG Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles/) and [Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback): purpose, agency, craft, meaningful accessible feedback.
- [NN/g usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) and [icon usability](https://www.nngroup.com/articles/icon-usability/): recognition, clear labels, error recovery.
- [W3C WCAG 2.2 changes](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/): focus and targets; apply relevant criteria, not a blanket conformance claim.
- [April Dunford positioning](https://www.productmarketingalliance.com/mastering-positioning-for-growth/): alternatives, value and target audience.
- [Deepnight game feel demo v2](https://deepnight.net/games/game-feel/): isolate effects via toggles; inspired matched ablation.
- [OpenAI Goals](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) and [skill evals](https://developers.openai.com/blog/eval-skills): verifiable finish lines and paired evaluation.
- Community: [r/gamedev polish](https://www.reddit.com/r/gamedev/comments/19806vb), [Game Feel != Juice](https://www.reddit.com/r/gamedev/comments/1wamiql/game_feel_juice/), [functional to satisfying](https://www.reddit.com/r/gamedev/comments/1j0wgl6): frequent action and control matter; effects can become noise.
- Community: [r/UXDesign ambiguous icons](https://www.reddit.com/r/UXDesign/comments/mwfvkv) and [r/indiehackers demo evidence](https://www.reddit.com/r/indiehackers/comments/1laq4ca): avoid unexplained icons and unsupported product claims.

Evaluate the optional prompts with matched build/model, task, constraints and seeds; compare baseline, selected polish and capability overlay, record actual spend, evidence coverage and human assessments when available. No measured benefit claimed.
