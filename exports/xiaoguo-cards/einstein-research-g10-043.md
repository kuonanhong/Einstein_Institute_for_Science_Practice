# 每個檢查只涉及少量量子位元，為何還需要額外的幾何構造？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-69031-w
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-043
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-043/check.py
關鍵字: G10-043、清華大學（北京）、量子糾錯、LDPC、鏈複形、幾何局域性
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

稀疏只限制每項檢查的支撐數。要把相鄰檢查落在固定維度的短距離內，還須控制嵌入擁擠度。細分方格會增加物理位元，同時拉長非平凡邏輯算符。

## 研究與證據

原文作者列有 Department of Computer Science and Technology, Tsinghua University, Beijing, People’s Republic of China。此處按共同署名歸類。

作者從三項鏈複形建構方格複形，再細分並嵌入 D 維格點。對 D≥3，從線性容量及線性碼距的良好量子 LDPC 碼出發，所得兩項尺度在忽略多對數因子時接近幾何上界。

## 小郭逐步推理

1. 在二元域上，Z 邏輯類是閉鏈除以邊界。這給出細分前後應比較的同調量。 H_X H_Zᵀ=0，k=dim ker H_X−rank H_Z。

2. 用定理 4 的尺度控制相鄰頂點距離和每格承載數，再代入面積成本。 L∼n^(1/(D−2))，N∼n^(D/(D−2))。

3. 三維容量、碼距指數分別為 1/3、2/3，四維為 1/2、3/4。八個維度的權衡指數均為一。

## 可以推到哪裡

這是碼族的漸近結果。有限尺寸常數、解碼時間與噪聲閾值仍須另外分析。能障結論另需原複形的小集合擴張條件。

## 自己算一次

三維中把 N 放大八倍，忽略多對數項後容量和碼距各放大多少？

容量約兩倍，碼距約四倍，碼率降為原來四分之一。這只是主冪次的比較。

## 數值核對

三維容量、碼距指數分別為 1/3、2/3，四維為 1/2、3/4。八個維度的權衡指數均為一。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-043/check.py

## 來源與查閱範圍

Li X, Lin TC, Wills A 等. Almost optimal geometrically local quantum LDPC codes in any dimension (2026)。Nature Communications。原始研究，出版版本與正文圖表對讀。
https://doi.org/10.1038/s41467-026-69031-w

Li X, Lin TC, Wills A 等. Almost optimal geometrically local quantum LDPC codes in any dimension（公開全文） (2026)。PubMed Central。先讀定理 1 的目標，再讀圖 1、2 的方格構造、定理 3 的細分參數與定理 4 的嵌入。方法節分別證明維數、距離與能障。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/

A.Yu. Kitaev. Fault-tolerant quantum computation by anyons (2003)。Annals of Physics。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1016/s0003-4916(02)00018-0

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-043
