# 兩個費米原子各有一半機率交換位置，怎麼知道它們真的形成糾纏？
類別: 參考資料
來源: https://doi.org/10.1038/s41586-026-10356-3
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-023
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-023/check.py
關鍵字: G09-023、慕尼黑大學（LMU）、費米統計、Hubbard模型、量子相干、雙井交換閘
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

交換機率只描述兩個基底態的佔據。相干的半交換閘還會留下確定的相對相位。用後續旋轉或反向演化讓兩條振幅干涉，才能區分純糾纏態與各半的古典混合。

## 研究與證據

Immanuel Bloch 同列 LMU 物理學院。研究結合馬克斯普朗克量子光學研究所等機構的冷原子工作。

作者在光晶格雙井中實作費米原子碰撞閘。重複操作資料擬合得到最高平均糾纏閘保真度 99.75(6)%。

## 小郭逐步推理

1. 反平行的兩自旋可拆成單重態和三重態。交換作用讓它們隨時間累積不同相位。

2. 相位差到四分之一圈時，轉回左右井基底會得到兩個等大的振幅。這時只量哪一邊有向上自旋，無法分辨是否相干。

3. 再做一次同相半交換。理想相干態會完全交換，若中途已成等權混合，則仍只有一半交換。實驗還要追蹤原子損失及雙佔據。

## 可以推到哪裡

估計條件包含事後選取仍有兩粒子的雙井，需另報遺失機率。儲存壽命、重複閘衰減與單次糾纏見證各有不同的量測流程。

## 自己算一次

若第一次半交換後完全去相干，再做一次理想半交換，末態 B 的機率是多少？

為 1/2。若保持相干則為 1。這組對照直接檢驗兩條路徑之間的干涉。

## 數值核對

以理想二維交換矩陣比較保相干與完全去相干的雙脈衝教學例。 程式輸出 coherent 1.00, dephased 0.50。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-023/check.py

## 來源與查閱範圍

Petar Bojović, Timon Hilker, Si Wang, Johannes Obermeyer 等. High-fidelity collisional quantum gates with fermionic atoms (2026)。Nature 原始研究。查讀期刊全文的研究設計、圖 2–5 和保真度擬合方法與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。
https://doi.org/10.1038/s41586-026-10356-3

Petar Bojović, Timon Hilker, Si Wang, Johannes Obermeyer 等. 作者與機構署名 · High-fidelity collisional quantum gates with fermionic atoms (2026)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Immanuel Bloch 同列 LMU 物理學院。研究結合馬克斯普朗克量子光學研究所等機構的冷原子工作。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13083236/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-023
