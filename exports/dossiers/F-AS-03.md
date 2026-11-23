# 光控 FUS 凝聚體：液液相分離、纖維化與細胞效應的因果辨識

Photocontrolled FUS condensates: phase behavior, fibrillization and causality

學門：X03, C06, L01, L06
機構：Academia Sinica｜中央研究院
關係：中研院化學所Joseph Jen-Tse Huang（黃人則）團隊主導，Hao-Yu Chuang等與院內物理所、分生所及合作單位完成；2024-07-06發表，2024-08-22發布圖2b更正。

狀態：研究導讀，尚未重現
查核：2026-11-22

## 研究問題

JSF1光啟動後造成的FUS流動性降低與細胞存活差異，如何與光毒性、胜肽濃度、表達量及不可逆纖維化分離？FRAP本身能支持多強的相態判斷？

JSF1胜肽把光可裂解連接基、FUS片段與聚精胺酸組合，用來調控FUS凝聚體狀態。本題將相分離、流動性與纖維化視為可分別量測的物理性質，探討如何用干預與控制組判斷細胞效應，而非把所有凝聚斑點都稱作病理聚集。

## 前沿意義

凝聚體研究正在從觀察關聯轉向可控制的相態干預。研究工具同時改變多種交互作用，因而需要材料表徵、細胞控制組與動力學量測共同支持因果解釋；液滴、凝膠及類澱粉纖維不可只憑外觀或單一恢復曲線互換名稱。

## 先備理論

- 聚合物統計物理與多組分相平衡
- 蛋白質無序區與多價相互作用
- FRAP擴散／交換模型及光物理
- 細胞影像定量與因果實驗設計

## 形式系統

```text
f(t) = f₀ + M(1−e^(−t/τ))；K_p = c_dense / c_dilute
```

- f(t)：扣背景並校正整體漂白後的相對螢光
- M：此模型中的可恢復幅度；τ：表觀恢復時間
- K_p：濃相／稀相分配係數，不直接等於擴散係數

假設：
- 單指數為導讀擬合起點，不是所有凝聚體皆適用的機制模型。
- 漂白範圍、觀測窗、整體漂白及表達量需一致，M才可比較。
- 無恢復可能來自緩慢交換、光損傷或不可逆聚集，需其他量測判別。

K_p描述分配，FRAP描述動力學；兩者不能互相替代。需加入結構與溶解性證據，才能把液態樣行為改變連到纖維化。

## 證據與結果

2024研究報告JSF1在暗中形成液滴，光啟動後轉為類澱粉纖維，並能調節純化FUS及細胞中FUS凝聚體。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11227587/>) [2](<https://www.chem.sinica.edu.tw/result_list.php>)

證據閱讀範圍：full-text
限制：這是特定胜肽、濃度與模型系統的研究工具，不能推論所有FUS相關疾病皆有同一機制。

在表達FUS R522G的N2a細胞中，光啟動JSF1降低FRAP恢復並增加不溶性FUS；細胞效應與凝聚體狀態相關。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11227587/>)

證據閱讀範圍：full-text
限制：細胞模型與過度表達可能影響結果；不能從此直接推出人類療效或臨床因果。

作者於2024-08-22更正圖2b的24小時Eppendorf照片。 [3](<https://www.nature.com/articles/s41467-024-51665-3.pdf>)

證據閱讀範圍：full-text
限制：閱讀及重分析應使用更正後圖；更正不等於已獨立驗證其他數據。

## 方法

- 將相分配、FRAP流動性、AFM／TEM形態及光譜結構證據並列，避免單指標定相。
- 以有無JSF1及有無光照的二因子設計，加上未轉染與序列對照，分離光及胜肽效應。
- 區分細胞、獨立培養批次及影像視野，統計時避免把每個液滴當作獨立生物重複。

## 未解問題

- 改變漂白半徑時恢復時間如何縮放，能否區分內部擴散與跨界面交換？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11227587/>)
- 在內源性表達與不同RNA環境下，相態干預能否保持相同方向及可逆性？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11227587/>)

## 重現研究設計：FUS光干預資料的FRAP與控制組再分析

輸入：2024主文、更正、Source Data及補充影片；以可取得資料範圍為限，記錄細胞與批次識別碼。

1. 確認使用更正後資料，建立光照×JSF1分組與實驗單位表。
2. 對可用FRAP原始曲線做背景、整體漂白及時間零點校正。
3. 比較單指數與替代交換模型，報告M、τ與其可識別區間。
4. 以細胞／培養批次分層估計干預差異，不將同一細胞內多滴視為獨立重複。
5. 將動力學結果與不溶性分率、影像及存活率對照，列出支持和不足的因果鏈。

基線：無JSF1無光、無JSF1有光、有JSF1無光，與有JSF1有光完整比較。

診斷：
- 更正版本
- 光漂白正規化
- 恢復窗長短敏感度
- 細胞／液滴偽重複
- 序列與未轉染控制組

交付：
- 資料分組與版本表
- FRAP模型及分層區間
- 相分離—動力學—結構—細胞效應證據圖

計算資源：公開曲線與影片子集分析可用一般電腦；新細胞及胜肽實驗需具備相應實驗室條件，不屬本次重現。
範圍：公開數據的方法學再分析，不生成或聲稱取得新的生物實驗證據。
預期用途：預計取得各控制組的動力學差異及可支持的因果範圍；尚未執行，原始資料不足時保留限制。

## 閱讀次序

- [3](<https://www.nature.com/articles/s41467-024-51665-3.pdf>) 先確認圖像更正，避免沿用舊版。
- [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11227587/>) 研讀分子設計、相態量測與N2a細胞控制組。
- [2](<https://www.chem.sinica.edu.tw/result_list.php>) 核對中研院研究團隊及成果歸屬。

## 參考文獻

[1] Hao-Yu Chuang, Ruei-Yu He, Yung-An Huang, Wan-Ting Hsu, Ya-Jen Cheng, Zheng-Rong Guo, Niaz Wali, Ing-Shouh Hwang, Jiun-Jie Shie, Joseph Jen-Tse Huang. Engineered droplet-forming peptide as photocontrollable phase modulator for fused in sarcoma protein. 2024. peer-reviewed. https://pmc.ncbi.nlm.nih.gov/articles/PMC11227587/
DOI: 10.1038/s41467-024-50025-5
查核範圍：閱讀主文結果、FRAP方法、細胞控制與資料聲明；補充資料入口已核對，未下載重分析。

[2] Institute of Chemistry, Academia Sinica. Institute of Chemistry, Academia Sinica — Research Results. 2024. official. https://www.chem.sinica.edu.tw/result_list.php
DOI: 未提供
查核範圍：核對Jiun-Jie Shie與Joseph Jen-Tse Huang之成果收錄；機構關係另由原文作者單位核對。

[3] Hao-Yu Chuang, Joseph Jen-Tse Huang, et al.. Author Correction: Engineered droplet-forming peptide as photocontrollable phase modulator for fused in sarcoma protein. 2024. published-correction. https://www.nature.com/articles/s41467-024-51665-3.pdf
DOI: 10.1038/s41467-024-51665-3
查核範圍：讀取正式更正：圖2b的24h Eppendorf照片誤植，已更正。
