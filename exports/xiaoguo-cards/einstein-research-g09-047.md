# AD Leo 的射電暴每秒漂移約 8 GHz，怎麼把這個速率換成磁場結構的長度尺度？
類別: 參考資料
來源: https://doi.org/10.1126/sciadv.adw6116
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-047
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-047/check.py
關鍵字: G09-047、北京大學地球與空間科學學院及 FAST 合作團隊、FAST、AD-Leo、恆星黑子、電子迴旋脈澤
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

若訊號追蹤局部電子迴旋頻率，頻率的相對漂移就是磁場的相對變化率。除以沿磁場梯度的速度即可估空間梯度。速度與諧波假設都要寫明。

## 研究與證據

Zhang、Tian 等列北京大學地球與空間科學學院。團隊分析活躍紅矮星 AD Leo 的射電動態譜。

FAST 在 1.0–1.5 GHz 觀測到毫秒級快速漂移結構。作者在其源運動模型下推得磁場尺度高度小於恆星半徑的 0.15，支持局部強磁結構。

## 小郭逐步推理

1. 在 SI 制下將角頻率除以 2π 得每秒圈數。 νB=eB/(2πmₑ)。

2. 頻率與場強成正比，比例常數在微分後消去。 d ln ν/dt=v d ln B/ds。

3. 基頻場強約 357–536 G。取 1.25 GHz 和示例速度，得到沿路徑尺度約 4688 km。

## 可以推到哪裡

不同諧波會改變場強。若傳播延遲改寫時間軸，或同時看到不同發射區，單一移動源的梯度換算會偏移。

## 自己算一次

若訊號來自二次諧波，推回的磁場與相對梯度各怎麼變？

場強減半。只要諧波階數沿路徑固定，對數梯度不變。

## 數值核對

基頻場強約 357–536 G。取 1.25 GHz 和示例速度，得到沿路徑尺度約 4688 km。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-047/check.py

## 來源與查閱範圍

Jiale Zhang, Hui Tian, Stefano Bellotti 等. Starspots as the origin of ultrafast drifting radio bursts from an active M dwarf (2025)。Science Advances。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://doi.org/10.1126/sciadv.adw6116

Jiale Zhang, Hui Tian, Stefano Bellotti 等. Starspots as the origin of ultrafast drifting radio bursts from an active M dwarf（作者稿） (2025)。arXiv 2510.17547v1，年份採首版。讀電子迴旋頻率關係、動態譜漂移及尺度高度與偶極場比較。
https://arxiv.org/pdf/2510.17547v1

Jiale Zhang 等. Fine structures of radio bursts from flare star AD Leo with FAST observations (2023)。arXiv 首版。延伸對讀。對照較早的 AD Leo 動態譜研究與時間解析度。
https://arxiv.org/abs/2306.00895

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-047
