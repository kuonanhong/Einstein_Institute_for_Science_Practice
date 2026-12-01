# 三個電荷態測同一個電子捕獲 Q 值，哪些誤差能靠平均縮小？
類別: 參考資料
來源: https://www.nature.com/articles/s41567-024-02461-9
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G04-013
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G04-013/check_q_value.py
關鍵字: G04-013、馬克斯普朗克核物理研究所／海德堡大學與 PENTATRAP 團隊、離子阱、原子質量、微中子、不確定度
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

各次量測獨立的誤差可由加權平均縮小。若一份電子結構校正讓所有電荷態一起偏移，這部分不確定度要保留在最終結果。

## 研究與證據

Christoph Schweiger 等作者隸屬海德堡的馬克斯普朗克核物理研究所。海德堡大學理論物理所的 Martin Braß、Maurits Haverkort 等人參與原子結構分析，合作團隊聯合發表。

三個電荷態經電子結構校正後，作者報告電子捕獲的中性原子質量差 2863.2±0.6 eV/c²。

## 小郭逐步推理

1. 彭寧阱在同一磁場中比較離子的迴旋頻率。兩種離子的電荷相同，頻率比把質量差轉為一個接近 1 的精密比值。

2. 為了求出中性原子質量差，每個電荷態要分別補回 Ho 與 Dy 移除電子所需的總能量差，各列校正後才可合併。

3. 對校正後的向量 q，用共變異數矩陣 V 計算最佳線性無偏平均，權重與 V⁻¹1 成正比。由論文表列值重算得到 2863.23051 eV，合併不確定度 0.58585 eV。

## 可以推到哪裡

Q 值為電子捕獲能譜的端點標尺。由端點附近的譜形推斷微中子質量，還需要探測器響應與原子終態模型。

## 自己算一次

若額外加入一個獨立於既有誤差、三次共用的 0.50 eV 偏移不確定度，總不確定度是多少？

約 0.77 eV。共用偏移隨所有輸入一起移動，合併結果承受完整的 0.50 eV，故取 √(0.58585²+0.50²)。此數字是卡片的假設練習。

## 數值核對

執行 python3 check_q_value.py 可由表列值重算三項電子校正，以及 2863.23051±0.58585 eV 的合併結果。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-013/check_q_value.py

## 來源與查閱範圍

Christoph Schweiger, Martin Braß, Vincent Debierre, Klaus Blaum 等. Penning-trap measurement of the Q value of electron capture in ¹⁶³Ho for the determination of the electron neutrino mass (2024)。Nature Physics，已同儕審查。核對研究團隊、實驗目的、出版日期、表 1 和最終能量。
https://www.nature.com/articles/s41567-024-02461-9

Christoph Schweiger 等. Penning-trap measurement of the Q-value of the electron capture in ¹⁶³Ho for the determination of the electron neutrino mass (2024)。作者稿 v1。核對式 (1)、三模頻率、表 1、表 2 和式 (4) 的合併方式。
https://arxiv.org/pdf/2402.06464v1

Max Planck Institute for Nuclear Physics. PENTATRAP (null)。研究所實驗設施。核對量測設施與機構關係。
https://www.mpi-hd.mpg.de/mpi/en/research/scientific-divisions-and-groups/stored-and-cooled-ions/research/pentatrap

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G04-013
