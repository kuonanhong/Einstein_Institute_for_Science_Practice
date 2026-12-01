# M87* 最亮的部分轉動了，為什麼仍能相信那個環的大小？
類別: 參考資料
來源: https://doi.org/10.1051/0004-6361/202347932
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G05-001
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G05-001/check_ring.py
關鍵字: G05-001、周界理論物理研究所／事件視界望遠鏡合作組、M87*、超長基線干涉、傅立葉取樣、黑洞成像
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

環徑和亮區方向在干涉訊號中留下不同痕跡。2018 年的環徑估計約 43.3 微角秒，亮區相對前一年轉了約 30°；單一頻帶資料也能檢查這個角尺度。

## 研究與證據

Avery Broderick 同時隸屬加拿大周界理論物理研究所及滑鐵盧大學。周界的機構報導記錄了滑鐵盧團隊在資料取得設備方面的工作。論文、跨洲觀測與影像管線屬整個 EHT 合作組。

EHT 2018 年成像分析得中位環徑 43.3 微角秒，上、下區間為 +1.5、−3.1 微角秒。相對 2017 年，最亮方向約轉動 30°。

## 小郭逐步推理

1. 把天空中的亮環想成許多發光點。某些站間距離會讓環上不同位置的訊號相消。半徑變大，第一次相消所需的基線就縮短。

2. 以 43.3 微角秒代入薄環模型，第一次相消預測在 3.65 Gλ。用 5,073 筆公開資料按基線長度分箱，3.50–3.75 Gλ 箱的中位振幅最低。

3. 若只轉動環上一塊亮斑，改變主要出現在對特定方向敏感的基線和相位。跨年比較需要同時估計方位與直徑。

## 可以推到哪裡

這個單日檢查沒有重做成像。亮區轉過的角度也不能直接當成黑洞自轉了多少。

## 自己算一次

一條基線在預測的零點仍量到訊號，可能有哪些物理與量測原因？

有亮斑或有限環寬時，各方向的相消條件會改變，振幅雜訊也會抬高底值。應比較不同方位、鄰近基線與閉合量。

## 數值核對

單日實測最低箱位在 3.50–3.75 Gλ。43.3 微角秒薄環的第一個零點為 3.646456 Gλ。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-001/check_ring.py

## 來源與查閱範圍

The Event Horizon Telescope Collaboration. The persistent shadow of the supermassive black hole of M 87. I. Observations, calibration, imaging, and analysis (2024)。Astronomy & Astrophysics 681, A79。核對摘要、2018 年校準與幾何模型段落、環徑和亮區方位的跨年比較。
https://doi.org/10.1051/0004-6361/202347932

The Event Horizon Telescope Collaboration. 2018 M87 EHT Results: Calibrated Data, 2024-D01-01 (2024)。EHT 固定 Git 資料版本。下載 4 月 21 日 HOPS、b1、10 秒的 Stokes I 表並逐列核算，資料授權 ODC-PDDL。
https://github.com/eventhorizontelescope/2024-D01-01/tree/fda41da417419fd9b54505ea3fa70a8cf6fb60ec

The Event Horizon Telescope Collaboration. First M87 Event Horizon Telescope Results. I. The Shadow of the Supermassive Black Hole (2019)。Astrophysical Journal Letters 875, L1。對讀 2017 年的環徑、能見度與輻射環解讀，作為跨年基準。
https://doi.org/10.3847/2041-8213/ab0ec7

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G05-001
