# 最低激發能大於熱能，能否直接算出最低朗道帶的載子比例？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-71665-9
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-051
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-051/check.py
關鍵字: G10-051、北京大學、碲、線性磁阻、朗道量子化、聲子
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

能隙控制熱激發尺度，佔據率還要沿磁場方向積分態密度並確定化學勢。要解釋磁阻斜率，還需散射模型。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-051) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-051.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-051.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-051.vtt)

- 0:00 研究問題
- 0:20 研究證據
- 1:08 逐步推導
- 2:37 數值核對
- 3:04 證據限制
- 3:17 延伸研究
- 3:25 自我測驗
- 3:40 解答與來源

## 研究與證據

原文作者列有 International Center for Quantum Materials, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。

碲的高場輸運研究提出聲子散射機制。作者數值估計在 300 K、15 T 與 20 T，最低帶分別佔 63.13% 與 70.65%。 研究跨 40 至 300 K，磁場最高 60 T。橫向與縱向線性磁阻斜率的逆溫度依賴，是作者判斷聲子散射角色的重要依據。僅看到磁阻對場呈線性，仍容許其他輸運解釋。

## 小郭逐步推理

1. 研究跨 40 至 300 K，磁場最高 60 T。橫向與縱向線性磁阻斜率的逆溫度依賴，是作者判斷聲子散射角色的重要依據。僅看到磁阻對場呈線性，仍容許其他輸運解釋。

2. 此式 T 使用開爾文，勿把磁場單位誤代。 kBT=0.08617333 T meV。

3. 每個允許能量都要乘上態密度和佔據機率。 Nₙ=∫Dₙ(E,B) fFD(E−μ,T)dE。

4. 熱能約 25.85 meV。二能階給出約 81.9%，比 15 T 的原文多約 18.8 個百分點。原文兩場相差 7.52 個百分點。

## 公式與成立條件

1. 建立熱尺度

   kBT=0.08617333 T meV

   此式 T 使用開爾文，勿把磁場單位誤代。

   條件　室溫取 300 K

2. 檢查兩種展寬

   Δ/(kBT)≥39/(kBT)，Γ/Δ<3.8/39

   熱佔據與無序展寬是不同判準。

   條件　採文中能量估計

3. 寫出帶佔據

   Nₙ=∫Dₙ(E,B) fFD(E−μ,T)dE

   每個允許能量都要乘上態密度和佔據機率。

   條件　平衡近似

4. 歸一並約化

   p₀=N₀/ΣNₙ≈1/(1+exp(−Δ/kBT))

   右式只留下兩個等簡併離散能級，權重比化為玻爾茲曼因子。

   條件　稀薄極限

5. 量化偏差

   δ=p₀簡化−p₀論文

   同場同溫比較可揭示單能隙近似漏掉多少結構。

   條件　以 39 meV 作示意

## 未解與延伸問題

- 若用實測載子濃度自洽求 μ(B,T)，不同晶向的最低帶比例會如何改變？（編者延伸）
- 哪個溫度及角度聯合掃描最能區分聲子散射與遷移率不均造成的線性磁阻？（編者延伸）

## 重算範圍

已執行範圍限於程式中列出的數值或教學算例。

熱能約 25.85 meV。二能階給出約 81.9%，比 15 T 的原文多約 18.8 個百分點。原文兩場相差 7.52 個百分點。 學院依列出的條件獨立計算。簡化模型的偏差無法單獨認定散射機制。

## 可以推到哪裡

這兩項比例來自論文計算。下列二能階對照省略色散、簡併差與費米統計，偏差可用來診斷簡化程度。

## 自己算一次

最低帶載子佔七成，是否代表它貢獻七成導電率？

各帶速度、態密度及鬆弛時間共同決定輸運權重，比例通常不同。

## 數值核對

熱能約 25.85 meV。二能階給出約 81.9%，比 15 T 的原文多約 18.8 個百分點。原文兩場相差 7.52 個百分點。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-051/check.py

## 來源與查閱範圍

Tang N, Li S, Liu Y 等. Phonon-scattering-induced linear magnetoresistance in the quantum limit up to room temperature (2026)。Nature Communications。原始研究，出版版本與正文圖表對讀。
https://doi.org/10.1038/s41467-026-71665-9

Tang N, Li S, Liu Y 等. Phonon-scattering-induced linear magnetoresistance in the quantum limit up to room temperature（公開全文） (2026)。PubMed Central。圖 2 磁阻、圖 3 散射、圖 4 佔據分布及補表 S5。39 meV 是 15 T 下文中討論的最低激發尺度下界。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13249866/

Tang N, Li S, Liu Y 等. 北京大學｜原文署名與機構 (2026)。PubMed 作者單位。原文作者列有 International Center for Quantum Materials, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。
https://pubmed.ncbi.nlm.nih.gov/41980978/

K. S. Novoselov, Z. Jiang, Y. Zhang 等. Room-Temperature Quantum Hall Effect in Graphene (2007)。Science。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1126/science.1137201

Nana Shumiya, Md Shafayat Hossain, Jia-Xin Yin 等. Evidence of a room-temperature quantum spin Hall edge state in a higher-order topological insulator (2022)。Nature Materials。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1038/s41563-022-01304-3

原論文所列研究團隊. 碲磁輸運圖表資料。研究材料。依文章的資料或程式可用性聲明定位，未執行該外部資料包。
https://doi.org/10.6084/m9.figshare.30751175

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-051
