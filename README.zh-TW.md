# Codex Game Studios 遊戲工作室自動化外掛

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)]()
[![Game Engine](https://img.shields.io/badge/Engine-Godot%20%7C%20Unity%20%7C%20Web-orange.svg)]()

<p align="center">
  <a href="README.md">🇺🇸 English</a> · <a href="README.zh-TW.md">🇹🇼 繁體中文</a> · <a href="README.ja.md">🇯🇵 日本語</a>
</p>

**Codex Game Studios** 是一套專為遊戲開發打造的 AI 工作室工作流框架與 Skill / Plugin。它整合了遊戲企劃、Godot / Unity 引擎開發、美術資材去背導出、音效設計與 CodeReview 稽核流程，協助開發者完成遊戲開發閉環。

---

## 💡 核心特色

- **遊戲工作室角色調度 (Multi-Agent Roster)**：內建企劃 (Planner)、工程 (Developer)、美術/去背 (Artist)、音效 (Audio) 與稽核 (Reviewer) 等角色範本。
- **Godot / Unity 雙引擎適配**：提供 Godot 4.x (GDScript) 與 Unity (C#) 的專案結構範本、自動化測試與資材載入規範。
- **資材與圖資去背工作流**：整合透明 Sprite Sheet 去背導出規範，自動對接邊緣延展 (Extrude & Padding) 與 JSON 座標對應。
- **分波次監工與執行紀律**：自動判定極簡流程或多 Agent 協作模式，避免一次性過度更動專案。

---

## 🏗️ 專案目錄結構

```text
codex-game-studios/
├── .codex-plugin/           # Codex 外掛定義檔
├── SKILL.md                 # 核心技能規範
├── README.md                # 英文說明文件
├── README.zh-TW.md          # 繁體中文說明文件
├── README.ja.md             # 日本語說明文件
├── agents/                  # 工作室 Agent 角色定義
├── commands/                # 快速指令與流程引導
├── examples/                # 範例遊戲架構與資材規範
├── production/              # 導出與構建作業規範
├── templates/               # 遊戲專案範本 (Godot / Unity)
├── workflows/               # 遊戲開發工作流 (企劃/開發/測試/去背)
└── scripts/                 # 自動化安裝與驗證腳本
```

---

## 🚀 快速開始與安裝

### 一鍵安裝 (Windows / macOS / Linux)

```powershell
# PowerShell (Windows / macOS)
pwsh -ExecutionPolicy Bypass -File ./scripts/install.ps1

# Python (跨平台 CLI)
python3 scripts/install.py
```

### 呼叫方式

在 Codex 中直接輸入：

```text
請使用 $codex-game-studios 幫我規劃這個 Godot 遊戲專案的工作室開發流程。
```

---

## 🎨 四天王與全能力動員

啟用 Skill 後，可用 `/team-polish` 或說「四天王／極致產品」，選擇審美、體驗、價值與樂趣累積精修。說「盡可能把你所有能力都用上」可在目前流程盤點適用能力；不額外擴權或自動啟動所有代理。沿用真實遊戲與獨立驗收。詳見[遊戲專用精修協議](references/product-polish.md)。

## 📄 授權條款

本專案採用 [MIT License](LICENSE) 條款開源發布。

## 🐝 OVERLORD 研發與實證 QA

使用 `/overlord` 啟動有預算上限的研發與對抗驗收，或個別使用 `/prototype-arena`（多原型競爭）、`/visual-lab`（實際渲染比較）、`/empirical-verify`（啟動與操作驗收）、`/invariant-check`（不變量）、`/adversarial-playtest`（策略測試）、`/stress-swarm`（本機壓測）、`/replay-seed`（反例重播）。這些是 Skill 路由意圖，不保證 Codex 本身註冊原生斜線指令。日常小修維持輕量，嚴禁偽造證據。詳見[調度規範](references/overlord/operating-model.md)、[測試介面](references/overlord/empirical-protocol.md)。真實遊戲需專案專用 adapter 或瀏覽器／引擎測試；範例不是你的遊戲驗收。

## 🐀 最無聊過關法：退化策略稽核

當玩家可能透過原地等待、重複按鍵、最安全路線或無限刷資源而避開核心玩法時，使用現有 `/adversarial-playtest` 搭配[無聊路線稽核](references/overlord/boring-path-audit.md)。先找玩家的反例及真正可觀察的優勢，再決定要修漏洞、改善其他選項，或保留刻意設計的省力玩法；不要把高效率與無障礙玩法直接視為錯誤。實例見[合成情境](examples/overlord/boring-path-case.md)。

## 技能更新

內建每日版本提醒、正式發布驗證下載、Stable/Beta/Dev、Doctor 與上游比對。更新須明確同意；複雜 Plugin 安裝仍走原安裝器與備份流程。詳見 [維護說明](SKILL-MAINTENANCE.md)。

## 🎭 諺語是設計師的隱藏規則，不是玩家教學

新增[隱性諺語場景設計](references/design-mechanics/diegetic-strategy-design.md)：200 項中外諺語是 **designer-only**。不在 HUD、NPC、任務、成就或提示中直接公布智慧、風險級別、最優答案及隱藏獎勵。玩家只看見剛打完 Boss 後的邪惡發光大門與平靜返程，自主決定是否冒險。可用[一次性傳送門或不重生的原路](examples/design-mechanics/ominous-gate.md)保證真正撤離；若退出永久關閉挑戰，須先用世界規則或環境伏筆暗示，不可暗中坑害玩家。保留無障礙替代訊號。

## 🌍 全球諺語與互補策略

新增[跨語言諺語 38 條](references/design-mechanics/world-proverbs.md)：附語言與原文、核心原理、玩家決策、失敗風險、來源及其他諺語的**有條件互補關係**。與原有中文 162 條透過[全球策略分類](references/design-mechanics/global-strategy-index.json)沿用同一套 14 類，不重新造輪子。目前 25 條語句／一般語義有可查證來源，13 條列為待核對，皆不主張某文化獨有起源。[Bank-or-Push 抉擇](references/design-mechanics/bank-or-push.md)說明「先冒險、後見好就收」可同時正確，如虛構遊戲節目保留 10 萬或冒險衝 100 萬、失敗歸零。不新增真實金錢賭博或強制獎勵。

## 📚 成語機制實驗室與高風險高收益

新增[成語設計機制詞庫](references/design-mechanics/idiom-atlas.md)：**162 項、14 類**，涵蓋富貴險中求、急流勇退、塞翁失馬、破釜沉舟、以逸待勞、合作與因果反轉；包含俗諺與典籍成句，**不是漢語所有成語**。其中 12 項已逐條核對教育部《成語典》，其餘標記待核典，遊戲轉譯均屬設計提案。[Risk–Reward Gate](references/design-mechanics/risk-reward-gate.md)要求危險可預判、有價值回報、失敗可學習、合理撤退與安全選項，避免無意義送死或賭博式誘導。另新增[採礦手感](references/design-mechanics/mining-feel-lab.md)、[巨獸招式](references/design-mechanics/boss-readability.md)、[長期耐玩度](references/design-mechanics/long-horizon-replayability.md)及[像素品質](references/design-mechanics/pixel-perfect.md)稽核，沿用現有工作流程，不強迫所有遊戲採用。

## 🌏 WORLD WALKER 世界漫遊者

使用 `/world-walker`（Skill 路由意圖）進行遊記、世界觀、空間與因果缺口探索。依問題選用 19 張專家提示卡中的適用視角，無須為每張卡啟動子代理。先分離想像、文件、實際觀察與未知，再挑選玩家可感知且成本最低的改善。實作遵循授權並沿用 Visual Lab／OVERLORD 實證驗收。詳見[專家索引](references/world-walker/README.md)、[勘察協議](references/world-walker/field-protocol.md)、[合成範例](examples/world-walker/README.md)。

## 🔭 DISCOVERY PACING 探索驚喜節奏

地圖大卻沒有驚喜、只能反覆撿相同物品，或玩家跑很遠卻沒有新的發現時，使用 WORLD WALKER 的[探索發現節奏稽核](references/world-walker/discovery-pacing.md)與探索節奏設計師。從實際可能路線、交通速度、地標、線索、意外回報及有目的的留白分析，而不是每 40 秒強迫放寶箱；編輯與實證沿用 Team Level、Visual Lab 與既有驗收。未實測不宣稱有趣。
