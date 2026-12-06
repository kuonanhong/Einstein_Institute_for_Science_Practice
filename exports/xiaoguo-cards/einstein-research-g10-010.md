# 上游出現熱浪後，下游一週內也變熱的機率該怎麼讀？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-025-60104-w
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-010
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-010/check.py
關鍵字: G10-010、慕尼黑工業大學（TUM）、極端事件、氣候網絡、條件機率、熱浪傳播路徑
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

先分清兩個分母。表 1 算高壓軌跡屬於傳播型的比例，圖 5 則在給定上游事件和環流類型後，估計下游發生熱浪的機率。實際預報還得處理當下未知的軌跡類型。

## 研究與證據

Mingzhao Wang、Yu Huang 等署名 TUM 工程與設計學院地球系統模擬團隊。

作者從 ERA5 辨認亞洲、西歐和兩條北美路徑，再依 500 hPa 高壓軌跡分群。四路徑的傳播型比例介於 54.2% 與 64.8%。

## 小郭逐步推理

1. 高溫峰值先後出現提供候選路徑，中層高壓的軌跡提供物理線索。

2. 要估計下游風險，須在各類軌跡中重新數下游實際超標的事件。

3. 若軌跡分類用到未來十天，就要另外測試只看今天資料時還剩多少預報能力。

## 可以推到哪裡

路徑記錄可能共享天氣系統，四列相加不能保證每筆都是獨立事件。這些是指定樣本、距離和環流條件下的回顧估計。十日軌跡包含事件之後的資訊。

## 自己算一次

表 1 約六成傳播型，可以直接當作明天下游熱浪機率嗎？

表 1 的分子是某類軌跡的筆數。下游是否超標、距離和預報期間都還沒進入這個統計量。

## 數值核對

以原文表 1 四列重算樣本總數及兩種傳播型平均。未重建網絡或圖 5 的條件機率。 程式輸出 路徑樣本數合計 506，等權 59.875%，依樣本數加權約 59.653%。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-010/check.py

## 來源與查閱範圍

Mingzhao Wang, Yu Huang, Christian L E Franzke, Naiming Yuan 等. Evidence for preferred propagating terrestrial heatwave pathways due to Rossby wave activity (2025)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 1–5、表 1 與事件網絡建構與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。
https://doi.org/10.1038/s41467-025-60104-w

Mingzhao Wang, Yu Huang, Christian L E Franzke, Naiming Yuan 等. 作者與機構署名 · Evidence for preferred propagating terrestrial heatwave pathways due to Rossby wave activity (2025)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Mingzhao Wang、Yu Huang 等署名 TUM 工程與設計學院地球系統模擬團隊。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12095606/

Kai Kornhuber, Corey Lesk, Carl F. Schleussner, Jonas Jägermeyr 等. Risks of synchronized low yields are underestimated in climate and crop model projections (2023)。Nature Communications · 延伸文獻。由主文參考資料第 21 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1038/s41467-023-38906-7

Yang Wang, Avi Gozolchiani, Yosef Ashkenazy, Yehiel Berezin 等. Dominant Imprint of Rossby Waves in the Climate Network (2013)。Physical Review Letters · 延伸文獻。由主文參考資料第 37 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1103/PhysRevLett.111.138501

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-010
