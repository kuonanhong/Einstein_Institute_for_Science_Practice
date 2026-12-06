# 滑動四年窗連續出現鎖固變化，需要幾次獨立觀測才能支持？
類別: 參考資料
來源: https://doi.org/10.1186/s40623-026-02472-1
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-031
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-031/check.py
關鍵字: G10-031、東京大學、GNSS-A、滑移虧損、逆問題、時間相關
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

共享的年份可以給斜率相反的權重。等距示例中隔兩窗甚至負相關，不能把八張圖當作八次獨立確認。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-031) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-031.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-031.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-031.vtt)

- 0:00 研究問題
- 0:21 研究證據
- 0:37 逐步推導
- 2:12 數值核對
- 2:39 證據限制
- 2:45 延伸研究
- 2:53 自我測驗
- 3:08 解答與來源

## 研究與證據

東京大學生產技術研究所 Yokota 等分析日本陸上與海底定位資料。

研究辨認持續鎖固區，也報告部分區域隨時間改變。

## 小郭逐步推理

1. 寫出斜率權重

2. 形成跨窗協方差

3. 再估界面變化

## 公式與成立條件

1. 分離截距

   wᵢ=(tᵢ−t̄)/Σ(tⱼ−t̄)²

   線性迴歸先將時間中心化，斜率不受位置原點影響。

   條件　等權且含截距

2. 排列時間窗

   Wₖ,ₖ:ₖ₊₄=(−3,−1,1,3)/10

   每年移一格，其餘補零。

   條件　四筆年度代表位置的教學設定

3. 算跨窗相關

   r_h=Σwᵢwᵢ₊ₕ/Σwᵢ²

   同一誤差落在早端與晚端時會給負乘積。

   條件　年度誤差白且同方差

4. 比較速度差

   Var(vₖ₊₁−vₖ)=2σᵥ²(1−r₁)

   忽略相關會錯算變化的不確定度。

   條件　各窗邊際方差相同

5. 傳遞到界面

   ŝ=argmin[(v−Gs)ᵀCᵥ⁻¹(v−Gs)+λ∥Ds∥²]

   聯合排列各窗資料，D 控制空間粗糙度。可比較保留跨窗項前後的差異。

   條件　示意線性反演，Cᵥ 可逆且 λ 固定

## 未解與延伸問題

- 將每站實測日期放入 W，哪些相鄰窗差異在共同噪音下仍顯著？（編者延伸）
- 移除一排海底站後，深部持續鎖固區是否仍與早期靜態結果重合？（編者延伸）

## 重算範圍

已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。

十一年資料產生八個四年窗。相鄰窗共享三年，但共享比例並不等於斜率相關。 下面的相關數字來自教學取樣，未估作者測站噪音。

## 可以推到哪裡

白噪音示例沒有納入海況、觀測中斷或震後位移。

## 自己算一次

相鄰窗共享四分之三資料，為何相關只有 0.25？

共享三項的權重乘積有正有負，合計再除平方和才得到相關。

## 數值核對

重建論文時間窗，另以年度白噪音假設計算斜率相關。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-031/check.py

## 來源與查閱範圍

Yusuke Yokota, Shun-ichi Watanabe, Koya Nagae, Yuto Nakamura 等. Decadal seafloor geodesy reveals constantly locked areas and temporal changes in the slip deficit rate along the Nankai Trough (2026)。Earth, Planets and Space 原始研究。核對測站配置、2013 至 2023 的八段速度窗與滑移虧損反演圖。
https://doi.org/10.1186/s40623-026-02472-1

東京大學. Unlocking a new frontier in earthquake preparation: new seafloor data reveals ‘locking state’ variability - Institute of Industrial Science, the University of Tokyo (2026)。校方研究說明。東京大學生產技術研究所 Yokota 等分析日本陸上與海底定位資料。
https://www.iis.u-tokyo.ac.jp/en/news/5081/

Yusuke Yokota, Shun-ichi Watanabe, Koya Nagae, Yuto Nakamura 等. 開放全文 · 南海海槽的八張鎖固圖有多少獨立資訊 (2026)。同篇公開版本。與主文同一研究，供定位公式與圖表。核對測站配置、2013 至 2023 的八段速度窗與滑移虧損反演圖。
https://link.springer.com/article/10.1186/s40623-026-02472-1

Y. Yokota 等. Seafloor geodetic constraints on interplate coupling of the Nankai Trough megathrust zone (2016)。延伸論文。對照較早海底測地的靜態耦合分布。
https://doi.org/10.1038/nature17632

Japan Coast Guard. GNSS-A observation data in GARPOS format obtained at the SGO-A sites (2024)。研究資料入口。原文資料聲明列出的海底站定位資料，可用來恢復實際觀測時刻與斜率權重。
https://doi.org/10.57553/2024001

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-031
