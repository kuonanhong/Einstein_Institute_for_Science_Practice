# SN 2023ixf 的早期光學亮度上升，可以單獨證明震波在濃密星周氣體中穿出嗎？
類別: 參考資料
來源: https://www.nature.com/articles/s41586-024-07116-6
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G05-008
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G05-008/check_breakout.py
關鍵字: G05-008、魏茲曼科學研究院與 SN 2023ixf 觀測合作團隊、超新星、星周介質、輻射擴散、能量預算
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

關鍵觀測是紫外到可見光的顏色顯示升溫，且發光半徑初期近乎固定。光學波段本身也可能因發射峰從遠紫外移入而變亮。

## 研究與證據

第一作者 E. A. Zimmerman、I. Irani、P. Chen 與 A. Gal-Yam 在論文列魏茲曼研究院。HST 的光譜、Swift 與地面測光由多個合作單位取得並交叉校準。

在作者採用的模型下，最初約三日明顯升溫與近定光球半徑支持震波從緻密星周物質穿出的解釋。

## 小郭逐步推理

1. 光譜顏色先約束溫度，再由絕對通量約束發光面積。高溫時若缺少紫外，這兩個量容易彼此補償。

2. 以 R≈1.9×10¹⁴ cm、vs≈8,000 km/s 算出 R/vs≈2.75 日，符合緻密星周介質使穿出延長的時間尺度。

3. 峰值光度配合該時間，量級上需要約 0.0073 個太陽質量的氣體與震波交互作用。

## 可以推到哪裡

球對稱、顏色溫度與光球速度代理量都會影響數值。對光度作全波段推估也依賴校準。

## 自己算一次

若其他輸入固定、真正震波速度比採用值大 20%，由 R/v 和 L(R/v)/v² 算得的質量如何變化？

時間乘 1/1.2，質量乘 1/1.2³≈0.579，約減少 42%。這說明速度的系統誤差會被放大。

## 數值核對

實跑公布輸入的量綱核算，穿出時間 2.74884 日、受衝擊氣體 0.007278 M☉。執行 python3 check_breakout.py。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-008/check_breakout.py

## 來源與查閱範圍

E. A. Zimmerman, I. Irani, P. Chen, A. Gal-Yam 等. The complex circumstellar environment of supernova 2023ixf (2024)。Nature 627, 759–763。核對紫外—光學觀測、作者隸屬與星周氣體解釋。
https://www.nature.com/articles/s41586-024-07116-6

E. A. Zimmerman 等. Resolving the explosion of supernova 2023ixf in Messier 101 within its complex circumstellar environment (2024)。作者稿 v2。閱讀穿出段落、黑體擬合與光譜速度方法，核算 L、R 與 vs 導出的量。
https://arxiv.org/html/2310.10727v2

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G05-008
