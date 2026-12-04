# 兩片拍翼能鎖定間距，為什麼排成長隊反而會撞在一起？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-024-47525-9
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-017
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-017/check.py
關鍵字: G09-017、巴黎理工學院聯盟（IP Paris）／École polytechnique、受迫振盪、線性穩定性、延遲微分方程、編隊尾流
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

單個跟隨者偏離平衡時受回復力，但它也把上游振動當成外力。若每一節都在相近頻率共振，小擾動沿隊列逐級放大。改變個體參數可讓共振頻帶錯開。

## 研究與證據

Sophie Ramananarivo 署名 École polytechnique、IP Paris 的流體力學實驗室 LadHyX。

機械拍翼會形成偏好的跟隨距離。較長隊列中，位置擾動向後放大，可能造成碰撞。

## 小郭逐步推理

1. 先固定領頭翼的運動。跟隨翼偏離平衡後若受回復力和阻尼，就會逐漸回到原間距。

2. 若改讓前翼週期擾動，後翼變成受迫振子。靠近共振時，它的位移振幅可能比前翼大。

3. 這個輸出又成為下一片的輸入。若各節增益都大於一，向後傳遞便會放大。個體差異可讓某些環節衰減，降低整串增益。

## 可以推到哪裡

裝置限制運動方向，真實動物另有感知與回饋。下列單向線性模型只描述小擾動，原文亦處理環形邊界和非線性尾流。

## 自己算一次

若每節振幅放大 1.2 倍，第六片相對第一片放大多少？

中間共五次傳遞，1.2⁵ 約為 2.49。局部的時間衰減與沿空間放大可以同時存在。

## 數值核對

比較自訂六片鏈的解析乘積與複數傳遞，驗證純延遲只改變單節相位。 程式輸出 sixth / first = 2.48832。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-017/check.py

## 來源與查閱範圍

Joel W Newbolt, Nickolas Lewis, Mathilde Bleu, Jiajie Wu 等. Flow interactions lead to self-organized flight formations disrupted by self-amplifying waves (2024)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 2–5與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。
https://doi.org/10.1038/s41467-024-47525-9

Joel W Newbolt, Nickolas Lewis, Mathilde Bleu, Jiajie Wu 等. 作者與機構署名 · Flow interactions lead to self-organized flight formations disrupted by self-amplifying waves (2024)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Sophie Ramananarivo 署名 École polytechnique、IP Paris 的流體力學實驗室 LadHyX。
https://pmc.ncbi.nlm.nih.gov/articles/PMC11043384/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-017
