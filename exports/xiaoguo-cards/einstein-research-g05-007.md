# HH 111 的原恆星包層在 600 au 處轉得很慢。報告中的「95%」是剩餘還是損失？
類別: 參考資料
來源: https://doi.org/10.3847/2041-8213/ae2272
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G05-007
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G05-007/check_rotation.py
關鍵字: G05-007、中央研究院天文及天文物理研究所（ASIAA）與合作者、磁制動、原恆星盤、角動量、ALMA
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

用同一半徑的外包層守恆預測作分母，轉速約剩 5%、下降約 95%。這項量測支持過渡區輸送角動量。

## 研究與證據

第一作者林雋恒同時列國立臺灣師範大學、中研院天文所與 TARA；李景輝及多位合作者亦列中研院天文所。量測由 ALMA 提供。

採正文的近似數字，600 au 處速度約為外包層守恆外推的 4.5%，與作者所述「約剩 5%」相符。

## 小郭逐步推理

1. 把外包層的 j₀≈1333 au km/s 除以 600 au，得到參照速度 2.22 km/s。

2. 將正文低谷約 0.1 km/s 除以 2.22，得到 0.045，再求補數才是下降比例。

3. C¹⁸O 譜線約束的是速度結構。磁場需要提供足夠轉矩，偏振與其他譜線是後續獨立檢驗。

## 可以推到哪裡

同文的取整模型參數給剩約 10%；兩者足以區分強烈減速與只減速 5%，尚不足以把低谷深度當成精確測量。

## 自己算一次

若同一物質在 600 au 仍保有 95% 的外包層角動量，預期方位速度約是多少？

0.95×(1333/600)≈2.11 km/s，遠高於報告的約 0.1 km/s。

## 數值核對

已用 Python 3 核算角動量守恆基準、缺口百分比與端點指數。執行 python3 check_rotation.py。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-007/check_rotation.py

## 來源與查閱範圍

Jyun-Heng Lin, Chin-Fei Lee, Zhi-Yun Li 等. The Rotation Dip in the Envelope–Disk Transition of HH 111: Evidence for Magnetic Braking (2025)。The Astrophysical Journal Letters，2025 年出版。核對出版紀錄、研究天體、譜線與結論。
https://doi.org/10.3847/2041-8213/ae2272

Jyun-Heng Lin 等. The Rotation Dip in the Envelope-Disk Transition of HH 111: Evidence for Magnetic Braking (2025)。作者稿 v1。已核讀式 (4)–(12)、圖 3–4、III.3–5 與 IV 節的百分比及近似參數。
https://arxiv.org/html/2511.15309v1

Academia Sinica Institute of Astronomy and Astrophysics. ALMA Observes Magnetic Braking during Star Formation for the First Time (2026)。中研院天文所研究介紹。核對研究歸屬及圖說；正文對 95% 的表述與原作者稿並列核查。
https://press.asiaa.sinica.edu.tw/ASIAA_TAIWAN_News/260203

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G05-007
