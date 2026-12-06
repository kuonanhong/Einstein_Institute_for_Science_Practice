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

## 研究與證據

東京大學生產技術研究所 Yokota 等分析日本陸上與海底定位資料。

研究辨認持續鎖固區，也報告部分區域隨時間改變。

## 小郭逐步推理

1. 寫出斜率權重

2. 形成跨窗協方差

3. 再估界面變化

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

Yusuke Yokota, Shun-ichi Watanabe, Koya Nagae, Yuto Nakamura 等. 開放全文 · 南海海槽的八張鎖固圖有多少獨立資訊 (2026)。同篇公開版本。與主文同一研究，供定位公式與圖表。核對測站配置、2013 至 2023 的八段速度窗與滑移虧損反演圖。
https://link.springer.com/article/10.1186/s40623-026-02472-1

Y. Yokota 等. Seafloor geodetic constraints on interplate coupling of the Nankai Trough megathrust zone (2016)。延伸論文。對照較早海底測地的靜態耦合分布。
https://doi.org/10.1038/nature17632

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-031
