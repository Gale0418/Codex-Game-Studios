# Codex Game Studios

> "It ain't perfect, but it's honest work." (｀・ω・´)ゞ

<p align="center">
  <a href="README.md">🇺🇸 English</a> · <a href="README.zh-TW.md">🇹🇼 繁中</a> · <a href="README.ja.md">🇯🇵 日本語</a>
</p>

これは Codex 向けのゲーム開発スタジオ外枠です。ルーティング、波ごとの実行、監視、クリーンな引き継ぎをまとめています。

## まず読む

- すでにやりたいことが分かっているなら、そのまま AI に依頼してください。
- どのコマンドを使うか分からないなら、Codex に安全な次の流れを判断させてください。
- スタジオの標準フローを使いたいなら、`/start` から始めてください。

## インストール

1. この repo を開く: `https://github.com/Gale0418/Codex-Game-Studios`
2. Codex skill としてインストールする
3. installer がない場合は `~/.codex/skills/codex-game-studios/` に配置する
4. Codex を再起動して skills を再スキャンする
5. 新しいセッションでは `/start` から始める

## 使い方

- `Please use the codex-game-studios skill to review this project.`
- `Use the studio workflow to inspect this game.`
- `Decide whether this task needs parallel agents.`
- `Please let the AI infer the next safe workflow.`

## メモ

- このパックは Claude Game Studio の概念と構造を元に、Codex 用に再整理したものです。
- 迷ったら AI にそのまま依頼して、安全な lane を選ばせてください。
- Fast Entry: 対象 workspace に `AGENTS.md` がある場合だけ先に読み、その後 `SKILL.md` と `references/codex-first.md` を読んで 1 本の workflow に絞って進めます。

## 任意の製品仕上げ

`/team-polish` から [Product Excellence / Full Capability](references/product-polish.md) を利用できます。実際のゲームを検証し、既存の承認・品質ゲートを維持します。

## ライセンス

- MIT License
- 詳細は [LICENSE](LICENSE)

## OVERLORD — 研究開発・実証 QA

`/overlord` は予算と停止条件付きの研究・敵対的テスト用です。個別に `/prototype-arena`、`/visual-lab`、`/empirical-verify`、`/invariant-check`、`/adversarial-playtest`、`/stress-swarm`、`/replay-seed` を利用できます。Skill のルーティング意図であり、ホストのネイティブコマンドを保証するものではありません。[運用モデル](references/overlord/operating-model.md)・[テストプロトコル](references/overlord/empirical-protocol.md) を参照してください。実際のゲーム検証にはプロジェクト用アダプターが必要です。

## 設計者だけのことわざ規則

[環境による戦略的誘導](references/design-mechanics/diegetic-strategy-design.md)は、プレイヤーに格言や最適な選択を説明しません。危険な扉と安全な帰路を使い、重大な不可逆性は以前の世界ルールから学べるようにします。

## 任意のゲームメカニクス設計資料

[162 件の成語・格言の設計アトラス](references/design-mechanics/idiom-atlas.md)（全成語ではなく選集）と[リスク／リワード監査](references/design-mechanics/risk-reward-gate.md)を追加。採掘の操作感、ボスの予兆、公平性、長期プレイ、ピクセル表示も必要時だけ検証します。

## 世界のことわざと相補的な選択

[38 の多言語候補](references/design-mechanics/world-proverbs.md)を既存の 14 分類に統合。出典を確認できた 25 件と未確認 13 件を明示し、冒険した後に報酬を確定させる[Bank-or-Push](references/design-mechanics/bank-or-push.md)を追加。実際の賭博サービスではありません。

## WORLD WALKER — 世界探索

`/world-walker` で世界の生活・空間・因果関係を調査します。[19 種の専門家カード](references/world-walker/README.md)から必要な視点のみを選び、想像と実測を区別します。承認済みの実装・検証は既存のスタジオ工程を使います。
