# B01：Nature Index 名冊第 14–25 名研究盤點稽核

查驗日期：2026-11-23。排名與機構英文名沿用專案 `data/institutions.json`；本檔未重新編製或改動排名。

本次完成 12 份限定研究群機構頁、12 份博士研究導讀、61 個帶來源的推理步驟及 42 筆來源紀錄。這是每機構一篇代表作與相關單位的盤點，不能解讀成 12 家機構全部研究、或全球 500 家機構已完成深挖。

## 名冊映射與選題

| 名冊 ID／導讀 | 機構（名冊原名） | 主學門 | 原始論文及日期 |
|---|---|---|---|
| `ni2026-014`／`B01-014` | Sun Yat-sen University (SYSU) | P05 | [Dynamical topology of chiral and nonreciprocal state transfers in a non-Hermitian quantum system](https://www.nature.com/articles/s42005-025-01989-3)（2025；線上 2025-03-07） |
| `ni2026-015`／`B01-015` | Sichuan University (SCU) | C06 | [Three-step biosynthesis of salicylic acid from benzoyl-CoA in plants](https://www.nature.com/articles/s41586-025-09185-7)（2025；線上 2025-07-23） |
| `ni2026-016`／`B01-016` | The University of Tokyo (UTokyo) | X05 | [Fault-tolerant quantum computation with polylogarithmic time and constant space overheads](https://www.nature.com/articles/s41567-025-03102-5)（2026；線上 2025-11-26） |
| `ni2026-017`／`B01-017` | Jilin University (JLU) | P07 | [Revealing superconducting gap in La3Ni2O7−δ by Andreev reflection spectroscopy under high pressure](https://www.nature.com/articles/s41467-025-65865-y)（2025；線上 2025-12-02） |
| `ni2026-018`／`B01-018` | Nankai University (NKU) | C05 | [Perovskite heteroepitaxy for high-efficiency and stable pure-red LEDs](https://www.nature.com/articles/s41586-024-08503-9)（2025；線上 2025-02-19） |
| `ni2026-019`／`B01-019` | Massachusetts Institute of Technology (MIT) | P04 | [Mapping Out Phase Diagrams with Generative Classifiers](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.132.207301)（2024；線上 2024-05-16） |
| `ni2026-020`／`B01-020` | Shandong University (SDU) | P07 | [Bulk superconductivity up to 96 K in pressurized nickelate single crystals](https://www.nature.com/articles/s41586-025-09954-4)（2026；線上 2025-12-02） |
| `ni2026-021`／`B01-021` | Stanford University | M06 | [Selection by Prediction with Conformal p-values](https://www.jmlr.org/papers/volume24/22-1176/22-1176.pdf)（2023；未指定日） |
| `ni2026-022`／`B01-022` | Swiss Federal Institute of Technology Zurich (ETH Zurich) | X02 | [Poseidon: Efficient Foundation Models for PDEs](https://papers.nips.cc/paper/2024/file/84e1b1ec17bb11c57234e96433022a9a-Paper-Conference.pdf)（2024；未指定日） |
| `ni2026-023`／`B01-023` | Wuhan University (WHU) | C04 | [A magneto-responsive nanomesh biosensor for simultaneous mechanical stimulation and electrochemical detection](https://pmc.ncbi.nlm.nih.gov/articles/PMC12405483/)（2025；線上 2025-09-02） |
| `ni2026-024`／`B01-024` | Southern University of Science and Technology (SUSTech) | E03 | [Impact of Amazonian deforestation on precipitation reverses between seasons](https://www.nature.com/articles/s41586-024-08570-y)（2025；線上 2025-03-05） |
| `ni2026-025`／`B01-025` | University of California, Berkeley (UC Berkeley) | M06 | [Prediction-powered inference](https://www.science.org/doi/10.1126/science.adi6000)（2023；線上 2023-11-09） |

東京與山東的正式卷期為 2026 年，但先於 2025 年線上發表；`year` 與 `date` 因此不同。Stanford JMLR 原文只列 Published 4/23，沒有可核實的日，`date` 留空。2022 年鈣鈦礦回顧只是南開篇的補充背景，不充作近期代表成果。

## 查驗方式與閱讀界線

逐篇來源保留 `verificationScope`，結果保留 `evidenceLevel`。`full-text` 表示該主張對應的正文段落已查讀，不表示已逐行驗證全部論文、補充資料、原始碼或完整證明。由搜尋工具提供的期刊／PMC 索引正文與直接開啟全文，也在下表分開記錄；標題或摘要不足以支持的方法不提升為全文證據。

| 導讀 | 已查讀的核心證據 | 資料／程式與限制 |
|---|---|---|
| B01-014 中山 | 期刊索引正文的非厄米動力學、噪聲／討論與作者隸屬；學院兩則官方研究報導。 | 期刊直開轉登入，學院部分直開受限；所用內容為可取得索引正文。未取得作者完整原碼或實驗資料。 |
| B01-015 四川 | Nature 摘要、作者貢獻、資料聲明與部分延伸圖；四川官方報導。結果層級保留 abstract。 | NGDC PRJCA039746 登錄確認 6 個樣本與 CRA025483；未下載定序資料或重跑路徑鑑定。 |
| B01-016 東京 | Nature 可取得的定理／方法段落與 2024 v2 預印本架構；官方英文新聞及日文 PDF。 | 不是硬體實驗重現。任意一對物理量子位單一步 CNOT、無幾何局域性限制，已明列為定理假設。 |
| B01-017 吉林 | Nature Communications 索引正文的 BTK、接點條件、Nb 控制與討論；官方成果與中心介紹。 | 接點近準擴散區，雙能隙擬合不單獨決定配對對稱性；未取得完整未處理電導譜。 |
| B01-018 南開 | Nature 摘要／延伸圖、南開官方新聞、KAIST 機構論文登錄；背景回顧摘要。 | 沒有宣稱已讀所有補充製程、取得原始影像或重做器件。效率與穩定性須對齊面積、亮度及認證條件。 |
| B01-019 MIT | 原文正式 metadata、2023 v2 預印本方法、MIT 官方新聞、作者 Julia README。 | Repo 可供 CPU 原方法候選；本子任務未執行。分類先驗與配分函數不能因簡化記號而省略。 |
| B01-020 山東 | Nature 摘要、圖題、作者隸屬／貢獻、資料聲明；官方研究與機構沿革。 | 合作者 PDF 超出工具大小上限；未宣稱讀過全部方法。Zenodo v1 已開登錄，未下載重算，且登錄有更新版。 |
| B01-021 Stanford | JMLR PDF 首頁、第 2 節、式 4、定理 3／6、Lemma 5；官方人物頁與作者 repo。 | 未逐行驗證 41 頁全部證明；repo 查見 simulation／utils，不宣稱包含完整藥物實測資料。 |
| B01-022 ETH | NeurIPS 原始論文、arXiv v2 方法／實驗／附錄相關段落、SAM 官方報告登錄與作者 repo。 | 未下載全部 PDEgym 或訓練模型；約 20 樣本摘要指 Poseidon-L，Table 1 時變／定常基準分別需核對 1024／4096。 |
| B01-023 武漢 | PMC 原文隸屬、製備、電化學與細胞結果；武漢官方新聞。 | Source Data XLSX 的官方連結／檔名／大小可核對，直取回報 cache miss，未讀工作表或重算。 |
| B01-024 南科大 | 期刊／PMC 索引正文的 WRF-WVT、CLM-tiling、敏感度、討論及資料聲明；官方新聞。 | Nature 直開登入、PMC 直開驗證；figshare v4 DOI 由原文確認，落地頁工具未成功，未看檔案／授權。上游 WRF 不等同作者耦合修改。 |
| B01-025 Berkeley | Science metadata、作者版首頁隸屬、2023 v4 Algorithm 1／Table 2／估計架構、官方新聞與作者 repo。 | Science 直開 403，方法依 v4；不混用早版圖號或 PPI++。專案另有真實資料執行，見下方，結果尚未重現。 |

## 作者隸屬與母機構

每份 `institutionIds` 僅列本篇名冊對應機構。`institutionLinks` 連到查到作者隸屬的原文／機構來源，不把背景推薦、共同新聞或超算支援算成新增已挖掘機構。每個 profile 至少兩個核對單位，但可能是學院與內部研究群，不能以單位數宣稱不同機構數。

- **B01-014**：原文作者均列中山大學物理與天文學院；部分作者另列中山大學深圳研究院量子資訊技術中心等單位。官方報導確認羅樂為通訊作者。粵港澳大灣區量子科學中心的共同隸屬不據此併入中山大學。
  盤點單位：[物理與天文學院](https://spa.sysu.edu.cn/zh-hans/article/2598)；[量子資訊與測控科研團隊（羅樂研究組）](https://spa.sysu.edu.cn/zh-hans/node/2370)。
- **B01-015**：2025 原文及校方新聞確認四川大學生命科學學院劉亞楠、張陽、張躍林等參與，張躍林為通訊作者；徐璐、李昕的 UBC 關係另列，不將跨校合作算成四川大學分支。
  盤點單位：[生命科學學院](https://science.scu.edu.cn/zh/news/232737/)；[化學學院](https://chem.scu.edu.cn/kyjz/8.htm)。
- **B01-016**：原始預印本列 Tamiya、Koashi 於東京大學工學系應用物理，Koashi 兼 Photon Science Center；Yamasaki 列東京大學理學系物理。正式刊版增列資訊理工計算機科學關係；Nanofiber Quantum Technologies 是共同隸屬公司，不是大學分支。
  盤點單位：[Graduate School of Engineering](https://www.t.u-tokyo.ac.jp/en/press/pr2025-11-26-002)；[Graduate School of Information Science and Technology](https://www.t.u-tokyo.ac.jp/hubfs/press-release/2025/1126/002/text.pdf)。
- **B01-017**：郭鑒寧、陳昱志等及黃曉麗的吉林大學物理學院關係由原文及校方新聞交叉確認；王猛團隊屬中山大學共同作者，並非吉林分支。本輪機構完成度只記吉林大學。
  盤點單位：[物理學院](https://news.jlu.edu.cn/info/1021/60210.htm)；[綜合極端條件高壓科學中心](https://lvpecf.jlu.edu.cn/zxgk/zxjj.htm)。
- **B01-018**：南開大學官方報導確認化學學院袁明鑒、陳軍、張偉團隊主導，南開為第一及唯一通訊作者單位；原文含多校合著。海河實驗室列為合作研究平台，不把它直接當成南開的獨立校內分支。
  盤點單位：[College of Chemistry](https://en.nankai.edu.cn/2025/0310/c23047a563822/page.htm)；[Frontiers Science Center for New Organic Matter](https://en.nankai.edu.cn/2025/0310/c23047a563822/page.htm)。
- **B01-019**：原文列 Frank Schäfer 於 MIT CSAIL，Alan Edelman 於 CSAIL 及數學系；Julian Arnold、Christoph Bruder 於 University of Basel。MIT 官方新聞確認 Julia Lab 合作，本篇為 MIT 與 Basel 合著而非 MIT 單獨成果。
  盤點單位：[Computer Science and Artificial Intelligence Laboratory（CSAIL）](https://news.mit.edu/2024/scientists-use-generative-ai-complex-questions-physics-0516)；[Julia Lab](https://julia.mit.edu/)。
- **B01-020**：原文第一隸屬為 State Key Laboratory of Crystal Materials, Institute of Crystal Materials, Shandong University；李飛宇、陶緒堂、張俊杰等屬此單位。官方確認山東團隊牽頭，HPSTAR、SHARPS、中科院及其他合作者各自獨立；未將它們併為山東分支。
  盤點單位：[晶體材料研究所（論文所用單位名稱）](https://www.icm.sdu.edu.cn/yjsgk.htm)；[晶體材料全國重點實驗室](https://jty.sdu.edu.cn/yjygk/yjyjs.htm)。
- **B01-021**：JMLR 原文首頁列 Ying Jin 於 Stanford Department of Statistics，Emmanuel J. Candès 於 Statistics 與 Mathematics。校方人物頁亦列相關論文；隸屬以 2023 原文為準，不以作者後續職位回填。
  盤點單位：[Department of Statistics](https://statistics.stanford.edu/)；[Department of Mathematics](https://mathematics.stanford.edu/)。
- **B01-022**：原文列七位作者於 ETH Zurich Seminar for Applied Mathematics；Bogdan Raonić、Siddhartha Mishra 另列 ETH AI Center。ETH 官方 SAM 報告 2024-38 收錄同作，兩者皆屬 ETH，並非兩家獨立機構。
  盤點單位：[Seminar for Applied Mathematics（SAM）](https://math.ethz.ch/sam)；[ETH AI Center](https://ai.ethz.ch/)。
- **B01-023**：原文十位作者的隸屬均為武漢大學：化學與分子科學學院、土木建築工程學院及科研公共服務平台。金凱琪為第一作者、劉艷玲為通訊作者；校方新聞與原文相符，不涉及 Wuhan University of Technology。
  盤點單位：[化學與分子科學學院](https://news.whu.edu.cn/info/1015/485297.htm)；[土木建築工程學院](https://news.whu.edu.cn/info/1015/485297.htm)。
- **B01-024**：原文及南科大科研部報導確認環境科學與工程學院覃穎祚為第一作者、曾振中為通訊作者，王大山為南科大合作者。Alan D. Ziegler、傅伯杰屬其他機構；太乙超算／計算平台是校內計算支援，不另算一家機構。
  盤點單位：[環境科學與工程學院](https://osrp.sustech.edu.cn/news/1671.html)；[曾振中研究團隊](https://ese.sustech.edu.cn/wap/content/index/nid/63/id/3017.html?language=2)。
- **B01-025**：2023 原文作者 Anastasios N. Angelopoulos、Stephen Bates、Clara Fannjiang、Michael I. Jordan、Tijana Zrnic 均署名 UC Berkeley；Science 作者版列 EECS。校方新聞亦確認 Berkeley 團隊及 Jordan 的 EECS／統計共同任職。
  盤點單位：[Department of Electrical Engineering and Computer Sciences（EECS）](https://eecs.berkeley.edu/)；[Department of Statistics](https://statistics.berkeley.edu/)。

四川化學學院為已核對的延伸研究入口，不宣稱本篇作者隸屬該院。東京資訊理工研究科為官方新聞所列 2025 現職，研究當時理學系與 Photon Science Center 仍按原文另記。山東研究所／研究院與全國重點實驗室須沿歷史名稱理解；不藉名稱變更增加機構數。

## 推導與主張審查

- 每篇 5 步推理，ETH 6 步，共 61 步，均有 `sourceIds`；含至少 2 個來源化結果及其限制、至少 2 個未解問題。未解問題區分作者明言與編輯研究提案。
- 推導中的守恆式、電中性、誤差分解或模型概念式，是對原方法的解釋；假設欄明示何處不能取代作者實作或當成作者直接擬合公式。
- 東京定理已明寫無幾何局域性的 CNOT 假設，未聲稱二維最近鄰硬體具有相同資源界。
- 南開結構步驟使用 `δ_bond = 180° − φ`，不把橋鍵偏折直接稱為單一八面體傾角。僅對稱反向等角旋轉時有 `θ_oct≈δ_bond/2`；一般情形依三維幾何／投影而定。
- 山東 96 K 為電阻起始；92 K 起始、73 K 零電阻與約 60 K 磁性轉變的壓力條件分開，不拼成同一條證據。
- Stanford 隨機化 p 值定理與無 ties 確定性版本的條件分開；只保留正確的聯合虛無事件機率敘述。
- ETH 同軌跡 66 對不是 66 個獨立初態；各任務 FNO 樣本基準及預訓練成本列入限制。
- Berkeley 使用原版 λ=1 兩樣本校正，不把後續最佳化權重 PPI++ 的優勢回填到 Science 2023。

## 原始結果重現候選與實際執行邊界

本子任務未新增 toy model、未執行 12 篇原實驗。各 `reproduction` 指向原始資料／原碼／圖表、對照、診斷與算力；未宣稱設備研究可用筆電完整重現。

優先 CPU 候選已交接給 `reference_architecture`：

1. **Berkeley PPI**：作者 `ppi_py` 的森林資料、Science／arXiv v4 Table 2 原值。專案已另行完成真實資料執行，但驗收為 **`not-reproduced`**。
2. **MIT 生成式相圖**：作者 Julia 程式 `run_main_2D.jl` 與 repo 隨附資料，優先選小型 Ising 設定；尚未執行。
3. **Stanford 共形選擇**：作者模擬碼與原 Table 2 機制，CPU 可行；大量重複的耗時待量測，未將模擬當成藥物實測資料重現。

Berkeley 平行執行紀錄（本檔只讀取與交叉連結，未修改執行腳本／報告）：

- 固定原碼 commit `18e80dc1a46474deb4076c0fcbe65f85733fd0f1`，原版 `lhat=1`，作者 `forest.npz` 共 1,596 筆、26,032 bytes。
- 事前種子 20261123、100 次共同排列，依作者根搜尋流程得到 PPI／classical 所需標籤數 **26／35**；原 Table 2 為 **21／35**。保留差異，未搜尋吻合種子。
- 歷史 Notebook 未保存種子，且未標註集合索引未套用同一置換；此輪依論文互斥切分修正索引，因此是原方法重跑而非舊筆記本逐格重播。
- 作者函式與公式吻合、傳統基線 35 吻合，不足以使 PPI 原值驗收通過。有限資料再抽樣的涵蓋率也不是新總體保證。
- 參見 [執行 README](../reproductions/ppi/README.md)、[機器可讀報告](../reports/ppi-reproduction.json)、[執行稽核](ppi-reproduction-audit.md)。B01-025 的 `expectedOutcome` 已連結此結果，狀態仍為「研究導讀，尚未重現」。

## 檔案與驗證

- `data/batch01-institutions-14-25.json`：12 個 scoped profiles。
- `data/batch01-dossiers-14-25.json`：12 篇導讀、42 筆來源紀錄，來源 ID 在每篇唯一。
- 匯入 `scripts/validate-research.mjs` 的 `validateBatchDossier`／`validateBatchProfile`，對全部 12 篇與 12 profiles 執行驗證；學門與機構參照使用現有名冊。
- 額外核對 12 個連續排名、機構英文名精確一致、每篇至少 4 步且引用存在、結果／問題／閱讀路徑來源不懸空、原論文年份存在、沒有 `primaryDisciplineId` 或虛構的 `artifact`。

驗證只保證資料結構和指定一致性，不代替原文同行評審、完整證明核查或研究結果重現。
