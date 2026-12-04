# 量子錯誤更正何時能把一個大矩陣拆成許多小問題，同時保住邏輯資訊？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-025-63214-7
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-019
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-019/check.py
關鍵字: G09-019、慕尼黑工業大學（TUM）、二元線性代數、穩定子碼、信念傳播、局部統計解碼
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

若候選錯誤只碰到互不重疊的檢查集合，就能分區求解。局部方程有解只保證重建了量測症候。還要檢查修正後的殘餘算符是否等價於穩定子，才能判定邏輯資訊保留。

## 研究與證據

Lucas Berent 與 Robert Wille 的署名包含 TUM。論文由多機構量子錯誤更正研究者共同完成。

局部統計解碼依可靠度擴張群集，在新增欄位時更新消去分解。作者對多種量子低密度同位檢查碼做數值比較。

## 小郭逐步推理

1. 先把各檢查的翻轉記為二元向量。用信念傳播排序候選錯誤，再沿它們會觸及的檢查擴張群集。

2. 每加入一欄就更新既有消去結果。若加入症候作為增廣欄後秩不變，局部方程已有解。共享檢查的群集要一起處理。

3. 最後在模擬裡比較注入錯誤和估計修正。殘差若是非平凡邏輯算符，症候雖然歸零，儲存資訊仍會改變。

## 可以推到哪裡

實際延遲還取決於記憶體、通訊和硬體排程。接近閾值的合併事件會削弱平行化效益。

## 自己算一次

三位重複碼檢查相鄰位元的異或。100 與 011 的症候一樣嗎？

皆為 10。兩者相差 111，會交換重複碼的兩個碼字。這是同症候仍可邏輯失敗的最小示例之一。

## 數值核對

枚舉三位重複碼全部錯誤，檢驗同症候的兩個邏輯解。這是二元通道教學例。 程式輸出 syndrome 10 [(0, 1, 1), (1, 0, 0)]。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-019/check.py

## 來源與查閱範圍

Timo Hillmann, Lucas Berent, Armanda O. Quintavalle, Jens Eisert 等. Localized statistics decoding for quantum low-density parity-check codes (2025)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 1–6與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。
https://doi.org/10.1038/s41467-025-63214-7

Timo Hillmann, Lucas Berent, Armanda O. Quintavalle, Jens Eisert 等. 作者與機構署名 · Localized statistics decoding for quantum low-density parity-check codes (2025)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Lucas Berent 與 Robert Wille 的署名包含 TUM。論文由多機構量子錯誤更正研究者共同完成。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12405505/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-019
