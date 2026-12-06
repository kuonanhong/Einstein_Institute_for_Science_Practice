# 兩階平台相差約半微安，如何檢驗它們是否對應相同的每週期輸運電荷？
類別: 參考資料
來源: https://doi.org/10.1103/p1nh-f6gn
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-039
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-039/check.py
關鍵字: G10-039、大阪大學、NbSe₃、Shapiro階梯、表面聲波、相位鎖定
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

兩階各自除以階數及 296 MHz，都得到約 1.69 飛庫侖。這支持整數同步的尺度，沒有單獨識別驅動來源。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-039) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-039.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-039.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-039.vtt)

- 0:00 研究問題
- 0:22 研究證據
- 0:38 逐步推導
- 2:11 數值核對
- 2:41 證據限制
- 2:47 延伸研究
- 2:55 自我測驗
- 3:10 解答與來源

## 研究與證據

大阪大學物理團隊藤原浩司、高田真太郎、新見康洋等研究 NbSe₃ 的集體輸運。

圖 3 在 296 MHz 附近顯示約 0.5 與 1 μA 的前兩階平台。

## 小郭逐步推理

1. 積分微分電阻

2. 扣普通電流

3. 比較每圈電荷

## 公式與成立條件

1. 重建電壓

   V(I)−V(0)=∫₀ᴵ(dV/dI′)dI′

   從微分曲線回到輸運特性。

   條件　準靜態單值掃描

2. 扣除普通通道

   I_c=I−GₙV

   以線性普通電導為近似，留下集體電流。

   條件　Gₙ 在分析範圍內穩定

3. 定義相位輸運

   I_c=Q⟨φ̇⟩/(2π)

   每一完整相位週期輸送 Q。

   條件　無長期電荷堆積

4. 施加同步

   φ(t+1/f)−φ(t)=2πn

   平均相位速度鎖定，故 Iₙ=nfQ。

   條件　整數週期鎖定

5. 交叉檢查

   Q₁=I₁/f，Q₂=I₂/(2f)

   兩個近似平台皆給約 1.69 fC。這是整個活動截面的有效量。

   條件　圖示中心值，未估鏈數

## 未解與延伸問題

- 若將橫軸換成獨立校準的應變振幅，不同樣品的階寬極小值能否重合？（編者延伸）
- 用多頻率資料聯合估 Q，偏離線性是否和活動截面變化同步？（編者延伸）

## 重算範圍

已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。

聲波與直接交流驅動的階寬功率依賴不同，部分聲波階寬接近消失。 平台位置本身不足以排除寄生電場或加熱。

## 可以推到哪裡

切勿把整個截面的有效電荷直接當單一載子電荷。

## 自己算一次

若頻率提高一成且同步和活動截面不變，階距怎麼變？

隨頻率提高一成，階寬則還受驅動強度影響。

## 數值核對

由圖 2、3 近似值核算聲功率比例與兩階有效電荷。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-039/check.py

## 來源與查閱範圍

Koji Fujiwara, Takuya Kawada, Natsumi Nikaido, Jihoon Park 等. Observation of Shapiro Steps in the Charge Density Wave State Induced by Strain on a Piezoelectric Substrate (2025)。Physical Review Letters 原始研究。核對圖 2 功率與共振頻率、圖 3 集體電流平台及圖 4 的功率依賴。
https://doi.org/10.1103/p1nh-f6gn

大阪大學. 音波が誘起する量子化電流 - ResOU (2025)。校方研究說明。大阪大學物理團隊藤原浩司、高田真太郎、新見康洋等研究 NbSe₃ 的集體輸運。
https://resou.osaka-u.ac.jp/ja/research/2025/20251217_1

Koji Fujiwara, Takuya Kawada, Natsumi Nikaido, Jihoon Park 等. arXiv 2511.09888 · 聲波如何把電荷密度波鎖在電流平台 (2025)。同篇作者稿。與主文同一研究，供定位公式與圖表。核對圖 2 功率與共振頻率、圖 3 集體電流平台及圖 4 的功率依賴。
https://arxiv.org/pdf/2511.09888

S. Shapiro. Josephson Currents in Superconducting Tunneling: The Effect of Microwaves and Other Observations (1963)。延伸論文。比較相位鎖定在不同物理系統中對應的量測量。
https://doi.org/10.1103/PhysRevLett.11.80

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-039
