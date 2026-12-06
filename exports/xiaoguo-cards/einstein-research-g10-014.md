# 熔岩表面保存的細灰，能代表噴口真正排出的粒徑分布嗎？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-76464-w
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-014
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-014/check.py
關鍵字: G10-014、慕尼黑大學（LMU）、粒徑統計、流變學、顆粒碰撞、火山灰保存偏差
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

沉積前要先經過輸運，到達熱表面後還得黏得住。粒徑、碰撞速度和玻璃黏度共同篩選保留下來的顆粒，因此表面極細的灰層可以與較粗的噴出物並存。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-014) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-014.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-014.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-014.vtt)

- 0:00 研究問題
- 0:22 研究證據
- 0:55 逐步推導
- 2:42 數值核對
- 3:34 證據限制
- 3:53 延伸研究
- 4:01 自我測驗
- 4:14 解答與來源

## 研究與證據

Fabian B. Wadsworth 署名 LMU 地球與環境科學系。

冰島西元 877 年左右的流紋岩灰層表面顆粒平均約 0.5 μm，內部可見接近 100 μm 的顆粒，顯示採樣深度很重要。

## 小郭逐步推理

1. 一顆灰粒要被今天的顯微鏡看見，必須先到達、黏住、保存，最後還要大到能被辨識。

2. 其中附著對質量和速度格外敏感。大粒在相同速度下有更大的碰撞尺度。

3. 讀到細粒占優勢時，先問統計按顆數還是體積，再問哪個保存過程可能偏好細粒。

## 公式與成立條件

1. 由孔隙率估算碰撞質量

   ρ=2300(1−0.67)=759 kg/m³，m=πρd³/6

   以實質玻璃密度乘實體占比，再乘球體體積。直徑放大十倍，質量放大千倍。

   條件　孔隙氣體質量忽略，球形等效粒徑，所有粒徑沿用相同孔隙率。

2. 寫出經驗臨界尺度

   μc=ξ(mu²)ʷ，ξ=5×10⁻¹²，w=−1.78

   依原文明列的半徑與速度式採 mu²，並使用 SI 單位。若換成動能 mu²/2，前因子也必須改成 ξ2ʷ。

   條件　ξ 帶有使 μc 為 Pa·s 的單位，不能任意改用微米代入。

3. 由比值推導附著趨勢

   f=exp(−μ/μc)，ln(−ln f)=ln(μ/μc)

   固定 μ 時，速度增加使 μc 因負冪而下降，附著分率隨之下降。這是一條連續曲線。

   條件　以 900 °C 對應的 7.1×10⁸ Pa·s 作定溫比較。

4. 求等附著線斜率

   f、μ、ρ 固定 ⇒ d³u² 固定 ⇒ u∝d^(−3/2)

   直徑放大十倍，維持相同附著分率所需速度約降到原來的 1/31.6。粒徑相關孔隙率會改變此斜率。

   條件　比較相同材料且 w 非零，碰撞角度效應併入有效速度。

5. 寫出沉積觀測的選擇效應

   n存(d)∝n源(d)∫p到(d,u)f(d,u)du

   來源顆數分布乘到達和附著的聯合權重。缺少到達速度分布時，相同細灰層可能來自不同噴出粒徑。

   條件　一次沉積且無後續侵蝕。若改用體積分布，還須按 d³ 加權後歸一化。

## 未解與延伸問題

- 若粒徑與孔隙率相關，能否由不同深度的粗粒尾端反推冷卻史？（編者延伸）
- 哪些獨立輸運觀測最能縮小來源粒徑與附著偏差之間的多解範圍？（編者延伸）

## 重算範圍

依公開參數在直徑 μm 與速度 m/s 的三個示例點 (1,100)、(10,5)、(100,0.2) 計算附著分率。未反演真實排放分布。 其餘研究流程尚待執行。

文章以溫度控制的玻璃黏度與碰撞尺度估算附著分率，說明較大顆粒在較低碰撞速度下才容易保留。 碰撞模型只描述到達後的附著。排放通量還受輸運、再懸浮與保存歷史影響。

## 可以推到哪裡

表面與截面量測具有不同截切及解析偏差。跨火山樣本的體積分率也不能直接與顆數平均相比。碰撞模型只描述到達後的附著。排放通量還受輸運、再懸浮與保存歷史影響。

## 自己算一次

為什麼少量粗灰就可能主導體積統計？

同形狀下體積隨直徑三次方成長。一顆直徑十倍的灰粒約抵一千顆小粒的體積。

## 數值核對

依公開參數在直徑 μm 與速度 m/s 的三個示例點 (1,100)、(10,5)、(100,0.2) 計算附著分率。未反演真實排放分布。 程式輸出 粒子密度 759 kg/m³，三組直徑與速度的附著分率 0.4855、0.02492、0.0001988。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-014/check.py

## 來源與查閱範圍

Jingwei Zhang, Hugh Tuffen, Fabian B. Wadsworth, Jamie I. Farquharson 等. Sustained ash emission during lava effusion is a hidden volcanic hazard of silicic eruptions (2026)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 3–5 的粒徑比較及碰撞附著模型與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。
https://doi.org/10.1038/s41467-026-76464-w

Jingwei Zhang, Hugh Tuffen, Fabian B. Wadsworth, Jamie I. Farquharson 等. 作者與機構署名 · Sustained ash emission during lava effusion is a hidden volcanic hazard of silicic eruptions (2026)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Fabian B. Wadsworth 署名 LMU 地球與環境科學系。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13547391/

C. Ian Schipper, Jonathan M. Castro, Hugh Tuffen, Mike R. James 等. Shallow vent architecture during hybrid explosive–effusive activity at Cordón Caulle (Chile, 2011–12): Evidence from direct observations and pyroclast textures (2013)。Journal of Volcanology and Geothermal Research · 延伸文獻。由主文參考資料第 3 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1016/j.jvolgeores.2013.06.005

D. Bertin, L. E. Lara, D. Basualto, Á. Amigo 等. High effusion rates of the Cordón Caulle 2011–2012 eruption (Southern Andes) and their relation with the quasi‐harmonic tremor (2015)。Geophysical Research Letters · 延伸文獻。由主文參考資料第 6 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1002/2015GL064624

. 火山灰附著層資料。論文所列公開入口。依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。
https://doi.org/10.5281/zenodo.18173806

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-014
