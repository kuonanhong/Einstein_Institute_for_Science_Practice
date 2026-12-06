# 最細的塵埃影像能否替氣體速度場保證相同的空間解析度？
類別: 參考資料
來源: https://doi.org/10.1093/pasj/psaf010
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-030
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-030/check.py
關鍵字: G10-030、東京大學、ADF22.A1、ALMA、JWST、旋轉盤
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

塵埃圖能定位候選結構。要量測棒流，必須把同一速度盤通過碳線的波束與頻道響應。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-030) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-030.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-030.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-030.vtt)

- 0:00 研究問題
- 0:22 研究證據
- 0:41 逐步推導
- 2:12 數值核對
- 2:36 證據限制
- 2:42 延伸研究
- 2:49 自我測驗
- 3:03 解答與來源

## 研究與證據

東京大學理學部介紹共同研究者 Kotaro Kohno參與的 SSA22 星系研究。

作者稿報告旋轉速度約 530±10 km/s，並從多波段影像辨認棒與旋臂。

## 小郭逐步推理

1. 分開追蹤成分

2. 換算各波束面積

3. 在立方資料中前向模擬

## 公式與成立條件

1. 角度投影

   d=7.63 θ kpc

   沿兩主軸分別換算，θ 以角秒計。

   條件　沿用作者宇宙學

2. 積分波束

   A=π d₁ d₂/(4 ln2)

   由高斯半高全寬轉標準差，再積分峰值為一的橢圓。

   條件　忽略旁瓣

3. 統一解析度

   Σ_kernel=Σ_target−Σ_b

   高斯卷積的協方差相加。旋轉到共同座標後才能相減。

   條件　差矩陣須半正定

4. 投影梯度

   v(x)=v₀+gᵀx

   把一個波束內的天空位置視為協方差 Σ_b 的隨機變量。

   條件　局部線性

5. 分解譜寬

   Var(v_obs)=E[Var(v∣x)]+Var(E[v∣x])

   第二項正是 gᵀΣ_b g，可用不同波束測試假性展寬。

   條件　亮度權重已知且儀器響應獨立

## 未解與延伸問題

- 若在可見度平面匹配取樣，棒端與碳線速度殘差是否仍共位？（編者延伸）
- 同時容許翹曲與棒流後，比角動量的後驗對外盤遮罩有多敏感？（編者延伸）

## 重算範圍

已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。

表 1 最細 1.1 mm 波束寬約 320 pc，較細的碳線波束長軸仍達 1.75 kpc。 兩者靈敏度與缺失的空間頻率也不同。

## 可以推到哪裡

波束面積不能告訴我們干涉儀漏掉多少瀰漫通量。

## 自己算一次

兩軸寬各加倍，固定梯度下混合方差如何？

協方差放大四倍，混合方差也放大四倍。

## 數值核對

把表 1 七個波束換成 kpc 雙軸與高斯有效面積。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-030/check.py

## 來源與查閱範圍

Hideki Umehata, Charles C Steidel, Ian Smail, Mark Swinbank 等. ADF22-WEB: A giant barred spiral starburst galaxy in the z = 3.1 SSA22 protocluster core (2025)。Publications of the Astronomical Society of Japan 原始研究。核對作者稿表 1 七種合成波束、角尺度及旋轉盤結果。
https://doi.org/10.1093/pasj/psaf010

東京大學. A "Giant Spiral" Discovered 11.5 Billion Light-Years Away (2025)。校方研究說明。東京大學理學部介紹共同研究者 Kotaro Kohno參與的 SSA22 星系研究。
https://www.s.u-tokyo.ac.jp/en/press/10733/

Hideki Umehata, Charles C Steidel, Ian Smail, Mark Swinbank 等. arXiv 2410.22155 · 早期巨型棒旋星系的解析度帳本 (2024)。同篇作者稿。與主文同一研究，供定位公式與圖表。核對作者稿表 1 七種合成波束、角尺度及旋轉盤結果。
https://arxiv.org/pdf/2410.22155

ALMA. ALMA Science Archive。資料入口。可用表 1 的 2019.1.00008.S 和 2021.1.01406.S 尋找連續譜與譜線。
https://almascience.eso.org/aq/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-030
