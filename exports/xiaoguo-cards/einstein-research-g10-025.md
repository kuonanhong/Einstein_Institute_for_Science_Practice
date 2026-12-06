# 夜間負通量能當成長期碳匯嗎？
類別: 參考資料
來源: https://doi.org/10.1126/sciadv.aed9979
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-025
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-025/check.py
關鍵字: G10-025、加州大學柏克萊分校、土壤呼吸、二氧化碳、礦物吸附、碳收支
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

要追蹤整日與跨季庫存及底部通量，暫存的碳可能白天就釋出。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-025) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-025.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-025.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-025.vtt)

- 0:00 研究問題
- 0:19 研究證據
- 0:37 逐步推導
- 2:13 數值核對
- 2:32 證據限制
- 2:36 延伸研究
- 2:43 自我測驗
- 2:56 解答與來源

## 研究與證據

Abramova 等署名柏克萊環境科學、政策與管理系，整合莫哈維沙漠監測與礦物資料。

圖三約 0.2 kPa 下，莫哈維土樣約 1.2 μmol/g，蒙脫石可達約 6 μmol/g。

## 小郭逐步推理

1. 夜間冷卻可讓礦物表面增加吸附，暫時拉低向上通量。

2. 白天回暖可能釋回同一批碳。

3. 只有上下邊界通量和庫存變化相互核對後，才能估計淨產生。

## 公式與成立條件

1. 離散深度

   S=ΣρᵢΔzᵢ q(Tᵢ,pᵢ)

   乾土體積密度乘厚度給面積上的乾質量，再乘單位質量吸附量。

   條件　各層以代表溫壓近似。

2. 分開驅動

   dq/dt=q_T Ṫ+q_p ṗ

   降溫造成的吸附可被氣相分壓下降抵消。

   條件　局部接近平衡，含水率近固定。

3. 轉換容量

   1 μmol/g=1 mmol/kg≈12.011 mg C/kg

   圖三跨約 70°C 的變化量換成碳質量，不能用 CO₂ 全分子量計碳。

   條件　僅為實驗溫跨容量。

4. 恢復方向

   F吸附貢獻≈−(S下一時−S此時)/3600

   圖五為比較而翻轉吸附符號，庫存增加對向上通量是負貢獻。

   條件　每小時差分，以秒計。

5. 跨日閉合

   ∫日(F頂−F底−B)dt=−Δ(S+G)

   若日末氣相和表面庫存回到起點，暫存對全天積分相消。

   條件　相同起訖庫存須實測。

## 未解與延伸問題

- 加入氣相庫存後，圖五的日內殘差還與升降溫方向相關嗎？（編者延伸）
- 以土壤濕度分層，乾季擬合在哪個含水範圍失去預測力？（編者延伸）

## 重算範圍

已核算圖三容量的碳質量換算及兩種材料的量級比。未重建逐時通量或 R²。

文中乾熱月份的吸附與通量散度比較報告 R²=0.78。 相關仍容許氣相儲存和生物項，雨後未納入該解釋。

## 可以推到哪裡

潮濕時水會競爭吸附位置。

## 自己算一次

吸附增加在向上通量帳上是哪個符號？

負，因氣相中的碳轉入表面庫。

## 數值核對

已核算圖三容量的碳質量換算及兩種材料的量級比。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-025/check.py

## 來源與查閱範圍

Anna Abramova, Jennifer Mills 等. Thermally driven CO2 adsorption/desorption and its effect on soil respiration (2026)。Science Advances 期刊論文。讀乾熱月份的通量比較及雨後限制。
https://doi.org/10.1126/sciadv.aed9979

UC Berkeley. UC Berkeley Scientists Find a Carbon Cycle Hiding in Desert Minerals (2026)。機構研究介紹。核對研究團隊、沙漠場址與研究問題。
https://vcresearch.berkeley.edu/news/uc-berkeley-scientists-find-carbon-cycle-hiding-desert-minerals

Anna Abramova, Jennifer Mills 等. Thermally driven CO2 adsorption/desorption and its effect on soil respiration (2026)。PMC 開放全文。查圖三容量、圖五符號及補圖 S16 所述擬合。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13600216/

G. E. Maurer 等. MojaveCarbon Climosequence (2019)。HydroShare 野外資料。依原文資料聲明追溯 2017–2019 年氣象和土壤感測序列。
https://www.hydroshare.org/resource/d01662d827f34170a5fd3589e468d06b/

A. Abramova 等. Gas Adsorption Isotherms and BET Surface Area Data for the Mojave Desert Soils and Clays Minerals (2026)。Zenodo 實驗資料。依原文文獻 28 追溯吸附等溫線與表面積。
https://doi.org/10.5281/zenodo.19226405

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-025
