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

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-010) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-010.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-010.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-010.vtt)

- 0:00 研究問題
- 0:21 研究證據
- 0:57 逐步推導
- 2:46 數值核對
- 3:32 證據限制
- 3:50 延伸研究
- 3:57 自我測驗
- 4:12 解答與來源

## 研究與證據

Mingzhao Wang、Yu Huang 等署名 TUM 工程與設計學院地球系統模擬團隊。

作者從 ERA5 辨認亞洲、西歐和兩條北美路徑，再依 500 hPa 高壓軌跡分群。四路徑的傳播型比例介於 54.2% 與 64.8%。

## 小郭逐步推理

1. 高溫峰值先後出現提供候選路徑，中層高壓的軌跡提供物理線索。

2. 要估計下游風險，須在各類軌跡中重新數下游實際超標的事件。

3. 若軌跡分類用到未來十天，就要另外測試只看今天資料時還剩多少預報能力。

## 公式與成立條件

1. 定義可比較的事件

   Hᵢ(t)=1{T′ᵢ(t)>qᵢ,0.95}

   在四至九月依當地溫度異常分位數標記高溫，再以連續超標超過三天的區段及其峰值時間描述事件。

   條件　沿用研究的季節基準。跨年與相鄰事件的合併規則要一致。

2. 把峰值順序寫成網絡

   Nᵢⱼ=Σₐᵦ 1{0<tⱼᵦ−tᵢₐ≤3 日}

   這個簡化有向計數只看誰先到。另限制距離 400–2000 km，降低鄰近重疊與遠距遙相關的混合。

   條件　同日、重複配對及顯著性另按原文演算法處理，計數不保證因果。

3. 分辨兩種平均

   p路徑=Σpᵢ/4，p記錄=Σnᵢpᵢ/Σnᵢ

   前者讓每條路徑等權，後者讓每筆路徑記錄等權。表列樣本數 104、140、128、134，兩者回答不同抽樣問題。

   條件　以取整後百分比換算，無法還原精確整數分類。

4. 轉向下游條件機率

   q꜀=N(D∩U∩{C=c})/N(U∩{C=c})

   在每類上游案例中數七日內下游也符合定義者。分子需要下游事件資料，表 1 只有分類比例。

   條件　下游距離帶及有效觀測期間一致。

5. 未知類別時邊際化

   P(D∣U)=Σ꜀ q꜀ P(C=c∣U)

   若預報時不知道 C，須混合各類風險。要加入當下環流資訊時，兩項機率都要對同一資訊條件化。

   條件　類別互斥且完整，部署時的氣候分布須重新校準。

## 未解與延伸問題

- 只用事件起始前的環流資料，能保留多少下游機率的預測增益？（編者延伸）
- 若以移動氣候分位數取代固定基準，路徑幾何與傳播型比例是否仍穩定？（編者延伸）

## 重算範圍

以原文表 1 四列重算樣本總數及兩種傳播型平均。未重建網絡或圖 5 的條件機率。 其餘研究流程尚待執行。

圖 5 在傳播型條件下，約千公里下游七日內出現熱浪的機率，前三條路徑約六至七成，第二條北美路徑約八成。 這些是指定樣本、距離和環流條件下的回顧估計。十日軌跡包含事件之後的資訊。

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

. 熱浪網絡與軌跡追蹤 v1.0.0。論文所列公開入口。依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。
https://doi.org/10.5281/zenodo.15380297

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-010
