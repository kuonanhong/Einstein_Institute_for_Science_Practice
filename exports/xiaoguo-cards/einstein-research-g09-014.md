# 關掉磁場後，怎麼判斷籠目超導體的橫向溫差來自時間反演對稱破缺？
類別: 參考資料
來源: https://doi.org/10.1126/sciadv.adu2973
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-014
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-014/check.py
關鍵字: G09-014、巴黎理工學院聯盟（IP Paris）／École polytechnique、熱傳導張量、時間反演對稱、散射理論、異常熱霍爾效應
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

先用正負磁場分別冷卻，再回到同一讀出場。兩次橫向訊號的半差會消去與訓練方向無關的縱向漏訊。被困磁通也能記住歷史，所以還要直接量殘磁，並與傳統超導體對照。

## 研究與證據

Marcin Konczykowski 列 École polytechnique 所屬 Laboratoire des Solides Irradiés，並列 CEA、CNRS 與 IP Paris。

CsV₃Sb₅ 在超導轉變以下出現零外場異常熱霍爾訊號，相同裝置上的 2H-NbS₂ 對照沒有相應訊號。

## 小郭逐步推理

1. 沿樣品送入熱流，側邊絕熱迫使橫向總熱流為零。非對角熱導因此會表現在橫向溫度梯度上。

2. 分別在兩個方向的磁場下冷卻，回到相同外場後取梯度比的半差。若溫度計只是固定錯位，兩次相減會把它消去。

3. 剩餘訊號還要和微霍爾陣列量到的殘磁及小場響應比較。作者由量級和溫變判斷，雜質參與的手徵散射較符合觀測。

## 可以推到哪裡

單看場歷史的奇對稱部分，仍可能混入同樣隨場反轉的系統誤差。這些比較仍容許多種微觀配對模型。

## 自己算一次

兩次讀出的梯度比分別是 0.013 與 0.007，若 κ_yy=4 W/(m K)，奇分量是多少？

半差為 0.003，乘以 4 得 0.012 W/(m K)。共同的 0.010 偶分量需另查來源。

## 數值核對

以自訂梯度比檢驗半差及固定接點偏移抵消。 程式輸出 odd ratio 0.003, conductivity 0.012 W/(m K)。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-014/check.py

## 來源與查閱範圍

Hiroki Yoshida, Hikaru Takeda, Jian Yan, Yui Kanemori 等. Observation of anomalous thermal Hall effect in a Kagome superconductor (2025)。Science Advances 原始研究。查讀期刊全文的研究設計、圖 2–5與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。
https://doi.org/10.1126/sciadv.adu2973

Hiroki Yoshida, Hikaru Takeda, Jian Yan, Yui Kanemori 等. 作者與機構署名 · Observation of anomalous thermal Hall effect in a Kagome superconductor (2025)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Marcin Konczykowski 列 École polytechnique 所屬 Laboratoire des Solides Irradiés，並列 CEA、CNRS 與 IP Paris。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12494027/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-014
