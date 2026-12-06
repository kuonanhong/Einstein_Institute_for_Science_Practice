# 6.8 fs 能直接當作電子相干壽命嗎？
類別: 參考資料
來源: https://doi.org/10.1038/s41567-026-03360-x
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-017
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-017/check.py
關鍵字: G10-017、史丹佛大學、阿秒、電荷遷移、光譜、退相干
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

只能作為該模型的包絡尺度，還需排除人口轉移和譜峰漂移。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-017) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-017.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-017.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-017.vtt)

- 0:00 研究問題
- 0:23 研究證據
- 0:40 逐步推導
- 2:07 數值核對
- 2:29 證據限制
- 2:34 延伸研究
- 2:40 自我測驗
- 2:52 解答與來源

## 研究與證據

Driver 等列 Stanford PULSE、SLAC 與史丹佛應用物理等合作單位。

計算的氧端空穴變化與氧邊下方吸收有相似結構。

## 小郭逐步推理

1. 突然游離留下相干疊加，氧端吸收對局部空穴敏感。

2. 即使總人口不變，譜峰移出 523–529 eV 也會讓積分下降。

3. 原文擬合的 6.8 fs 包絡約 4.71 fs 減半，還需分能區檢查機制。

## 公式與成立條件

1. 建立離子波包

   ρᵢⱼ(t)=ρᵢⱼ(0)exp[−i(Eᵢ−Eⱼ)t/ℏ]

   突發游離容許不同能量的分量累積相對相位。

   條件　先凍結核並忽略衰減。

2. 投影到氧

   hO=Tr(ρĥO)

   氧端空穴算符的非對角元決定哪些拍頻可見。

   條件　選定一致的局域投影。

3. 限制能窗

   S=∫₅₂₃⁵²⁹ σ(E,t)dE

   峰位平移 δE 時，一階變化為兩端譜高之差乘 δE，人口固定也會變。

   條件　能量單位 eV，峰形平滑。

4. 加入雙電荷通道

   σ=w₁σ₁+w₂σ₂

   不同電荷態可在相同能區貢獻訊號。

   條件　電荷扇區間無可觀測干涉。

5. 讀出後段時間尺度

   A(t)/A(0)=exp(−t/6.8 fs)

   圖四的經驗包絡在 4.71 fs 減半，於 5 fs 餘約 48%。

   條件　只演算包絡，未卷積或加入背景，時間零點取模型原點。

## 未解與延伸問題

- 平移能窗邊界後，衰減常數是否跟著邊界譜高差改變？（編者延伸）
- 同步擬合單、雙陽離子貢獻，純退相干模型能否預測未參與擬合的能量區？（編者延伸）

## 重算範圍

只核算原文包絡的半衰與振幅，未重新擬合量測。

作者以第三至第九個延遲點替 ADC 計算估計 6.8 fs 的衰減尺度。 不同機制可產生近似指數衰減。

## 可以推到哪裡

有限能窗及儀器響應會改變擬合。

## 自己算一次

如何用能窗測試剛性峰移？

移動兩端，檢查訊號變化是否隨邊界譜高差反號。

## 數值核對

已核算圖四經驗衰減項的半衰時間與五飛秒殘餘幅度。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-017/check.py

## 來源與查閱範圍

Taran Driver, Zhaoheng Guo 等. Attosecond response of molecules to impulsive ionization (2026)。Nature Physics 期刊論文。對照局域吸收與離子態計算。
https://doi.org/10.1038/s41567-026-03360-x

Stanford University. Researchers make movie of the first steps in a chemical reaction (2026)。機構研究介紹。核對 PULSE 與合作分工。
https://news.stanford.edu/stories/2026/08/movie-first-steps-chemical-reaction

Taran Driver 等. trXAS Measurement Outer Products and Example Computer Code (2026)。作者公開資料紀錄。提供量測外積與範例程式，核對可重建的處理層次。
https://doi.org/10.6084/m9.figshare.31847485

Taran Driver, Zhaoheng Guo 等. Attosecond response of molecules to impulsive ionization (2026)。機構典藏全文。讀圖二的 523–529 eV 窗與圖四後段延遲擬合。
https://escholarship.org/content/qt9042s753/qt9042s753.pdf

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-017
