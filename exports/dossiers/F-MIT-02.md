# Boltz-2：結構生成模型能否可靠預測分子結合強度？

Boltz-2: Affinity Prediction, Generalization and Auditable Benchmarking

學門：X02, C06, X03, M06
機構：麻省理工學院 MIT
關係：Boltz-2 原始論文主要作者來自 MIT CSAIL 與 Jameel Clinic，並與 Valence Labs／Recursion、ETH Zurich 合作；模型與評估並非 MIT 單一機構獨立完成。

狀態：研究導讀，尚未重現
查核：2026-11-22

## 研究問題

在蛋白質同源性、配體骨架與測定條件受到控制後，模型的親和力分數是否仍能排序同系列配體？結構姿態錯誤與標籤異質性，各會造成多少性能下降？

Boltz-2 把分子複合體結構生成與小分子親和力預測放入同一模型。本題採 2025 年預印本與作者官方程式為研究對象，將問題從「預測形狀像不像」推進至「在未知化學系列上能否排出可信的活性順序」。重點是資料切分、輸出語義、量化誤差與外推邊界。

## 前沿意義

結合自由能取決於溶劑、構象族群與熵，單一漂亮結構不保證能估計它。這類模型讓大規模候選排序變得可行，也把核心研究難題移到哪些資料分布可信、哪些錯誤能被診斷，以及何時需要物理計算與實驗補證。

## 先備理論

- 統計力學的標準結合自由能與配分函數
- 分數匹配、擴散模型與分子幾何表示
- 蛋白質結構、配體質子化與構象取樣
- 分群驗證、資料洩漏、校正與階層式統計

## 形式系統

```text
ΔG°_bind = RT ln(Kd/c°)；y_IC50 = log₁₀(IC50 / 1 μM)；r_assay = Corr(y_pred, y_obs)
```

- Kd：解離常數；c°=1 mol/L：標準濃度；R：氣體常數；T：絕對溫度
- y_IC50：官方連續輸出的標示尺度，數值越低代表較低的預測 IC50
- r_assay：在同一測定或靶點內計算的 Pearson 相關，而非全部樣本直接混合

假設：
- Kd、Ki 與 IC50 的實驗意義不同；沒有反應機構與測定條件，不得直接互換或全部轉成自由能。
- 結合者機率與連續親和力輸出是不同任務；模型信心分數也不是實驗親和力。
- 結構資料時間切分與序列去重仍不足以保證新骨架泛化，須另檢查相似配體及相同測定洩漏。

熱力學等式是研究比較基準，不是宣稱模型直接計算了配分函數。正式評估須先統一分數方向與單位，再比較排序和絕對誤差。

## 證據與結果

預印本表11中，OpenFE 子集的平均相關為 Boltz-2 0.62、OpenFE 0.63、FEP+ 0.72；四靶點子集 Boltz-2 為0.66。 [1](<https://jeremywohlwend.com/assets/boltz2.pdf>)

證據閱讀範圍：full-text
限制：為作者基準報告，非本學院獨立重跑；不同子集、平均方式及誤差指標不可混用。

八個內部測定的平均相關降至0.39，作者亦指出錯誤口袋、大構象改變及必要輔因子會限制親和力判斷。 [1](<https://jeremywohlwend.com/assets/boltz2.pdf>)

證據閱讀範圍：full-text
限制：內部資料無法由本導讀獨立稽核；不能將公開基準成績當所有靶點的保證。

官方程式把 affinity_probability_binary 與 affinity_pred_value 分別用於結合者辨識和連續親和力排序。 [2](<https://github.com/jwohlwend/boltz>)

證據閱讀範圍：full-text
限制：查驗的是當日 README；預設版本會更新，重現時必須固定 commit、權重及設定。

## 方法

- 以結構生成與親和力模組的資料流程追蹤訊號，分開檢查姿態品質、二元辨識和連續排序。
- 依靶點與測定分層評估，再按配體骨架和資料時間重切分；用無結構基準檢查是否僅靠化學相似性。
- 對重複取樣、口袋約束與輸入構象進行敏感度分析，同步記錄失敗樣本而不是只留下高信心結果。

## 未解問題

- 跨測定性能差異主要源自結構錯誤、蛋白家族泛化，還是分布外配體？（來源提出）[1](<https://jeremywohlwend.com/assets/boltz2.pdf>)
- 在同一靶點內按骨架與時間嚴格留出後，加入結構資訊相對於配體指紋究竟貢獻多少？（編輯延伸提案）[1](<https://jeremywohlwend.com/assets/boltz2.pdf>) [2](<https://github.com/jwohlwend/boltz>)

## 重現研究設計：一個公開靶點的可稽核親和力排序與失敗歸因

輸入：原論文公開基準的靶點、配體結構、原始測定欄位與拆分規則；官方 Boltz 程式及模型權重。下載前確認檔案確實可得並記錄授權，不能用論文圖上的數字冒充逐配體預測。

1. 固定程式 commit、模型 checkpoint 雜湊、推論參數和資料快照，先跑一個非敏感公開案例驗證輸出欄位。
2. 建立配體—蛋白—測定三層資料表，保留原始單位、刪失值、測定類型及來源；同測定重複值依預先規則彙整。
3. 預先選一個公開靶點，不依結果換靶；建立隨機、骨架及時間切分，計算訓練與測試的近鄰相似度。 另核對可取得的預訓練來源與日期；事後評估切分不能消除預訓練洩漏，無完整訓練清單時標示重疊無法排除，不宣稱嚴格分布外泛化。
4. 以相同輸入處理對每個配體重複至少三個種子，記錄姿態、兩類親和力輸出、執行時間、記憶體峰值及失敗原因。
5. 與配體指紋回歸、常數預測及可取得的物理基準比較；所有可學習基準只在訓練折調參。
6. 以測定條件／化學骨架分群做 bootstrap，報告相關、排序及校準的不確定度；單靶點不估計跨靶點變異，只有擴成多靶點設計後才使用靶點層級重抽樣。

基線：同資料切分的配體指紋模型與常數預測；若使用 OpenFE，需固定力場、質子化、模擬收斂和同一實驗終點，不能直接對照不同樣本的論文均值。

診斷：
- 先用人工例子驗證 log10(μM) 與 pIC50 的方向及六個數量級單位差。
- 分群洩漏表、失敗率、種子間排序穩定性、各測定誤差與 bootstrap 區間。
- 以是否已知口袋、配體大小及骨架新穎程度分層檢查；不把 ipTM 當活性分數。

交付：
- 可追溯樣本表及切分清單
- 逐配體預測、姿態及執行紀錄
- 基準比較、誤差區間與失敗歸因報告

計算資源：建議先用一張 CUDA GPU 做少量公開樣本容量測試，顯存需求隨複合體長度、MSA與取樣數改變；CPU可用但較慢。此處未測量耗時，也不把作者20秒或1000倍加速概括為所有硬體表現。
範圍：重現單靶點評估和泛化診斷，不重訓整個基礎模型，不把預測候選稱作已經實驗驗證的藥物。
預期用途：預計得到條件明確的排序表現與失敗機制；目前未跑模型，結果可能低於或不同於作者基準。

## 閱讀次序

- [3](<https://jclinic.mit.edu/gabriele-corso-2026-innovators-under-35/>) 確認 MIT CSAIL／Jameel 與開源模型的研究脈絡。
- [1](<https://jeremywohlwend.com/assets/boltz2.pdf>) 先讀資料整理和架構，再讀表11–12與限制章，辨認比較單位。
- [2](<https://github.com/jwohlwend/boltz>) 查驗輸入、兩類輸出與版本控制需求，避免把發布宣傳當成完整重現套件。

## 參考文獻

[1] Saro Passaro, Gabriele Corso, Jeremy Wohlwend, Mateo Reveiz, Stephan Thaler, Vignesh Ram Somnath, Noah Getz, Tally Portnoi, Julien Roy, Hannes Stark, David Kwabi-Addo, Dominique Beaini, Tommi Jaakkola, Regina Barzilay. Boltz-2: Towards Accurate and Efficient Binding Affinity Prediction. 2025. preprint. https://jeremywohlwend.com/assets/boltz2.pdf
DOI: 10.1101/2025.06.14.659707
查核範圍：已讀作者提供的55頁PDF之資料、架構、評估、限制章及表11–12；作者、日期與DOI由PubMed交叉確認。本次來源仍按預印本標示，未查得足以變更狀態的期刊紀錄。

[2] Boltz team. Official repository for the Boltz biomolecular interaction models. 2025. official. https://github.com/jwohlwend/boltz
DOI: 未提供
查核範圍：已讀官方README、推論用法與親和力輸出說明；未安裝或執行模型。README仍有Boltz-2訓練／評估更新待發布提示，不能聲稱已取得完整重訓管線。

[3] MIT Jameel Clinic. Jameel Clinic Research Affiliate Gabriele Corso Named to MIT Technology Review’s 2026 Innovators Under 35. 2026. official. https://jclinic.mit.edu/gabriele-corso-2026-innovators-under-35/
DOI: 未提供
查核範圍：已讀機構報導並確認Boltz系列與MIT研究人員關係；不以採用率或獎項作為模型準確性證據。
