# 反鐵磁體的淨磁矩很小，為什麼微波驅動仍會產生直流共振峰？
類別: 參考資料
來源: https://doi.org/10.1126/sciadv.adk7935
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-016
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-016/check.py
關鍵字: G09-016、巴黎理工學院聯盟（IP Paris）／École polytechnique、自旋霍爾效應、線性響應、相敏偵測、反鐵磁共振
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

交變電流驅動兩個磁性子晶格的相對方向振盪。這會調變白金層讀到的電阻。電流和電阻含有同頻成分，乘積在一個週期後保留依賴相位的直流項。

## 研究與證據

Tingwen Guo 列巴黎理工的 LSI，與 CEA、CNRS 等共同署名。

YIG／α-Fe₂O₃／Pt 三層在室溫出現自旋力矩驅動的共振證據。磁阻角度依賴與 YIG／Pt 雙層呈相反符號。

## 小郭逐步推理

1. 兩個子晶格幾乎抵銷時，把注意力移到兩者之差。這個交錯向量描述 Néel 序，仍會被力矩驅動。

2. 當它轉動，磁阻跟著振盪。若電流和電阻振盪同相，兩者同時變號，乘積保留直流分量。若相差四分之一週期，這一項消失。

3. 圖 3 比較四種赤鐵礦厚度。研究者聯合檢查磁場峰形與角度依賴，再用模擬判讀耦合的磁序運動。

## 可以推到哪裡

YIG 和赤鐵礦的磁序有耦合，單一峰無法獨立分離兩層。軌跡形狀來自模擬，電壓量到的是投影。

## 自己算一次

電流峰值 2 mA，電阻調變峰值 0.1 Ω，相差 60° 時平均電壓是多少？

2 mA × 0.1 Ω × cos60° / 2 = 50 μV。相差 90° 時一階混頻項消失。

## 數值核對

對自訂正弦訊號做一週期離散平均並與解析混頻式比對。 程式輸出 50.00 microvolt。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-016/check.py

## 來源與查閱範圍

Yongjian Zhou, Tingwen Guo, Lei Han, Liyang Liao 等. Spin-torque–driven antiferromagnetic resonance (2024)。Science Advances 原始研究。查讀期刊全文的研究設計、圖 2–4與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。
https://doi.org/10.1126/sciadv.adk7935

Yongjian Zhou, Tingwen Guo, Lei Han, Liyang Liao 等. 作者與機構署名 · Spin-torque–driven antiferromagnetic resonance (2024)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Tingwen Guo 列巴黎理工的 LSI，與 CEA、CNRS 等共同署名。
https://pmc.ncbi.nlm.nih.gov/articles/PMC10786412/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-016
