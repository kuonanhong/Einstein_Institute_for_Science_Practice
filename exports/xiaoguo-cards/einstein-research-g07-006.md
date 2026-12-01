# 一張室溫薄膜可以有幾百萬個熱聲子，怎麼還能讓光的噪聲比散粒噪聲低？
類別: 參考資料
來源: https://www.nature.com/articles/s41586-023-06997-3
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G07-006
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G07-006/check_ringdown.py
關鍵字: G07-006、洛桑聯邦理工學院（EPFL）、量子光機、室溫薄膜、光學壓縮、散粒噪聲、機械品質因數
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

量測選取的是出射光的一個正交分量。光的振幅漲落先推動薄膜，薄膜位移又改變光的相位，於是同一個噪聲出現在兩條路徑。適當角度的投影把相關部分抵銷，與此方向垂直的正交分量可以有更大的噪聲。

## 研究與證據

Guanhao Huang、Alberto Beccari、Nils Johan Engelsen、Tobias Kippenberg 在 EPFL 參與此研究，四人亦署名發布原始量測與分析筆記本。

35 個量測設定與 3 個圖示頻帶的完整公開掃描中，最低平均比值是 1270 mV 設定的 0.778096693。離線重算此點得 22.190331% 或 1.089664 dB，與圖 3d 的 22.2% 及 1.09 dB 分別相差 −0.009669 個百分點及 −0.000336 dB。

## 小郭逐步推理

1. 室溫與 1.16 MHz 對應約 530 萬個熱聲子。要使用光與薄膜之間的相關，首先得抑制其他振動模式和光腔鏡面本身的噪聲。

2. 把輸出光的振幅與相位組成二維共變異矩陣。非零交叉項使最小本徵值可以低於沿某個原坐標軸觀察到的方差。

3. 在原始資料的最佳設定下，以同條件散粒噪聲與暗噪聲校準得到功率比 0.77810，表示該分量比參考降低約 22.19%。若要判定機械本身的狀態，還需要條件估計或旁帶量測。

## 可以推到哪裡

壓縮百分比指所選光場分量、頻帶與讀出條件。機械熱占據數、條件態純度及自由衰減 Q 分別屬於不同的觀測或推斷。

## 自己算一次

若散粒噪聲歸一為 1，某一光場分量的功率譜平均為 0.80，應報多少壓縮？能由這個數字算出薄膜溫度嗎？

降幅是 1−0.80=20%，即 −10 log₁₀(0.80)≈0.97 dB。薄膜溫度還需要機械響應與占據數的獨立資訊，單一光場分量的譜不足以決定。

## 數值核對

由三條頻譜的 215 個頻點重算 22.190331%（1.089664 dB）壓縮；由 6,867 個振幅點另得 Q=1.91647×10⁸，表列與圖 1d 標值之差。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G07-006/check_ringdown.py

## 來源與查閱範圍

Guanhao Huang, Alberto Beccari, Nils Johan Engelsen, Tobias J. Kippenberg. Room-temperature quantum optomechanics using an ultralow noise cavity (2024)。Nature 626, 512–516。核對圖 1d 與 3d、熱浴占據、噪聲校準、光場量測及機構隸屬。
https://www.nature.com/articles/s41586-023-06997-3

Guanhao Huang, Alberto Beccari, Nils Johan Engelsen, Tobias Kippenberg. Data set for “Room-temperature quantum optomechanics using an ultra-low noise cavity” (2024)。Zenodo v1，CC BY 4.0，含原始資料與處理程式。已核對整包 MD5、圖 1 與圖 3 筆記本、原始譜窗及頻率標頭。
https://zenodo.org/records/10040032

Yi Xia, Guanhao Huang, Alberto Beccari 等. Motional Sideband Asymmetry of a Solid-State Mechanical Resonator at Room Temperature (2025)。Physical Review Letters 134, 073602。EPFL 後續研究，以雙同調偵測觀察運動旁帶不對稱。作為延伸研究問題的出處。
https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.134.073602

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G07-006
