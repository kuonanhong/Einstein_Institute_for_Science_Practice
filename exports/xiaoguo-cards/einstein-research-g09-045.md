# J0100+2802 的黑洞質量估計中，光度與譜線寬度各自提供什麼資訊？
類別: 參考資料
來源: https://doi.org/10.1038/nature14241
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-045
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-045/check.py
關鍵字: G09-045、北京大學科維理天文與天體物理研究所及合作者、類星體、J0100+2802、愛丁頓光度、MgⅡ
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

紫外連續譜可估總輻射功率，配合電子散射的輻射壓給出愛丁頓尺度。寬線法另用氣體速度與經驗半徑估重力質量。兩條途徑共用光度，因此誤差相關。

## 研究與證據

Wu、Wang 等作者列北京大學天文系與科維理研究所。多個觀測團隊共同取得光譜。

原文從 Mg II 寬線估得約 1.24×10¹⁰ 個太陽質量，線寬為 5,130±150 km/s。假定恰在愛丁頓極限發光也得到相近質量。

## 小郭逐步推理

1. 代入 3.15×10⁴⁷ erg/s，得到約 1.62×10⁴⁸ erg/s。 Lbol=5.15 L₃₀₀₀。

2. 將常數合併後，極限光度與質量呈線性。 LEdd≈1.26×10³⁸(M/M☉) erg/s。

3. 由光度重算極限質量 1.2875×10¹⁰ 個太陽質量，按寬線質量算得愛丁頓比約 1.038。

## 可以推到哪裡

寬線區幾何、維里係數與輻射各向異性都會影響質量。只傳播光譜測量誤差會低估系統不確定度。

## 自己算一次

若實際愛丁頓比只有 0.5，給定相同總光度，所需質量變多少？

M 與比值成反比，因此變成恰達極限時的兩倍，約 2.58×10¹⁰ 個太陽質量。

## 數值核對

由光度重算極限質量 1.2875×10¹⁰ 個太陽質量，按寬線質量算得愛丁頓比約 1.038。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-045/check.py

## 來源與查閱範圍

Xue-Bing Wu, Feige Wang, Xiaohui Fan 等. An ultraluminous quasar with a twelve-billion-solar-mass black hole at redshift 6.30 (2015)。Nature。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://doi.org/10.1038/nature14241

Xue-Bing Wu, Feige Wang, Xiaohui Fan 等. An ultraluminous quasar with a twelve-billion-solar-mass black hole at redshift 6.30（作者稿） (2015)。arXiv 1502.07418v2，年份採首版。查讀 Mg II 擬合、3000 Å 連續譜、總光度修正及文中質量誤差說明。
https://arxiv.org/pdf/1502.07418v2

Anna-Christina Eilers 等. EIGER III. JWST/NIRCam observations of the ultra-luminous high-redshift quasar J0100+2802 (2022)。arXiv 首版。延伸對讀。摘要以靜止系光學 Hβ 提供另一種估質量途徑。
https://arxiv.org/abs/2211.16261

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-045
