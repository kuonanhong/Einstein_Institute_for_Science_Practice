# 一張圖有二十個紅三角形，為什麼仍能避開兩頁的紅書？這對 Ramsey 數有什麼用？
類別: 參考資料
來源: https://doi.org/10.1016/j.disc.2025.114913
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G07-007
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G07-007/check_books.py
關鍵字: G07-007、加州大學聖地牙哥分校（UC San Diego）、書圖、Ramsey 數、圖論、組合數學、共同鄰居、拉姆齊數
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

兩頁的紅書要求兩個紅三角形共用同一條紅邊。加州大學聖地牙哥分校 Wesley 公開的 20 頂點圖中，20 個紅三角形都不共邊，而且任一藍邊至多承載七頁，所以 R(B₂,B₈) 至少是 21。

## 研究與證據

William J. Wesley 以 UC San Diego 作者身分發表書圖的 Ramsey 數研究，並公開臨界圖及求解器輸入。

附錄三個圖在 20、21、24 個頂點上的紅書都至多一頁，藍書分別至多 7、8、9 頁。因而 R(B₂,B₈)、R(B₂,B₉)、R(B₂,B₁₀) 的下界依序為 21、22、25。

## 小郭逐步推理

1. 選定一條紅邊 uv，每個同時以紅邊連到 u、v 的頂點才算一頁。三角形的總數只記錄全圖有多少頁，還需知道這些頁分配在哪些書脊。

2. 實際檢查矩陣的 190 條邊。75 條紅邊中最多一頁。115 條藍邊中最多七頁，因此沒出現禁用的兩種書。

3. 加上一個新點後，已滿頁的舊書脊不能再長出一頁。程式逐一檢查可能延伸，結果為零。要將這個結論推到所有 21 點圖，還要用到原文對全部 20 點可行圖的同構分類。

## 可以推到哪裡

三張矩陣各自證明一個下界。第一張的延伸數已獨立重算，20 頂點可行圖只有一個同構類則引用作者的枚舉。

## 自己算一次

如果只知道另一個 21 頂點圖可以避開紅兩頁書與藍九頁書，可以斷言 R(B₂,B₉) 的哪一側？

可以斷言 R(B₂,B₉)≥22。要得到等號，還需要排除全部 22 點染色。作者另列出 72 種互不同構的 21 點臨界圖。

## 數值核對

由三個原文矩陣重得下界 21、22、25。20 頂點圖含 20 個紅三角形，每條紅邊至多一頁，新增一點的合法延伸數為 0。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G07-007/check_books.py

## 來源與查閱範圍

William J. Wesley. Lower bounds for book Ramsey numbers (2026)。Discrete Mathematics 349(5), 114913，2026 年 5 月卷期。核對定理三表一的數值、書圖定義與定理四的同構類計數。
https://doi.org/10.1016/j.disc.2025.114913

William J. Wesley. Lower Bounds for Book Ramsey Numbers (2025)。arXiv 作者稿 v2，CC BY 4.0。查閱附錄 A 並擷取全部三個顯式鄰接矩陣，核對構造及上下界的區分。
https://arxiv.org/html/2410.03625v2

William J. Wesley. Ramsey constructions (2026)。作者研究程式庫及建構資料，日期為 README 所標更新日。核對 README 的圖編碼規則，以及 BookCriticalGraphs 與 BookCNFs+IPs 目錄。
https://github.com/wjwesley/Ramsey-constructions

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G07-007
