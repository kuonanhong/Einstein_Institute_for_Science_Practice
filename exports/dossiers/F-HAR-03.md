# 人類皮質 H01 連接體：分割誤差如何改變神經網路結論

Human H01 connectomics: inference under segmentation and sampling error

學門：L06, X02, M06, X03
機構：Harvard University｜哈佛大學
關係：Harvard 的 Jeff Lichtman 團隊與 Google 的 Viren Jain 團隊共同完成；Alexander Shapson-Coe、Michal Januszewski、Daniel R. Berger 等為主要作者。資料來自一位患者手術取得的皮質樣本，非全腦或族群代表樣本。

狀態：研究導讀，尚未重現
查核：2026-11-22

## 研究問題

在已知分割合併／斷裂、突觸漏檢及體積截斷下，少數神經元間強多重連接的富集程度，是否仍高於保留空間與細胞類型的零假設？

H01 以奈米尺度序列電子顯微影像重建約一立方毫米人類皮質，產生可研究多重突觸與細胞形態的資料。博士級分析必須把影像分割、突觸辨識及取樣邊界視為推論模型的一部分，避免將自動重建圖當作無誤的生物真相。

## 前沿意義

資料的價值不僅是規模，而是同時保留微觀形態與網路結構，使「偶然接觸」與特異連接可以被統計區分。困難在於演算法錯誤可能集中在細小神經突或特定類型，造成非隨機偏差；單一患者的一小塊組織也不能代表所有人腦。

## 先備理論

- 序列電顯成像與神經突觸形態
- 圖模型、隨機網路與空間統計
- 機器學習分割及精確率／召回率
- 階層式重抽樣與測量誤差模型

## 形式系統

```text
A_ij = Σ_s 1(pre(s)=i, post(s)=j)；E[A_obs,ij | A_true,ij] = r_ij A_true,ij + λ_ij
```

- A_ij：由 i 到 j 的突觸計數，不是生理突觸效能
- r_ij：辨識召回率；λ_ij：錯誤連接期望數
- pre／post：突觸前後分割物件識別碼

假設：
- 第二式是本導讀的簡化誤差模型；真實合併／斷裂造成的相關偏差需另建模。
- 同一神經元的多個突觸不視為完全獨立樣本。
- 只在已選體積、可辨識細胞與既定版本中比較，明示邊界截斷。

計數網路必須帶有品質與可觀測性資訊。若高連接度細胞更容易被完整追蹤，觀察到的尾部分布可能同時反映生物結構與重建選樣。

## 證據與結果

2024 論文公開約一立方毫米人類顳葉皮質的重建，包含約 57,000 個細胞及約 1.5 億個自動辨識突觸。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11718559/>) [2](<https://news.harvard.edu/gazette/story/2024/05/the-brain-as-weve-never-seen-it/>)

證據閱讀範圍：full-text
限制：這是細胞數而非全為神經元；突觸辨識存在錯誤，資料亦非所有結構均完成逐一人工校對。

作者指出稀有的多重突觸連接與其他形態特徵，並公開瀏覽、資料及校對工具。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11718559/>) [3](<https://h01-release.storage.googleapis.com/landing.html>) [4](<https://github.com/ashapsoncoe/h01/releases>)

證據閱讀範圍：full-text
限制：結構連接不直接提供動態、記憶內容或因果功能；部分作者腳本需要未公開 BigQuery 資料庫，需改讀公開下載資料。

## 方法

- 使用公開版本的分割與突觸表建立有向多重圖，保留每個節點的細胞類型與體積邊界標記。
- 採分層人工校對評估誤差，避免僅校對容易辨識的粗大神經突。
- 以距離、層位、細胞類型與可觀測神經突長度建立約束零模型；以細胞或區塊重抽樣。

## 未解問題

- 多重突觸的富集可否在不同校對層級及邊界排除範圍下維持？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11718559/>)
- 在不取得新樣本前，哪些結論能跨患者泛化，哪些只能列作待驗假說？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11718559/>) [3](<https://h01-release.storage.googleapis.com/landing.html>)

## 重現研究設計：小體積多重連接分析與誤差敏感度審計

輸入：H01官方發布的突觸／分割資料或可下載子集；作者程式版本與公開資料說明；預先指定ROI及校對抽樣方案。

1. 選定有限ROI，記錄體素尺度、版本、邊界及資料雜湊。
2. 把突觸表映射為神經元對計數；去除自連與重複辨識時保留處理記錄。
3. 分層抽取連接對檢視影像，估計誤差並記錄不可判讀項目。
4. 生成保留距離與細胞類型的零模型，計算多重連接富集及區間。
5. 改變邊界範圍、漏檢率與合併情境，報告結論何時不再穩健。

基線：先用保留度分布的網路重排，再用加入空間與類型約束的更嚴格零模型。

診斷：
- 版本與座標對齊
- 突觸ID唯一性
- 邊界偏差
- 以細胞分組的區間
- 負控制及校對者一致度

交付：
- ROI清單與資料處理腳本
- 觀測／零模型比較
- 誤差敏感度與不可泛化事項

計算資源：只下載小ROI或彙整表可用工作站；完整petascale影像不適合一般筆電。本方案不要求下載全資料。
範圍：重做特定結構統計分析；不重建完整H01，不推定神經功能或疾病診斷。
預期用途：可得到多重連接富集對重建誤差的敏感度報告；未執行，不保證支持原研究的所有觀察。

## 閱讀次序

- [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11718559/>) 先讀樣本來源、重建與錯誤評估，查更正版本。
- [3](<https://h01-release.storage.googleapis.com/landing.html>) 理解公開資料分層與可下載範圍。
- [4](<https://github.com/ashapsoncoe/h01/releases>) 檢查腳本依賴及不可公開的資料庫，再設計替代流程。

## 參考文獻

[1] Alexander Shapson-Coe, Michal Januszewski, Daniel R. Berger, Viren Jain, Jeff W. Lichtman, et al.. A petavoxel fragment of human cerebral cortex reconstructed at nanoscale resolution. 2024. peer-reviewed. https://pmc.ncbi.nlm.nih.gov/articles/PMC11718559/
DOI: 10.1126/science.adk4858
查核範圍：檢視可檢索全文之樣本、成像及分類錯誤段落；直接頁偶遇驗證。以更正後版本為準。

[2] Anne J. Manning. Epic science inside a cubic millimeter of brain. 2024. official. https://news.harvard.edu/gazette/story/2024/05/the-brain-as-weve-never-seen-it/
DOI: 未提供
查核範圍：Harvard官方成果說明及合作關係。

[3] Google Research, Lichtman Lab. H01 Release — A Browsable Petascale Reconstruction of the Human Cortex. 2024. official. https://h01-release.storage.googleapis.com/landing.html
DOI: 未提供
查核範圍：核對官方發布入口與資料／程式連結；未下載整個資料集。

[4] Alexander Shapson-Coe, contributors. H01 paper code and releases. 2024. author-released. https://github.com/ashapsoncoe/h01/releases
DOI: 未提供
查核範圍：核對作者程式與資料存取限制；release年份不代表全部檔案最後更新年份。
