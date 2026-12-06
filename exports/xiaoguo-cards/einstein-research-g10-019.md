# 如何讓強照射行星保有可見氣體？
類別: 參考資料
來源: https://doi.org/10.3847/2041-8213/ae9743
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-019
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-019/check.py
關鍵字: G10-019、史丹佛大學、岩漿海、大氣逃逸、系外行星、潮汐
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

熔體儲存並持續釋氣，讓小氣庫在逃逸時仍有補給。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-019) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-019.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-019.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-019.vtt)

- 0:00 研究問題
- 0:22 研究證據
- 0:39 逐步推導
- 2:13 數值核對
- 2:36 證據限制
- 2:39 延伸研究
- 2:48 自我測驗
- 3:01 解答與來源

## 研究與證據

Nguyen 與 Schaefer 等在史丹佛研究行星內部與大氣的耦合演化。

耦合模型預測熱端補氣與冷端低逃逸之間有稀薄大氣帶。

## 小郭逐步推理

1. 岩漿把揮發物分配在熔體與大氣兩個庫中。

2. 凝固若碰上高能輻照強的時段，集中釋氣可讓更多庫存暴露。

3. 比較行星時要同時對齊熔融史和高能曝曬史。

## 公式與成立條件

1. 消去內部交換

   Ȧ=Q−L，Ṁ=−Q

   淨釋氣 Q 改變暴露在外的比例，相加後相消。

   條件　固體與熔體合併為內庫。

2. 記錄曝曬史

   f=f₀ min[1,(t/s)^β]

   飽和期後比例下降，M 與 G 星代表值同為 β=−1.23。

   條件　t>0，依作者代表星型。

3. 無因次積分

   J(T)=∫f dt/f₀=s[1+((T/s)^(1+β)−1)/(1+β)]

   在 s 分段，後段換元 t/s。

   條件　T≥s 且 β≠−1。

4. 對照星型

   J_M(5)/J_G(5)≈6.55

   代入 1 與 0.1 Gyr，得到高能比例累積的差距。

   條件　5 Gyr 是比較窗，未乘總光度。

5. 接回逃逸

   L≈ηπR³F_XUV/(GMₚ)

   以截獲功率乘效率 η，除以單位質量束縛能。大氣供應不足時這個估算會失準。

   條件　教學能量限制式，固定半徑且忽略潮汐位勢修正。

## 未解與延伸問題

- 用同齡行星系同時約束兩個邊界，能否分離初始庫存與潮汐加熱？（編者延伸）
- 若凝固晚於高能飽和期，邊界對溶解度定律的依賴會減弱嗎？（編者延伸）

## 重算範圍

已積分作者稿式一至四的比例歷史，採五十億年比較窗。未重跑行星演化。

作者對 M、G 型代理星採相同飽和比例 0.001，飽和時間相差十倍。 這組參數未涵蓋星型內散布。

## 可以推到哪裡

可見氣體不等於高總留存率。

## 自己算一次

為何積分 f 還不能算每平方米吸收能量？

須逐時乘總光度再除以軌道球面積，另處理吸收率。

## 數值核對

已積分作者稿式一至四的比例歷史，採五十億年比較窗。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-019/check.py

## 來源與查閱範圍

Barron K. Nguyen, Laura K. Schaefer 等. An Evolving Cosmic Shoreline and Sandbar Bounding the Rocky Airless Valley (2026)。The Astrophysical Journal Letters 期刊論文。讀兩道邊界及潮汐維持熔融的條件。
https://doi.org/10.3847/2041-8213/ae9743

Stanford University. Why some planets have theory-defying atmospheres - Stanford Doerr School of Sustainability (2026)。機構研究介紹。核對團隊及岩漿海解釋。
https://sustainability.stanford.edu/news/why-some-planets-have-theory-defying-atmospheres/

Barron K. Nguyen, Laura K. Schaefer 等. An Evolving Cosmic Shoreline and Sandbar Bounding the Rocky Airless Valley (2026)。作者稿。查式一至四的飽和比、持續時間與衰減指數。
https://arxiv.org/html/2608.23912v1

Kevin J. Zahnle, David C. Catling. The Cosmic Shoreline: The Evidence that Escape Determines which Planets Have Atmospheres, and What This May Mean for Proxima Centauri B (2017)。ApJ 前期研究。對照單一經驗邊界的觀測動機。
https://doi.org/10.3847/1538-4357/aa6e80

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-019
