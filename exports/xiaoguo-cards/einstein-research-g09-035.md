# 超導二極體的臨界電流不對稱，如何和微小驅動下的非互易電阻連在一起？
類別: 參考資料
來源: https://doi.org/10.1038/s42005-025-02118-w
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-035
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-035/check.py
關鍵字: G09-035、大阪大學、超導二極體、渦旋釘扎、熱活化、非互易電阻
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

作者以正反向臨界電流之差除以兩者之和。效率 15% 代表大的一側約為小的一側 1.35 倍。若兩個方向共用位壘高度，差異便能換成位壘寬度比。

## 研究與證據

Yusuke Kobayashi、Junichi Shiogai 與 Jobu Matsuno 等作者署名大阪大學物理系，並與日本東北大學合作。

團隊看到隨磁場反向而翻轉的整流，作者稿報告效率最高約 15%。

## 小郭逐步推理

1. 臨界電流隨爬坡斜率增大。

2. 同一不對稱也會出現在正反熱跳躍速率的二次項。

3. 加入單渦旋佔據的面積，便可用 η/(BT) 比較多組條件。

## 可以推到哪裡

尺度關係只在相應熱活化和低驅動近似下有此解讀。

## 自己算一次

若兩向電流大小比為 3 比 2，η 是多少？

(3−2)/(3+2)=0.2，即 20%。

## 數值核對

核算作者所報效率對應的臨界電流比

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-035/check.py

## 來源與查閱範圍

Yusuke Kobayashi, Junichi Shiogai, Tsutomu Nojima, Jobu Matsuno. A scaling relation of vortex-induced rectification effects in a superconducting thin-film heterostructure (2025)。Communications Physics 原始研究。核對作者稿圖 2、圖 3 及式 3、4，採用文中臨界電流大小定義。
https://doi.org/10.1038/s42005-025-02118-w

Yusuke Kobayashi, Junichi Shiogai, Tsutomu Nojima, Jobu Matsuno. A scaling relation of vortex-induced rectification effects in a superconducting thin-film heterostructure (2025)。同篇作者稿。查閱熱活化渦旋移動的假設及尺度關係適用區域。
https://arxiv.org/abs/2504.12853

F. Ando 等. Observation of superconducting diode effect (2020)。延伸論文。對照方向相關臨界電流的先前實驗。
https://doi.org/10.1038/s41586-020-2590-4

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-035
