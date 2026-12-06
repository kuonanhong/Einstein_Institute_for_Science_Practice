# 為何不能把重離子占環電流能量的比例直接當作氧離子數量比例？
類別: 參考資料
來源: https://doi.org/10.1126/sciadv.aee1069
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-037
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-037/check.py
關鍵字: G10-037、大阪大學、Arase、環電流、磁暴、能量密度
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

能量是數量乘平均單粒能量。即使觀測到重離子能量占優，也要另量平均能量才知道粒子數比例。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-037) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-037.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-037.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-037.vtt)

- 0:00 研究問題
- 0:20 研究證據
- 0:40 逐步推導
- 2:15 數值核對
- 2:38 證據限制
- 2:42 延伸研究
- 2:50 自我測驗
- 3:06 解答與來源

## 研究與證據

大阪大學理學研究科横田勝一郎參與 Kitamura 等的 Arase 環電流研究。

作者給出第 2、3 軌氫與兩種氦合計分別低於 14% 與 32%，近峰值時地球來源重離子主導能量。

## 小郭逐步推理

1. 通量除速度

2. 按粒子能量積分

3. 對未量能段做最不利估計

## 公式與成立條件

1. 從通量到密度

   dnₛ=jₛ(E,Ω)dE dΩ/vₛ(E)

   穿越面積的速率要除粒速才成局部數密度。

   條件　方向微分通量採垂直入射面定義

2. 按能量加權

   Uₛ=∫E dnₛ=nₛ⟨E⟩ₛ

   兩粒子群即使數量相同，能量貢獻也可能不同。

   條件　先把每電荷能量換成粒子能量

3. 封閉分組

   h=1−ℓ

   把氫與氦合為 ℓ，其餘量測成分合為 h。

   條件　分母與圖 4 相同

4. 界定優勢

   h/ℓ>(1−b)/b

   由 ℓ 小於 b 得兩軌比值下界約 6.14 與 2.125。

   條件　輕成分為正，採報告的近似界限

5. 壓力測試

   h′=h/(1+u)

   若另有相對已量能量為 u 的純輕成分，降到一半需 u≥2h−1。

   條件　漏量全分給輕離子的極端假設

## 未解與延伸問題

- 若未覆蓋能段偏向質子，至少還要漏掉多少能量才會推翻重離子過半？（編者延伸）
- 把冷電漿平均質量與高能通量在相同磁殼配對，兩者上升有沒有時間差？（編者延伸）

## 重算範圍

已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。

正常模式下部分氮氧訊號無法分離，合併重成分仍可檢查能量優勢。 來源歸類有物理假設，不能逐粒追蹤來源。

## 可以推到哪裡

分組下界不是氧單一物種的豐度。

## 自己算一次

若兩組平均粒能相差十倍，能量比為六，數量比一定大於一嗎？

若重組單粒能量高十倍，重輕數量比只有 0.6。

## 數值核對

由圖 4 正文上界重算兩軌重輕能量比，另測試純輕漏量情境。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-037/check.py

## 來源與查閱範圍

Naritoshi Kitamura, Kazuhiro Yamamoto, Shoichiro Yokota, Satoshi Kasahara 等. Extreme dominance of Earth-origin heavy ions in the intense ring current near the Earth during the May 2024 super geomagnetic storm (2026)。Science Advances 原始研究。核對圖 4 D 至 F 及正文對第 2、3 軌的輕離子能量上界與質量分辨限制。
https://doi.org/10.1126/sciadv.aee1069

大阪大學. 巨大磁気嵐発達のカギは圧倒的な割合の地球起源重イオン - ResOU (2026)。校方研究說明。大阪大學理學研究科横田勝一郎參與 Kitamura 等的 Arase 環電流研究。
https://resou.osaka-u.ac.jp/ja/research/2026/20260627_1

Naritoshi Kitamura, Kazuhiro Yamamoto, Shoichiro Yokota, Satoshi Kasahara 等. 開放全文 · 磁暴時地球來源重離子掌握了多少環電流能量 (2026)。同篇公開版本。與主文同一研究，供定位公式與圖表。核對圖 4 D 至 F 及正文對第 2、3 軌的輕離子能量上界與質量分辨限制。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13308607/

Y. Obana 等. Extreme O⁺ enrichment in the deep inner magnetosphere: the May 2024 geomagnetic storm (2026)。延伸論文。對照同次磁暴由磁力計推估的冷電漿平均質量。
https://doi.org/10.1186/s40623-026-02452-5

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-037
