# 41 座海底站組成 820 對，如何檢驗同水深站的長週期溫度是否同步？
類別: 參考資料
來源: https://doi.org/10.1007/s10872-025-00770-y
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-031
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-031/check.py
關鍵字: G09-031、東京大學、南海海槽、DONET、海底測溫、頻譜、同相
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

先把各站限制在相同的慢變頻帶，再比較深度相近與水平距離相近的站對。研究發現深度較接近的測站往往更同步。

## 研究與證據

東京大學生產技術研究所 Yusuke Yokota 與日本防災科學技術研究所 Tomohiro Inoue、Tatsuya Kubota 共同分析海底溫度。

研究選用 2017 年 9 月至 2019 年 8 月間 41 站資料，分析 25–120 日變動。

## 小郭逐步推理

1. 41 站共有 820 對，任一站會重複出現 40 次。

2. 研究聚焦 25 到 120 日，能檢查沿大陸坡的共同變化。

3. 要判斷是否有傳播方向，可再估不同頻率的相位隨距離變化。

## 可以推到哪裡

820 對共享測站，信賴區間需處理這種依賴，也要考慮慢變時間序列的自相關。

## 自己算一次

留出一整站後，訓練資料剩幾對？

剩 40×39/2=780 對。少掉的 40 對全都涉及那一站。

## 數值核對

核對測站組合數、頻率範圍與名義格距

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-031/check.py

## 來源與查閱範圍

Tomohiro Inoue, Yusuke Yokota, Tatsuya Kubota. In-phase variation along the Nankai trough in the ocean bottom temperature records of DONET (2025)。Journal of Oceanography（2025 線上，2026 卷期） 原始研究。核對期刊方法、圖 4 頻帶、第 3.2 節測站配對數及相關性的空間依賴。
https://doi.org/10.1007/s10872-025-00770-y

NIED. NIED DONET (null)。資料入口。測網資料識別碼。研究使用的特定溫度通道與申請方式仍須向提供者確認。
https://doi.org/10.17598/NIED.0008

P. D. Welch. The use of fast Fourier transform for the estimation of power spectra: A method based on time averaging over short, modified periodograms (1967)。延伸論文。對照分段平均週期圖的估計原理。
https://doi.org/10.1109/TAU.1967.1161901

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-031
