# 為何不能直接把兩條初始時間相除檢驗平方根律？
類別: 參考資料
來源: https://doi.org/10.1038/s41567-026-03423-z
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-027
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-027/check.py
關鍵字: G10-027、加州大學柏克萊分校、TiSe₂、激子、電荷密度波、超快光譜
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

要扣掉時間偏移，確認實際泵浦，並估背景載子的貢獻。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-027) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-027.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-027.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-027.vtt)

- 0:00 研究問題
- 0:22 研究證據
- 0:42 逐步推導
- 2:20 數值核對
- 2:40 證據限制
- 2:46 延伸研究
- 2:53 自我測驗
- 3:07 解答與來源

## 研究與證據

Zong、Lin 等的研究包含柏克萊化學系與勞倫斯柏克萊國家實驗室合作。

圖四顯示高於有序轉變仍有依泵浦強度變化的快速響應。

## 小郭逐步推理

1. 圖四擬合含約 25 fs 的常數時間，直接取比會壓低差異。

2. 忽略熱載子時，扣除偏移的時間比約為泵浦比的平方根。

3. 一般兩檔預測約 3.16，350 K 因高檔下調而變成約 2.35。

## 公式與成立條件

1. 計入光生載子

   n總=n熱+αF

   低階近似把吸收光子數轉成可移動載子數。

   條件　忽略吸收飽和。

2. 估屏蔽頻率

   ω²≈n總e²/(ε₀εᵣm*)

   集體電荷位移受到回復力，頻率隨密度平方根增加。

   條件　有效介質的長波尺度。

3. 換成反應時間

   t初−τ₀∝1/ω

   屏蔽加快可縮短空穴產生時間，圖四 d 擬合含約 25 fs 偏移。

   條件　不把偏移單獨指認為某個散射過程。

4. 取低背景極限

   R=(t低−τ₀)/(t高−τ₀)≈√(2.0/0.2)=3.162

   這是用圖四 e 常用泵浦對推得的預測，總時間比因偏移而更小。

   條件　忽略熱載子，F 單位 mJ/cm²。

5. 處理例外點

   R₃₅₀≈√(1.1/0.2)=2.345

   350 K 高檔實為 1.1，若照用 2.0 會製造額外溫度偏差。

   條件　同樣僅算低背景極限，實際熱載子會壓低比值。

## 未解與延伸問題

- 容許介電常數隨溫度變化後，仍需要多少額外的激子響應增強？（編者延伸）
- 用遠離轉變區的資料固定時間偏移，能否預測轉變附近的低泵浦極小值？（編者延伸）

## 重算範圍

已按圖四泵浦值核算兩組低背景極限比。屬模型預測，未重新擬合瞬態光譜。

低泵浦下初始時間隨溫度非單調，高泵浦下溫度依賴較弱。 作者以載子屏蔽和激子關聯解讀，仍容許晶格共同參與。

## 可以推到哪裡

簡化電漿尺度未包含完整能帶與儀器卷積。

## 自己算一次

熱載子遠多於光生載子時，比值趨近多少？

若其他參數相同，兩個分母趨同，比值接近一。

## 數值核對

已按圖四泵浦值核算兩組低背景極限比。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-027/check.py

## 來源與查閱範圍

Alfred Zong, Sheng-Chih Lin 等. Short-range excitonic correlations and enhanced excitonic susceptibility in 1T-TiSe2 (2026)。Nature Physics 期刊論文。讀短程關聯與轉變附近的響應增強。
https://doi.org/10.1038/s41567-026-03423-z

UC Berkeley. Study Catches a Quantum Material Transforming in Real Time, Revealing What Drives Its Shift (2026)。機構研究介紹。核對柏克萊團隊與超快吸收方法。
https://vcresearch.berkeley.edu/news/study-catches-quantum-material-transforming-real-time-revealing-what-drives-its-shift

Zong, Alfred 等. Data from: Core-level signature of long-range density-wave order and short-range excitonic correlations probed by attosecond broadband spectroscopy (2026)。作者公開資料紀錄。Dryad 題名沿用研究早期表述，可循資料核對吸收曲線。
https://doi.org/10.5061/dryad.cc2fqz6n8

Alfred Zong, Sheng-Chih Lin 等. Short-range excitonic correlations and enhanced excitonic susceptibility in 1T-TiSe2 (2026)。期刊全文。查圖四 d、e 的時間偏移、兩種泵浦與 350 K 例外。
https://www.nature.com/articles/s41567-026-03423-z.pdf

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-027
