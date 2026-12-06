# 為何 175 輪和 54 輪都合理？
類別: 參考資料
來源: https://doi.org/10.1126/science.aeh7535
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-016
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-016/check.py
關鍵字: G10-016、史丹佛大學、聲子、量子躍遷、非破壞量測、Ramsey
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

前者用孤立壽命，後者用持續讀取時的有效壽命。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-016) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-016.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-016.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-016.vtt)

- 0:00 研究問題
- 0:20 研究證據
- 0:40 逐步推導
- 2:09 數值核對
- 2:30 證據限制
- 2:34 延伸研究
- 2:42 自我測驗
- 2:57 解答與來源

## 研究與證據

Makihara 等署名史丹佛，利用超導量子位元追蹤機械模式。

相鄰峰相差 328 kHz，孤立模式壽命約 2.1 ms。

## 小郭逐步推理

1. 每顆聲子使量子位元頻率偏移 328 kHz，等約 1.52 μs 可區分奇偶。

2. 讀出與重設把一輪拉長至約 12 μs。

3. 孤立時 2.1 ms 容納約 175 輪，連讀時 649 μs 只容納約 54 輪。

## 公式與成立條件

1. 相位記帳

   H/ℏ=χnσz

   兩個量子位元本徵值相反，所以相對相位每秒增加 2χn。

   條件　在旋轉框架忽略交換激發。

2. 投影

   P奇(n)=sin²(χnt)

   第二個旋轉把相位差轉回兩能階人口。

   條件　零相位映到偶數通道。

3. 設定等待時間

   tπ=1/(2×328 kHz)≈1.524 μs

   此時 n 與 n+2 完全同像，須靠低佔據先驗才能辨識單聲子。

   條件　色散位移對 n 線性。

4. 計入讀取與重設

   N₀=2100/12=175

   完整循環比自由進動長，用孤立壽命得到理想循環數。

   條件　取約 12 μs 固定間距。

5. 加入量測作用

   N讀=649/12≈54.1，p離開=1−exp(−12/649)

   連讀的有效時間只容納約五十四輪。每輪的條件衰減機率約 1.83%。

   條件　單指數近似，未計回跳和誤讀。

## 未解與延伸問題

- 改變查詢間距，能否由總衰減率對查詢頻率的截距分離本徵損失？（編者延伸）
- 加入 n=2 的隱馬可夫態後，留出軌跡對短停留事件的預測如何改變？（編者延伸）

## 重算範圍

已核算表 S1 與圖 S6 尺度，尚未重估軌跡。

重複量測時有效壽命約 649 μs，作者展示個別軌跡。 奇偶軌跡不能單獨排除兩顆同時變化。

## 可以推到哪裡

循環數是時間比，不能當作保真度。

## 自己算一次

若在等待窗中有兩顆聲子一起消失，理想讀出會變嗎？

不會，差兩顆的相對相位多 2π。

## 數值核對

已核算聲子奇偶等待時間、兩種壽命的循環數及指數近似。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-016/check.py

## 來源與查閱範圍

Takuma Makihara, Erik Szakiel 等. Quantum jumps of sound (2026)。Science 期刊論文。讀量子躍遷的軌跡、態製備及非破壞程度。
https://doi.org/10.1126/science.aeh7535

Stanford University. Researchers observe first real-time quantum jump in sound (2026)。機構研究介紹。核對史丹佛團隊與聲學共振器。
https://news.stanford.edu/stories/2026/09/first-real-time-quantum-jump-sound

Makihara, Takuma 等. Data and Code for "Quantum Jumps of Sound" (2026)。作者公開資料紀錄。查原始軌跡、處理程式與實驗參數。
https://doi.org/10.5281/zenodo.20944616

Takuma Makihara, Erik Szakiel 等. Quantum jumps of sound (2026)。作者稿含補充材料。對照表 S1、圖四與圖 S6 的頻移、讀取週期和有效壽命。
https://arxiv.org/pdf/2610.10714

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-016
