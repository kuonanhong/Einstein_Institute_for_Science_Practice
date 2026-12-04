# 無法直接顯示 olo，如何檢驗它超出一般混光能配出的色域？
類別: 參考資料
來源: https://doi.org/10.1126/sciadv.adu1052
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-007
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-007/check.py
關鍵字: G09-007、加州大學柏克萊分校與華盛頓大學、色域、色度學、視錐細胞、凸包、olo、Oz
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

在測試色那一側加入已知白光直到兩側匹配，再用三刺激加法反推原色位置，與一般混光的凸包比較。

## 研究與證據

柏克萊新聞與論文列 James Fong、Ren Ng 等的研究團隊，並記錄華盛頓大學參與的視覺量測。

五名受試者完成 222 次配色。研究以加白才能匹配及色度位置支持色域擴張。

## 小郭逐步推理

1. 均勻非負光譜只產生單色座標的加權平均。

2. 加白使測試點往白點移動，知道份額就能反解。

3. 研究有五人、222 次匹配，還用抖動條件檢查色度是否收縮。

## 可以推到哪裡

反解越遠，誤差放大越多，個人色域也各異。

## 自己算一次

若白光佔總反應 75%，匹配座標誤差會被放大幾倍？

固定白點與份額時為 1/(1−0.75)=4 倍。

## 數值核對

以合成三刺激座標核對加白反解，白光份額 0.75 時匹配誤差放大四倍。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-007/check.py

## 來源與查閱範圍

James Fong, Hannah K. Doyle, Congli Wang, Alexandra E. Boehm, Sofie R. Herbeck, Vimal Prabhu Pandiyan, Brian P. Schmidt, Pavan Tiruveedhula, John E. Vanston, William S. Tuten, Ramkumar Sabesan, Austin Roorda, Ren Ng. Novel color via stimulation of individual photoreceptors at population scale (2025)。Science Advances。核對圖二至三的理論色域、配色與抖動對照。
https://doi.org/10.1126/sciadv.adu1052

James Fong, Hannah K. Doyle, Congli Wang, Alexandra E. Boehm, Sofie R. Herbeck, Vimal Prabhu Pandiyan, Brian P. Schmidt, Pavan Tiruveedhula, John E. Vanston, William S. Tuten, Ramkumar Sabesan, Austin Roorda, Ren Ng. Novel color via stimulation of individual photoreceptors at population scale (2025)。PubMed Central 全文。讀取配色樣本數、座標、白光修正及限制。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12007580/

Fong, James, Doyle, Hannah, Wang, Congli, Boehm, Alexandra, Herbeck, Sofie, Pandiyan, Vimal Prabhu, Schmidt, Brian, Tiruveedhula, Pavan, Vanston, John Erik, Tuten, William, Sabesan, Ramkumar, Roorda, Austin, Ng, Ren. Data from: Novel color via stimulation of individual photoreceptors at population scale (2025)。Zenodo v1。核對作者與資料典藏紀錄，供配色再分析。
https://zenodo.org/records/14015371

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-007
