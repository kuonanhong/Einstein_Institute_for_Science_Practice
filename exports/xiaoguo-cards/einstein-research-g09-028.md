# J0107a 的氣體流入率與恆星形成率接近，為什麼仍難判定中心能長期維持星暴？
類別: 參考資料
來源: https://doi.org/10.1038/s41586-025-08914-2
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-028
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-028/check.py
關鍵字: G09-028、東京大學、星系動力學、J0107a、角動量、ALMA、恆星形成
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

作者的中央估計恰好能供應星暴，但可容納的流入率範圍也包含供應不足。能維持多久還取決於外流、恆星回饋與原有庫存。

## 研究與證據

論文署名的Kotaro Kohno來自東京大學天文學教育研究中心及早期宇宙研究中心。第一作者 Huang 署名日本國立天文台與名古屋大學。

團隊用近紅外與中性碳分布估計勢及氣體權重，棒區淨引力矩支持向內輸運。

## 小郭逐步推理

1. 先依氣體的位置加權棒施加的力矩，判斷它是否失去角動量。

2. 把淨漂移換成每年跨過環帶的質量，作者估計為 579 個太陽質量。

3. 暫時只扣每年約 500 個太陽質量的恆星形成，餘額在流入率兩端為 −95 和 +267。

## 可以推到哪裡

瞬時流率難以指定星暴壽命，還得追蹤同一區域的氣體庫存。

## 自己算一次

若另有每年 100 個太陽質量的外流，回饋先略去，中央估計的收支是多少？

579 − 500 − 100 = −21 個太陽質量／年。此時庫存會下降。

## 數值核對

核對棒區質量收支的中央值與上下端點

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-028/check.py

## 來源與查閱範圍

Shuo Huang, Ryohei Kawabe, Hideki Umehata, Kotaro Kohno, Yoichi Tamura, Toshiki Saito. Large gas inflow driven by a matured galactic bar in the early Universe (2025)。Nature 原始研究。核對作者稿前兩節、圖 2 的力矩說明、含誤差的流入率與棒區恆星形成率。
https://doi.org/10.1038/s41586-025-08914-2

Shuo Huang, Ryohei Kawabe, Hideki Umehata, Kotaro Kohno, Yoichi Tamura, Toshiki Saito. Large gas inflow driven by a matured galactic bar in the early Universe (2025)。同篇作者稿。讀圖 2 前後的角動量、氣體面密度與質量流率，注意摘要將數值取整。
https://arxiv.org/abs/2511.16078

日本國立天文台. ALMA Measures Evolution of Monster Barred Spiral Galaxy (2025)。機構說明。比對 ALMA 的氣體示蹤與 JWST 恆星棒形態，各自提供不同資訊。
https://www.nao.ac.jp/en/news/science/2025/20250522-alma.html

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-028
