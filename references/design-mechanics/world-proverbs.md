# WORLD PROVERB MECHANICS ATLAS | 世界諺語遊戲機制

**DESIGNER ONLY / 玩家不可見。** 本表的外語諺語、策略名稱、互補關係與決策階段，只能用來設計機制；不可直接放進玩家 HUD、任務標籤、NPC 教學或關卡結算。玩家應看見環境暗示並自行領悟。參考[隱性策略的場景語言](diegetic-strategy-design.md)。

本次沿用原有 **14 類策略分類**：中國詞庫 162 條、跨語言候選 38 條，合計 200 條**策展素材**，不是字典總數，也不是 200 套必做機制。

**最重要的修正：**「勇敢冒險」與「見好就收」可以在*同一趟探索的不同時點*同時正確，參考 [Bank-or-Push 決策框架](bank-or-push.md)；互補關係不是硬性正／反方，應以條件、風險和玩家自主性決定。

核對來源的候選：25 條；待逐條核對：13 條。已核對的項目只代表有文件支持**原句與一般含義**，未能證明其獨有民族起源；部分使用社群編輯字典，需要更高保真用途時請再查官方詞典或母語者。

表格摘要只為閱讀方便；完整機械欄位在 [JSON](world-proverbs.json)，14 類跨中國／海外策略 ID 在 [統一索引](global-strategy-index.json)。

## 冒險與獎賞

| 語言 | 原文（外語） | 核心原理／玩家決策 | 失敗風險與來源 | 互補策略 |
| --- | --- | --- | --- | --- |
| 義大利語 | Chi non risica non rosica（W001） | 深入有危險的古代能源坑取得獨特研究能力 | 若未見風險線索就失去整趟戰利品；[已核對詞句](https://www.treccani.it/vocabolario/risicare/) | Más vale pájaro en mano que ciento volando（W005） |
| 韓語 | 호랑이 굴에 가야 호랑이 새끼를 잡는다（W002） | 進入巨獸棲息地取得遠端掃描器無法找到的關鍵情報 | 將唯一主線藏在不公平秒殺後；待核對 | Il ne faut pas vendre la peau de l'ours avant de l'avoir tué（W006） |
| 波斯語 | هر که طاووس خواهد جور هندوستان کشد（W003） | 遠征深層礦帶前規畫燃料及運輸 | 遠征成本隱藏造成無解失敗；待核對 | Mtaka cha mvunguni sharti ainame（W004） |
| 斯瓦希里語 | Mtaka cha mvunguni sharti ainame（W004） | 必須改換工具姿勢與路線才能取出古代文物 | 操作門檻只是重複勞動；待核對 | هر که طاووس خواهد جور هندوستان کشد（W003） |

## 撤退與保全

| 語言 | 原文（外語） | 核心原理／玩家決策 | 失敗風險與來源 | 互補策略 |
| --- | --- | --- | --- | --- |
| 西班牙語 | Más vale pájaro en mano que ciento volando（W005） | 已獲戰利品時選撤退結算或再往下一層 | 退出被設計成永遠沒有價值的假選擇；[已核對詞句](https://cvc.cervantes.es/lengua/refranero/Ficha.aspx?Lng=0&Par=59052) | Chi non risica non rosica（W001） |
| 法語 | Il ne faut pas vendre la peau de l'ours avant de l'avoir tué（W006） | 將已入庫資源與預期獎勵分開記帳 | 以預期收入誘導超額支出；待核對 | 호랑이 굴에 가야 호랑이 새끼를 잡는다（W002） |
| 英語 | A stitch in time saves nine（W011） | 小耗損時預防維修可避免後續崩潰 | 修理變成每次必做的例行苦工；[已核對詞句](https://dictionary.cambridge.org/dictionary/english/stitch-in-time-saves-nine) | 호미로 막을 것을 가래로 막는다（W025） |
| 韓語 | 호미로 막을 것을 가래로 막는다（W025） | 早期修復電纜可避免整片地層停電 | 故障升級沒有警訊；待核對 | A stitch in time saves nine（W011） |

## 時機與節奏

| 語言 | 原文（外語） | 核心原理／玩家決策 | 失敗風險與來源 | 互補策略 |
| --- | --- | --- | --- | --- |
| 日語 | 急がば回れ（W007） | 走長但安全的路減少設備損耗 | 長路只是在浪費玩家時間；[已核對詞句](https://kotobank.jp/word/%E6%80%A5%E3%81%B0%E5%9B%9E%E3%82%8C-2006272) | Camarón que se duerme se lo lleva la corriente（W012） |
| 土耳其語 | Acele işe şeytan karışır（W008） | 提高鑽速會增加過熱，玩家選擇控制節奏 | 突如其來的故障沒有前兆；[已核對詞句](https://en.wiktionary.org/wiki/acele_i%C5%9Fe_%C5%9Feytan_kar%C4%B1%C5%9F%C4%B1r) | Strike while the iron is hot（W013） |
| 俄語 | Тише едешь, дальше будешь（W009） | 長距離路線以熱管理換穩定抵達 | 慢速永遠贏導致操作無趣；[已核對詞句](https://en.wiktionary.org/wiki/%D1%82%D0%B8%D1%88%D0%B5_%D0%B5%D0%B4%D0%B5%D1%88%D1%8C%2C_%D0%B4%D0%B0%D0%BB%D1%8C%D1%88%D0%B5_%D0%B1%D1%83%D0%B4%D0%B5%D1%88%D1%8C) | Probieren geht über Studieren（W010） |
| 德語 | Probieren geht über Studieren（W010） | 用小型可逆試驗解開未知裝置規則 | 失敗成本阻止玩家實驗；[已核對詞句](https://en.wiktionary.org/wiki/Probieren_geht_%C3%BCber_Studieren) | Тише едешь, дальше будешь（W009） |
| 西班牙語（墨西哥常見） | Camarón que se duerme se lo lleva la corriente（W012） | 在可預見的地震前進入稀有礦脈 | 倒數隱藏且錯過一次永遠無法補救；待核對 | 急がば回れ（W007） |
| 英語 | Strike while the iron is hot（W013） | 在熱裂縫冷卻前完成精準採樣 | 過短時間窗與被迫反射反應；[已核對詞句](https://dictionary.cambridge.org/dictionary/english/strike-while-the-iron-is-hot) | Acele işe şeytan karışır（W008） |

## 失敗與轉化

| 語言 | 原文（外語） | 核心原理／玩家決策 | 失敗風險與來源 | 互補策略 |
| --- | --- | --- | --- | --- |
| 日語 | 七転び八起き（W019） | 失敗後保留可用情報並重新嘗試不同路線 | 失敗變成故意刷收益策略；[已核對詞句](https://en.wiktionary.org/wiki/%E4%B8%83%E8%BB%A2%E3%81%B3%E5%85%AB%E8%B5%B7%E3%81%8D) | Có công mài sắt có ngày nên kim（W017） |
| 葡萄牙語 | Há males que vêm por bem（W023） | 塌方損失路線卻暴露不同的古代遺跡 | 故意失敗永遠收益最高；[已核對詞句](https://cvc.cervantes.es/lengua/refranero/Ficha.aspx?Lng=6&Par=59187) | जैसी करनी वैसी भरनी（W022）、مصائب قوم عند قوم فوائد（W038） |
| 日語 | 猿も木から落ちる（W024） | NPC 專家偶爾判斷失誤，玩家能交叉驗證 | 隨機把 NPC 變成笨蛋；[已核對詞句](https://en.wiktionary.org/wiki/%E7%8C%BF%E3%82%82%E6%9C%A8%E3%81%8B%E3%82%89%E8%90%BD%E3%81%A1%E3%82%8B) | Ei oppi ojaan kaada（W028） |

## 長期投資與技能

| 語言 | 原文（外語） | 核心原理／玩家決策 | 失敗風險與來源 | 互補策略 |
| --- | --- | --- | --- | --- |
| 斯瓦希里語 | Haba na haba hujaza kibaba（W014） | 散落小型樣本累積成考古證據 | 需要無止境農資源才能前進；[已核對詞句](https://en.wiktionary.org/wiki/haba_na_haba_hujaza_kibaba) | Många bäckar små gör en stor å（W015） |
| 瑞典語 | Många bäckar små gör en stor å（W015） | 分散的能源網整合成能供應整個城市的系統 | 單純提高材料數量無新增決策；[已核對詞句](https://en.wiktionary.org/wiki/m%C3%A5nga_b%C3%A4ckar_sm%C3%A5_g%C3%B6r_en_stor_%C3%A5) | Haba na haba hujaza kibaba（W014） |
| 馬來語 | Sedikit-sedikit, lama-lama menjadi bukit（W016） | 小額貨幣穩定建設地層基地 | 存錢速度慢到使玩法停滯；[已核對詞句](https://prpm.dbp.gov.my/Cari1?d=175768&keyword=+lama) | Kapag may tiyaga, may nilaga（W018）、Sambil menyelam minum air（W037） |
| 越南語 | Có công mài sắt có ngày nên kim（W017） | 玩家學會精準鑽具操作以保存完整文物 | 要求重複動作過量傷害操作舒適；[已核對詞句](https://en.wiktionary.org/wiki/c%C3%B3_c%C3%B4ng_m%C3%A0i_s%E1%BA%AFt_c%C3%B3_ng%C3%A0y_n%C3%AAn_kim) | 七転び八起き（W019） |
| 塔加洛語 | Kapag may tiyaga, may nilaga（W018） | 精心準備研究後才取得特別科技 | 準備時間不具可感知價值；[已核對詞句](https://en.wiktionary.org/wiki/kapag_may_tiyaga%2C_may_nilaga) | Sedikit-sedikit, lama-lama menjadi bukit（W016） |

## 多方因果與連鎖

| 語言 | 原文（外語） | 核心原理／玩家決策 | 失敗風險與來源 | 互補策略 |
| --- | --- | --- | --- | --- |
| 阿拉伯語 | من حفر حفرة لأخيه وقع فيها（W020） | 玩家設置陷阱後需管理對自己隊伍的影響 | 沒有提示就直接懲罰玩家；[已核對詞句](https://en.wiktionary.org/wiki/%D9%85%D9%86_%D8%AD%D9%81%D8%B1_%D8%AD%D9%81%D8%B1%D8%A9_%D9%84%D8%A3%D8%AE%D9%8A%D9%87_%D9%88%D9%82%D8%B9_%D9%81%D9%8A%D9%87%D8%A7) | از ماست که بر ماست（W021） |
| 波斯語 | از ماست که بر ماست（W021） | 錯誤維修配置在後續能源系統產生連鎖 | 只有負面事件且因果不可追溯；待核對 | من حفر حفرة لأخيه وقع فيها（W020） |
| 印地語 | जैसी करनी वैसी भरनी（W022） | 過度採礦改變環境並影響未來供應 | 道德報應單向限制玩家選擇；[已核對詞句](https://en.wiktionary.org/wiki/%E0%A4%9C%E0%A5%88%E0%A4%B8%E0%A5%80_%E0%A4%95%E0%A4%B0%E0%A4%A8%E0%A5%80_%E0%A4%B5%E0%A5%88%E0%A4%B8%E0%A5%80_%E0%A4%AD%E0%A4%B0%E0%A4%A8%E0%A5%80) | Há males que vêm por bem（W023） |
| 阿拉伯語 | مصائب قوم عند قوم فوائد（W038） | 地層事故讓一派損失卻給另一派新進出口 | 以無辜受害當作無條件獎賞；待核對 | Há males que vêm por bem（W023） |

## 探索與情報

| 語言 | 原文（外語） | 核心原理／玩家決策 | 失敗風險與來源 | 互補策略 |
| --- | --- | --- | --- | --- |
| 波斯語 | جوینده یابنده است（W026） | 遠處一條古代線索引導玩家自行發現祕道 | 地圖上假線索太多且沒有回報；待核對 | توانا بود هر که دانا بود（W027） |
| 波斯語 | توانا بود هر که دانا بود（W027） | 研究古代控制語言後取得操控機械能力 | 說明文件直接替代實際玩法；待核對 | جوینده یابنده است（W026） |
| 芬蘭語 | Ei oppi ojaan kaada（W028） | 掃描並理解地形能降低下一次挖掘風險 | 資訊可有可無無法影響選擇；[已核對詞句](https://en.wiktionary.org/wiki/ei_oppi_ojaan_kaada) | 猿も木から落ちる（W024） |
| 毛利語 | Ka mua, ka muri（W029） | 用舊文明歷史理解當代遺跡路線 | 把毛利文化符號當異國裝飾而非理解語義；[已核對詞句](https://www.aucklandnz.com/events/all-events/nz-music-month-2024-ka-mua-ka-muri) | Dèyè mòn gen mòn（W030） |
| 海地克里奧爾語 | Dèyè mòn gen mòn（W030） | 每段未知的地層仍藏有新問題 | 只會無止境推高難度不提供意義；待核對 | Ka mua, ka muri（W029） |

## 交換與機會成本

| 語言 | 原文（外語） | 核心原理／玩家決策 | 失敗風險與來源 | 互補策略 |
| --- | --- | --- | --- | --- |
| 印尼語（亦見馬來語用法） | Sambil menyelam minum air（W037） | 一個掃描操作同時探測地層與鑑識文物 | 一個多用途工具碾壓所有專用工具；[已核對詞句](https://en.wiktionary.org/wiki/sambil_menyelam_minum_air) | Sedikit-sedikit, lama-lama menjadi bukit（W016） |

## 合作、欺騙與信任

| 語言 | 原文（外語） | 核心原理／玩家決策 | 失敗風險與來源 | 互補策略 |
| --- | --- | --- | --- | --- |
| 印尼語 | Ada udang di balik batu（W031） | 幫忙的 NPC 可能對古代遺物有自己的用途 | 每個善意人物都是騙子；[已核對詞句](https://en.wiktionary.org/wiki/ada_udang_di_balik_batu) | Di mana bumi dipijak, di situ langit dijunjung（W036） |
| 約魯巴語 | Àdáṣe níí hunni; àjọṣe kì í hunni（W032） | 各專家分工才能打開古代工廠 | 沒有單人或替代途徑就強制聯機；待核對 | He waka eke noa（W034） |
| 阿坎語 | Ntɛtea betwa nsuo a, na efi dua（W033） | 小型考古隊藉古代巨型工具突破尺度限制 | 古代機器免費解決一切挑戰；待核對 | 三人寄れば文殊の知恵（W035） |
| 毛利語 | He waka eke noa（W034） | 共用鑽探艦的燃料與回收設備 | 共有資源管理變成強迫苦工；[已核對詞句](https://maoridictionary.co.nz/word/48434) | Àdáṣe níí hunni; àjọṣe kì í hunni（W032） |
| 日語 | 三人寄れば文殊の知恵（W035） | 考古、地質與工程專家組合知識破解謎團 | 每題都要硬湊三人解鎖；[已核對詞句](https://en.wiktionary.org/wiki/%E4%B8%89%E4%BA%BA%E5%AF%84%E3%82%8C%E3%81%B0%E6%96%87%E6%AE%8A%E3%81%AE%E7%9F%A5%E6%81%B5) | Ntɛtea betwa nsuo a, na efi dua（W033） |
| 馬來語（亦見印尼語用法） | Di mana bumi dipijak, di situ langit dijunjung（W036） | 不同地層文明的設備有不同操作禮儀 | 誤解文化造成無預警永久封鎖；[已核對詞句](https://prpm.dbp.gov.my/Cari1?d=82736&keyword=di+mana+bumi+dipijak%2C+di+situ+langit+dijunjung) | Ada udang di balik batu（W031） |

## 取用規則

- **來源狀態：** 不得將 `candidate_unverified` 或未證明起源的條目當成已認證的某國傳統。若需引用官方或商用敘述，再逐條核對。
- **使用條件：** 挑兩三句互補策略，形成不同時點、不同能力／資源狀態下的**可觀察玩家決策**；不要每句都做一個新系統。
- **設計護欄：** 原有《富貴險中求》Risk–Reward Gate 和 Boring Path Red Team 仍負責稽核公平、安全路線與套利風險。
- **測試：** 語料與連結契約通過不代表實際遊戲或玩家樂趣已經驗證。
