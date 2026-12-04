# 事件視界望遠鏡量到 51.8 微角秒的亮環，為什麼仍需模擬才能推算銀河中心的黑洞質量？
類別: 參考資料
來源: https://doi.org/10.3847/2041-8213/ac6674
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-053
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-053/check.py
關鍵字: G09-053、亞利桑那大學參與的事件視界望遠鏡合作組、事件視界望遠鏡、Sgr-A*、黑洞陰影、廣義相對論
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

光線的臨界撞擊參數有解析解。望遠鏡看到的亮度峰還受發光電漿、散射及成像方法影響。必須用模擬校準亮環與重力半徑的關係，再配合距離估質量。

## 研究與證據

合作組署名含亞利桑那大學，校方紀錄說明當地望遠鏡與成像研究人員的參與。

合作組在 1.3 mm 得到亮環直徑 51.8±2.3 微角秒。經校準的角重力半徑中心值為 4.8 微角秒，陰影直徑估計為 48.7±7.0 微角秒。

## 小郭逐步推理

1. 將球對稱時空的能量與角動量守恆代入光線徑向方程，在轉向點消去徑向速度。 1/b²=(1−2r_g/r)/r²。

2. 代回轉向條件，乘二並除以距離便得到角直徑。 bcrit=3√3 r_g，dcrit=6√3 θ_g。

3. 非旋轉臨界角直徑約 49.88 微角秒。換用示例距離與作者角重力半徑得約 399 萬太陽質量。

## 可以推到哪裡

亮環、理想臨界曲線及事件視界各有自己的尺度。源在單次觀測中變動，也會影響靜態影像的解讀。

## 自己算一次

取 θ_g=4.8 微角秒，非旋轉模型給出的臨界角直徑是多少？

6√3×4.8 約為 49.88 微角秒。與實測亮環比較還須考慮成像校準。

## 數值核對

非旋轉臨界角直徑約 49.88 微角秒。換用示例距離與作者角重力半徑得約 399 萬太陽質量。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-053/check.py

## 來源與查閱範圍

Event Horizon Telescope Collaboration. First Sagittarius A* Event Horizon Telescope Results. I. The Shadow of the Supermassive Black Hole in the Center of the Milky Way (2022)。The Astrophysical Journal Letters。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://doi.org/10.3847/2041-8213/ac6674

Event Horizon Telescope Collaboration. First Sagittarius A* Event Horizon Telescope Results. I. The Shadow of the Supermassive Black Hole in the Center of the Milky Way（作者稿） (2023)。arXiv 2311.08680v2，年份採首版。查讀環直徑、角重力半徑與陰影校準的結果表，對讀第六篇度規檢驗的書目。以下推導非旋轉極限。
https://arxiv.org/pdf/2311.08680v2

Event Horizon Telescope Collaboration. First Sagittarius A* Event Horizon Telescope Results. VI. Testing the Black Hole Metric (2022)。The Astrophysical Journal Letters。核對篇名與書目，供比較相關方法及測量背景。
https://doi.org/10.3847/2041-8213/ac6756

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-053
