# Sources and interpretation limits — checked 2026-12-24

The [162-entry Idiom Atlas](idiom-atlas.md) is a **curated game-design translation**, not a full dictionary and not 162 individually dictionary-verified definitions. Sources below ground selected idiom senses and domain design guidance, not empirical proof that any proposed mechanics work. The field `lexical_evidence.status` in [structured catalog](idiom-atlas.json) distinguishes individually checked official entries from unverified creative candidates. 「富貴險中求」 is treated as a common saying rather than a canonical four-character idiom. Chinese idiom entries and game examples use independent short original paraphrases; no dictionary content was reproduced verbatim at length.

## Lexical sources

- [教育部《成語典》](https://dict.idioms.moe.edu.tw/) — official lookup and source authority. Individually checked at corresponding [catalog](idiom-atlas.json) URLs:
- [塞翁失馬](https://dict.idioms.moe.edu.tw/idiomView.jsp?ID=534), [螳螂捕蟬](https://dict.idioms.moe.edu.tw/idiomView.jsp?ID=1096), [破釜沉舟](https://dict.idioms.moe.edu.tw/idiomView.jsp?ID=-5598), [背水一戰](https://dict.idioms.moe.edu.tw/idiomView.jsp?ID=1587).
- [以逸待勞](https://dict.idioms.moe.edu.tw/idiomView.jsp?ID=972), [鷸蚌相爭](https://dict.idioms.moe.edu.tw/idiomView.jsp?ID=1471), [欲速則不達](https://dict.idioms.moe.edu.tw/idiomView.jsp?ID=13016), [聚沙成塔](https://dict.idioms.moe.edu.tw/idiomView.jsp?ID=933).
- [殺雞取卵](https://dict.idioms.moe.edu.tw/idiomView.jsp?ID=333), [竭澤而漁](https://dict.idioms.moe.edu.tw/idiomView.jsp?ID=10), [守株待兔](https://dict.idioms.moe.edu.tw/idiomView.jsp?ID=39), [刻舟求劍](https://dict.idioms.moe.edu.tw/idiomView.jsp?ID=-43).

## Practitioner design sources

- [Sid Meier on games as interesting decisions (GDC 2012)](https://www.gamedeveloper.com/design/gdc-2012-sid-meier-on-how-to-see-games-as-sets-of-interesting-decisions): risk/reward choices need understandable trade-offs, not just more numbers.
- [The Importance of Risk in Basic Game Design](https://www.gamedeveloper.com/design/the-importance-of-risk-in-basic-game-design): player control of risk via skill.
- [A better carrot, a better stick: On risks and player behaviorism](https://www.gamedeveloper.com/design/a-better-carrot-a-better-stick-on-risks-and-player-behaviorism): high-risk reward should match perceived cost; emotional value matters.
- [Emotions and Mechanics: Lessons about Daring](https://www.gamedeveloper.com/design/emotions-and-mechanics-2-lessons-about-daring): risky rewards do not attract every player, heavy failure cost can deter cautious players.
- [Balancing Randomness with Player Choice](https://www.gamedeveloper.com/design/balancing-randomness-with-player-choice): risk is more meaningful with choice and controllable uncertainty.
- [Enemy Attacks and Telegraphing](https://www.gamedeveloper.com/design/enemy-attacks-and-telegraphing) and [Designing for Difficulty: Readability in ARPGs](https://www.gamedeveloper.com/game-platforms/designing-for-difficulty-readability-in-arpgs): readable wind-up and reactive windows matter to fairness.
- [Soren Johnson, Water Finds a Crack](https://www.designer-notes.com/?p=369): dominant optimal-but-boring strategies can displace intended play; do not punish valid mastery.

## Existing studio provenance and safety

- [Mining chip](../genres/upstream/chipsets/mining.md), [Rhythm chip](../genres/upstream/chipsets/rhythm.md), [Platformer chip](../genres/upstream/chipsets/platformer.md), [Action roguelite](../genres/upstream/chipsets/action-roguelite.md) and [upstream limitations](../genres/README.md): inherited knowledge is context only, not audited game behavior.
- [Visual Lab](../../workflows/visual-lab.md) and [Empirical Protocol](../overlord/empirical-protocol.md): game evidence still needs engine/browser runs and independent examination.
- [Boring Path Red Team](../overlord/boring-path-audit.md) (current pending PR): protect legitimate mastery/idle/accessibility choices and distinguish exploit from design preference.

No external game design prompt pack, proprietary code or artwork was imported. No actual game or benchmark was run when this document was authored.

## Designer-only diegetic strategy correction (2026-12-26)

- [Hidden Proverb Design](diegetic-strategy-design.md) is the authoring boundary: words, strategy calculations and classifications must not become automatic player-facing hints; players infer the options through environmental cues and actual route behavior.
- [Game Developer: Level Design Tricks of the Trade](https://www.gamedeveloper.com/design/level-design-tricks-of-the-trade) on implicit guidance; [Ten Principles of Good Level Design](https://www.gamedeveloper.com/design/ten-principles-of-good-level-design-part-1-) on implicit and emergent storytelling; [UCLA: Visually Directing the Player](https://games.ucla.edu/wp-content/uploads/2011/05/Nuernberger-Visually-Directing-the-Player.pdf) on visual direction without giving the answer.
- [BoardGameGeek Push Your Luck](https://boardgamegeek.com/boardgamemechanic/2661/press-your-luck) on voluntary risk versus securing gains. No copying of television game rules.

## World proverbs and conditional choice design

- [World Proverb Atlas](world-proverbs.md) contains 38 curated language examples; 25 phrase-and-sense entries have directly checked URLs and 13 remain candidate_unverified. [Provenance](global-provenance.md) distinguishes a documented language of use from unproven exclusive historical origin. 162 Chinese entries remain independently indexed via [shared taxonomy](global-strategy-index.json).
- [Bank-or-Push example](bank-or-push.md) and [BoardGameGeek Push Your Luck](https://boardgamegeek.com/boardgamemechanic/2661/press-your-luck): a player may rationally *risk at one stage* and *bank at another*. These are state-dependent complementary strategies, not forced rhetorical opposites or proof of a universal optimal threshold.
