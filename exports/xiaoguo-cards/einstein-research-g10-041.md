# 用水分子結構分辨兩個溫度時，AUC 達 0.991 究竟保證什麼？
類別: 參考資料
來源: https://doi.org/10.1038/s42004-026-02097-1
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-041
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-041/check.py
關鍵字: G10-041、大阪大學、過冷水、氫鍵、LSI、ROC-AUC
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

0.991 表示成對排序極佳。它沒有指定單一決策門檻，也無法告訴你溫度預測誤差是幾度。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-041) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-041.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-041.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-041.vtt)

- 0:00 研究問題
- 0:20 研究證據
- 0:42 逐步推導
- 2:38 數值核對
- 3:08 證據限制
- 3:16 延伸研究
- 3:26 自我測驗
- 3:40 解答與來源

## 研究與證據

大阪大學基礎工學研究科吉川航平、四方志、金鋼、松林伸幸研究過冷水的分子結構描述量。

作者對 200 至 300 K 的 TIP4P/2005 水進行比較。LSI 的 AUC 在等容至少 0.991，等壓至少 0.963。

## 小郭逐步推理

1. 先看配位殼間距

2. 用正負樣本對理解面積

3. 另查跨軌跡泛化

## 公式與成立條件

1. 排序鄰距

   Δⱼ=rⱼ₊₁−rⱼ

   先將氧鄰距由小到大排列，殼層間空隙會形成較大間隔。

   條件　使用一致的鄰域截斷與外側鄰居

2. 量化離散

   VΔ=Σ(Δⱼ−平均Δ)²/n

   用間隔方差說明 LSI 的物理直覺。只加總中心化偏差必為零，實作須核對平方慣例。

   條件　作為方差型描述量，n 為間隔數

3. 轉為成對分數

   h(a,b)=1[a>b]+½1[a=b]

   每一正負樣本對產生一個秩比較。

   條件　正類高分方向固定

4. 連到 ROC 面積

   Â=Σᵢⱼh(sᵢ⁺,sⱼ⁻)/(n₊n₋)

   依負類分數逐一掃門檻，平均正類勝率即經驗 ROC 面積。

   條件　平手線性內插

5. 解讀補數

   1−Â=(逆序數+平手數/2)/(n₊n₋)

   因此 0.991 的下界對應每千對至多約九個逆序當量。

   條件　使用論文報告精度，換算尺度非樣本數

6. 檢查可識別量

   AUC(g∘s)=AUC(s)

   嚴格遞增轉換保持次序，機率校準和固定門檻準確率卻可能改變。

   條件　g 嚴格遞增

## 未解與延伸問題

- 若以整條獨立軌跡為測試單位，LSI 在最接近的溫度對仍保持原有排序嗎？（編者延伸）
- 在另一水模型中匹配密度和殼層分離後，剩餘分類能力能否預測熱容峰？（編者延伸）

## 重算範圍

已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。

ζ 的最低 AUC 報為 0.842，殼層分離是理解兩種描述量的共同線索。 辨識溫度不能單獨證明存在液液相界。

## 可以推到哪裡

等容與等壓是不同物理路徑，不能把兩個下界的差直接當成因果效應。

## 自己算一次

把所有分數取指數後，AUC 與機率校準會怎樣？

排序不變，AUC 不變。新分數未必仍是校準機率。

## 數值核對

換算表 1 後三個 AUC 下界的每千對逆序當量，另用自訂平手分數核對秩公式。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-041/check.py

## 來源與查閱範圍

Kohei Yoshikawa, Kokoro Shikata, Kang Kim, Nobuyuki Matubayasi. Machine learning evaluation of structural descriptors for supercooled water (2026)。Communications Chemistry 原始研究。核對 TIP4P/2005 模擬條件、表 1 後的 LSI 與 ζ 分類下界及 ROC-AUC 定義。
https://doi.org/10.1038/s42004-026-02097-1

大阪大學. 水の水素結合ネットワークから人工知能が温度を読み解いた！ - ResOU (2026)。校方研究說明。大阪大學基礎工學研究科吉川航平、四方志、金鋼、松林伸幸研究過冷水的分子結構描述量。
https://resou.osaka-u.ac.jp/ja/research/2026/20260706_1

Kohei Yoshikawa, Kokoro Shikata, Kang Kim, Nobuyuki Matubayasi. 開放全文 · 過冷水的局部結構能把溫度排得多準 (2026)。同篇公開版本。與主文同一研究，供定位公式與圖表。核對 TIP4P/2005 模擬條件、表 1 後的 LSI 與 ζ 分類下界及 ROC-AUC 定義。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13338221/

J. R. Errington、P. G. Debenedetti. Relationship between structural order and the anomalies of liquid water (2001)。延伸論文。對照局部序參數與水異常之間的物理問題。
https://doi.org/10.1038/35053024

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-041
