# 如果兩套電路早已約好答法，為什麼仍無法讓 CHSH 超過 2？
類別: 參考資料
來源: https://www.nature.com/articles/s41586-023-05885-0
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G07-005
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G07-005/check_bell.py
關鍵字: G07-005、蘇黎世聯邦理工學院（ETH Zurich）、貝爾不等式、超導量子位元、CHSH、局域因果、隨機性放大
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

Alice 和 Bob 各有兩個可能問題。任何一套預約答案都無法同時滿足四種問法的乘積符號。若選題獨立於設備，混合再多套答案也只能在局域界限內。

## 研究與證據

Simon Storz、Andreas Wallraff 等在 ETH Zurich 物理系使用低溫微波連線與超導量子位元進行實驗。

1,048,576 輪共有 796,228 次滿足獲勝條件。依四組設定等權加總得 S=2.074724469，標準誤 0.003339334，取到論文位數為 2.0747±0.0033。

## 小郭逐步推理

1. 把四個設定的符號寫成 +、−、+、+。預約答案對應的四個乘積再相乘必為 +1，但規定的四個符號相乘為 −1，至少一題會錯。

2. 實際試驗由兩個亂數源各自選題、兩端各讀一次。所有輪次依設定分組，使每組各自回答一個「固定問題下平均有多相關」的問題。

3. 從 1,048,576 輪得 S≈2.07472。把此數值解讀為局域模型受到挑戰，還需要兩端量測期間無足夠時間交換訊息、選基品質可受約束，且沒有事後挑出有利輪次。

## 可以推到哪裡

這組相關數據沒有傳送可控訊息。兩端須事後以古典通訊對表，才算得這四組相關。

## 自己算一次

若四種問法出現次數不同，為何不能直接用總勝率代替四個條件相關？

總勝率給較常出現的設定較大權重。CHSH 先在每一種設定內求平均，再對四項等權加總。只有設定的權重恰為四分之一時，兩種樣本算法才必然相等。

## 數值核對

以 Python 3 標準庫從原始 ZIP 重算 1,048,576 筆。S=2.074724469、SE=0.003339334、796,228 勝。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G07-005/check_bell.py

## 來源與查閱範圍

Simon Storz, Josua Schär, Anatoly Kulikov, Andreas Wallraff 等. Loophole-free Bell inequality violation with superconducting circuits (2023)。Nature 617, 265–270。核對主實驗、基底的符號慣例、讀出事件定義、統計量與尾端檢定。
https://www.nature.com/articles/s41586-023-05885-0

Simon Storz. Loophole-free Bell inequality violation with superconducting circuits — experimental data (2023)。ETH Research Collection，CC BY 4.0。核對 ETH API 的授權與原始 ZIP 雜湊，由所有事件重新計數。
https://doi.org/10.3929/ethz-b-000624026

John F. Clauser, Michael A. Horne, Abner Shimony, Richard A. Holt. Proposed Experiment to Test Local Hidden-Variable Theories (1969)。Physical Review Letters 23, 880。CHSH 原始提案，用於對照二選一測量與局域相關的界限。
https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.23.880

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G07-005
