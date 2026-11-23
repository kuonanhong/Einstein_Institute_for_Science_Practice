# Harvard／中央研究院博士研究導讀：查核筆記

查核日期：2026-11-22（臺灣時間）。資料檔：`data/frontier-harvard-sinica.json`。

本次新增六份研究導讀，每份約 1,150–1,300 個中文字（不含書目），各有研究問題、理論先備、公式、證據限制、方法、待解問題與可操作的重現計畫。全部標記「研究導讀，尚未重現」；數值不代表本專案實測或計算成果。這是一組已選定並查核的前沿研究樣本，並非各機構所有學門的最新研究全覽。

## 研究與機構歸屬

| ID | 核心研究 | 年份與狀態 | 歸屬及關鍵限制 |
|---|---|---|---|
| F-HAR-01 | 中性原子邏輯處理器 | 2023-12-06 online；Nature 2024 卷期 | Harvard Lukin 團隊與 MIT、QuEra 等合作；錯誤偵測後選擇不等於長時間持續糾錯 |
| F-HAR-02 | 三粒子 Pfaffian 態 | 2026-06-10 arXiv v1，預印本 | Harvard Greiner 實驗室與理論合作者；三粒子關聯不等於已證明非阿貝爾編織 |
| F-HAR-03 | H01 人類皮質連接體 | Science 2024 | Harvard／Google 合作；一位患者、小體積、分割與辨識錯誤須進入推論 |
| F-AS-01 | Sgr A* 偏振影像及解釋 | ApJL 2024；資料為 2017 年 | EHT 國際合作，ASIAA 為參與機構；不能稱中研院單獨完成或把偏振線段當直接磁力線 |
| F-AS-02 | 聚合物近紅外光催化 | Nature Communications 2024；2025比較讀物 | 清華周鶴修為通訊作者，中研院原分所／化學所等合著；使用犧牲劑和 Pt 助催化條件 |
| F-AS-03 | 光控 FUS 凝聚體 | Nature Communications 2024，附正式更正 | 中研院黃人則團隊主導；細胞模型之相態干預不等於疾病治療證據 |

## 版本及來源查核

### Harvard：量子處理器

- [原始論文作者版本](https://arxiv.org/abs/2312.03982) 核對位元數、碼種類及實驗範圍；[全文存檔](https://pmc.ncbi.nlm.nih.gov/articles/PMC10830422/) 的架構與結果段落可經索引讀取，直接開啟偶遇驗證頁。
- 2023 線上日期和 2024 卷期並不矛盾。資料使用 `year: 2024`、`date: 2023-12-06`，機構關係欄再次解釋。
- 作者版本與 PMC 是同一篇研究的兩個入口，不算兩次獨立實驗；Harvard 官方稿用於團隊與後續挑戰，不將新聞中的廣泛前景視為實驗能力。
- 教學公式為條件機率與資源核算框架；未虛構原論文有通用碼距閾值定律。

### Harvard：2026 Pfaffian 預印本

- 已讀 [arXiv v1 全文](https://arxiv.org/html/2606.12409v1) 中哈密頓量、三粒子有限尺寸修正、關聯與方法附錄；[實驗室專頁](https://greiner.physics.harvard.edu/papers/20260703-rb_pfaffian.html) 確認作者及預印本。
- arXiv 於 2026-06-10 提交；實驗室目錄另列 2026 年 7 月。專頁底部「Updated on March 12, 2021」顯然為舊模板資訊，不拿來定研究年份。
- 查核頁面未顯示期刊接受資訊，故保留預印本狀態。93.9% 是理論基態與試探態的重疊，不寫成實驗準備保真度。
- 2023 年兩粒子 Laughlin 原作列為先讀文獻，與 2026 三粒子結果分開。
- 建議的三玻色子、25 格點完整固定粒子數基底為 C(27,3)=2925；數值重現計畫尚未執行。

### Harvard：H01

- 讀取 [原論文公開存檔](https://pmc.ncbi.nlm.nih.gov/articles/PMC11718559/) 中可檢索的樣本、重建與辨識錯誤段落，並核對 [官方資料入口](https://h01-release.storage.googleapis.com/landing.html) 與 [作者程式](https://github.com/ashapsoncoe/h01/releases)。
- 約 57,000 是細胞總數，不能改寫成 57,000 個神經元；原始自動突觸數與校正後估計不可混用，因此導讀保留約數並提示誤差。
- 部分腳本需未公開 BigQuery 資料庫，但相應資料可由公開下載來源取得；不宣稱所有腳本可直接無憑證重跑。
- 不下載 petascale 全資料；重現計畫限定小 ROI 與結構統計，並指出功能與族群泛化限制。

### 中研院：EHT

- [ASIAA 2024 論文清單](https://www.asiaa.sinica.edu.tw/publication/journal.php?i=2024) 收錄第 VII、VIII 篇，用於確認參與關係。完整作者清單與合作署名不代表能由名單推斷各人的具體貢獻。
- [第 VII 篇](https://doi.org/10.3847/2041-8213/ad2df0) 是偏振觀測；[第 VIII 篇](https://doi.org/10.3847/2041-8213/ad2df1) 是物理解釋。兩類證據分開。
- ESO 存檔 PDF 標記 2024-02-01 draft，不能當作最終期刊版；本資料的結果標記以核對到的原始論文摘要範圍為主。
- 重現方案採合成可見度壓力測試，不能把合成環形圖標示為 EHT 實際觀測。

### 中研院：光催化

- 讀取 [國家同步輻射研究中心存放的原始論文 PDF](https://tpsbl.nsrrc.org.tw/userdata/upload/13A/pub/13.pdf)，包含圖 3、AQY 定義、光源、犧牲劑、Pt 條件及理論計算段落。
- 中研院化學所成果清單將此文文章號列為 4032；正式原文為 **Nature Communications 15:707**，DOI 10.1038/s41467-024-45085-6。採原文書目，不沿用清單錯字。
- 通訊作者中文名經 [清大官方學者頁](https://scholars.nthu.edu.tw/esploro/profile/hohsiu_chou) 查核為周鶴修。中研院合著不改寫成中研院單獨主導。
- 2025 年 [雙纜聚合物比較研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC12588297/) 為 KAUST 等合作，明示不是中研院成果；只用於拓展機制比較，不做跨條件效能排名。
- 絕對速率、質量正規化速率、入射光子 AQY 與吸收光子量子產率分開。反應含犧牲劑及 Pt，不能宣稱無金屬整體水分解。

### 中研院：FUS

- 已讀 [主文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11227587/) 的光控相態、FRAP、N2a 細胞控制組及資料聲明；Source Data／補充影片入口已找到，未下載分析。
- [正式更正](https://www.nature.com/articles/s41467-024-51665-3.pdf) 指出圖 2b 的 24 小時 Eppendorf 照片誤植，2024-08-22 更正；閱讀順序先列更正。
- Joseph Jen-Tse Huang 中文名經 [中研院化學所個人頁](https://www.chem.sinica.edu.tw/faculty/index.php?piName=jthuang) 查核為黃人則。
- 單指數 FRAP 是導讀中的起始擬合，不是假稱所有凝聚體符合單一機制。細胞存活、流動性與纖維化的因果解釋需要多重控制。

## 內容與資料品質

所有敘述為原創摘要與研究設計，未複製長段原文。`results.sourceIds` 指向支持該項結果的來源；`evidenceLevel` 明示全文段落、摘要或機構資訊。`openQuestions.kind` 將作者提出的方向與編者研究提案分開。

六份資料均檢查：有效既有學門 ID、至少三個來源、至少三項方法、至少四步重現流程、來源關聯完整，以及 `reproduction.inputs`／`compute`／`scope`／`expectedOutcome` 為字串。方程式採可直接顯示的 Unicode／純文字。

查核不等於獨立重現或完整同行審閱。付費／驗證頁面、未取得的原始數據與未讀完的附錄已在相應欄位說明；重現計畫不預設結果成立。
