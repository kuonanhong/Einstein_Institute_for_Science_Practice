# 幾何 Langlands：從 Hecke 作用到範疇等價與重數一

Geometric Langlands: Hecke Actions, Categorical Equivalence and Multiplicity One

學門：M03, M04, M05
機構：Institute for Advanced Study（IAS，普林斯頓高等研究院）
關係：研究入口為 IAS 於 2024-05-06 舉辦的聯合算術幾何研討會；講者 Sam Raskin 當時署名 Yale University。此專題引用 Gaitsgory、Raskin 及其合作者的跨機構證明，不宣稱由 IAS 單獨完成，也不將 IAS 視為 Princeton University。

狀態：研究導讀，尚未重現
查核：2026-11-22

## 研究問題

為何從 D-mod_{1/2}(Bun_G) 到 QCoh(LocSys_G∨) 的粗略函子還不夠？加入 nilpotent 奇異支撐後，如何把不可約譜參數上的 Hecke 本徵層唯一性，轉成範疇等價的最後一步？

把群上的對稱轉成曲線上主叢的層，能否與對偶群局部系統上的譜資料完全對應？難點不只是配對特徵值，而是構造保留導出結構的函子並證明等價。本題由特徵零、全域無分歧版本進入，追蹤奇異支撐、Whittaker 正規化與重數一如何共同完成證明。

## 前沿意義

2024 年的五篇系列把長期猜想推進為完整證明計畫；本導讀使用第一篇 2025 修訂版與第五篇 2026 修訂版。研究焦點轉向證明的幾何機制與適用邊界：低虧格必須另外處理，無分歧結論不能直接套用到帶分歧或量子變形。

## 先備理論

- 研究所代數幾何：代數疊、主 G-叢與平坦聯絡
- D-modules、六函子形式與導出範疇
- 導出代數幾何及 quasi-coherent／ind-coherent 層
- 幾何表示論：仿射 Grassmannian、Hecke 函子與幾何 Satake
- 曲線的 Picard 疊、Fourier–Mukai 變換與對偶群

## 形式系統

```text
L_G : D-mod_{1/2}(Bun_G(X)) ≃ IndCoh_Nilp(LocSys_{G∨}(X));   O_{LocSys_{G∨}} → A_G
```

- X：特徵零域上的光滑完備曲線；G：連通約化群；G∨：Langlands 對偶群。
- D-mod_{1/2}：採用半扭曲的 D-module 正規化，不能任意省去扭曲。
- LocSys：de Rham 局部系統的導出模疊；Nilp：奇異支撐允許的冪零錐。
- A_G：證明中出現的譜側代數物件；證明單位映射為同構，是判定等價的關鍵。

假設：
- 本式指特徵零、全域、無分歧的 de Rham 設定；不涵蓋數域上的算術 Langlands。
- 使用完備曲線與導出模疊；只保留局部系統的閉點集合會丟失自同構及變形資訊。
- 第一篇構造函子與比較版本；整個等價依賴五篇系列，不能由單篇摘要代替全證明。

對應的單位不是一個數值特徵向量，而是帶有態射與高階延伸資料的層範疇。Hecke 作用提供譜分解；奇異支撐決定譜側應容納哪些物件，Whittaker 係數則固定函子的正規化。

## 證據與結果

第一篇建造自守側到譜側的函子，並比較 de Rham／Betti、restricted／full 等版本；在 torus 情形，Nilp 是零截面，譜側可識別為 QCoh。 [1](<https://arxiv.org/abs/2405.03599v3>)

證據閱讀範圍：full-text
限制：核對導論與 §1.5，並非逐行驗證整篇證明；非交換群不能照搬 torus 簡化。

第五篇把剩餘任務表達為不可約局部系統所對應的 Hecke 本徵層重數一：允許與向量空間張量的意義下唯一。 [2](<https://arxiv.org/abs/2409.09856v3>)

證據閱讀範圍：full-text
限制：主論證對群與虧格有分支處理；「唯一」不是忽略範疇結構後的單一普通層。

IAS 的 2024 研討會摘要明列討論全域無分歧猜想及其主要證明思想，並標明講者的 Yale affiliation。 [3](<https://www.ias.edu/video/geometric-langlands-conjecture>)

證據閱讀範圍：institution-summary
限制：研討會提供研究脈絡與交流證據，不是 IAS 對整套證明的獨立審查。

## 方法

- 建立證明依賴圖：把函子構造、可約譜參數處理、不可約譜參數處理分開，每個箭頭附定理編號與使用假設。
- 以 T=G_m 重建第一篇 §1.5：Poincaré 核、增強 Fourier–Mukai 變換、Cartan 反演及零奇異支撐逐項對照。
- 對第五篇 §0.2 的一般虧格論證做假設稽核：分別追蹤單連通性、餘維條件與真空 Poincaré 物件的純量自同態，辨認低虧格例外。

## 未解問題

- 第五篇 §0.4 將 Iwahori／wild ramification 與 quantum geometric Langlands 列為該論文未處理的方向；本專題下一輪應逐題檢查後續文獻，不把這份清單當作截至今日皆未解的總表。（來源提出）[2](<https://arxiv.org/abs/2409.09856v3>)
- 能否在選定低秩例子中寫出 Whittaker 係數重建的可檢查圖表，並指出哪些步驟真的需要導出或奇異支撐資訊？（編輯延伸提案）[1](<https://arxiv.org/abs/2405.03599v3>) [2](<https://arxiv.org/abs/2409.09856v3>)

## 重現研究設計：局部證明重建：torus 正規化與一般群障礙清單

輸入：第一篇 v3 的 §0.1、§1.4–1.6 與第五篇 v3 的 §0.1–0.4；一條光滑複曲線 X；先取 T=G_m，再以 G=SL_2 作對照；個人符號表與可追溯的定理依賴表

1. 逐一寫出 Bun_T、LocSys_T 的物件、自同構與變形資料；明確區分普通模空間、疊與導出疊。
2. 以第一篇 §1.5 的 Poincaré 核寫出 Fourier–Mukai 與其 D-module 增強版本，列出忘卻函子／直接像構成的交換圖。
3. 核對 L_T,coarse = FM^enh ∘ τ_T 中反演 τ_T 的位置；再用 Nilp=零截面說明為何 torus 不需額外升級譜側。
4. 對 G=SL_2 列出 torus 論證失效處：非零冪零方向、可約局部系統及 Hecke 作用的範疇相容性。
5. 將第五篇的單位映射與重數一鏈條補上來源定位；低虧格分支另做頁面，未重建之引理標記依賴而非寫成已證明。

基線：第一篇 §1.5 的已知 torus 對應作基準；只比較函子與正規化，不以數值抽樣聲稱範疇等價成立。

診斷：
- 來源定理的假設是否與筆記使用範圍一致
- 反演、扭曲、左右 D-module 約定是否一致
- 是否錯把 stack quotient 或導出結構刪除
- 每個未證明箭頭是否標記外部依賴

交付：
- 8–12 頁局部證明筆記
- 含來源定位的交換圖與依賴圖
- torus／SL_2 差異表及未完成引理清單

計算資源：以紙筆、LaTeX 與讀書會審閱為主；不需要 GPU。可用符號工具管理例子，但不能自動取代範疇論證。
範圍：重建一個可控特例與證明架構；不重現五篇全證明，也不宣稱解決分歧版本。
預期用途：預期得到可以逐箭頭審查的特例導讀與障礙表；本學院尚未執行此重建或完成專家審閱。

## 閱讀次序

- [3](<https://www.ias.edu/video/geometric-langlands-conjecture>) 確認問題範圍與 IAS 研討會的實際角色。
- [1](<https://arxiv.org/abs/2405.03599v3>) 先讀 §0.1、§1.5，再讀函子構造的精確定義。
- [2](<https://arxiv.org/abs/2409.09856v3>) 讀 §0.1–0.4，理解重數一、例外與作者列出的未處理問題。

## 參考文獻

[1] Dennis Gaitsgory, Sam Raskin. Proof of the geometric Langlands conjecture I: construction of the functor (v3). 2025. preprint; v1 2024-05-06, v3 2025-09-30. https://arxiv.org/abs/2405.03599v3
DOI: 10.48550/arXiv.2405.03599
查核範圍：核對 arXiv 版本史；閱讀 v3 HTML §0.1、§1.4–1.6，未逐行審查全篇證明。

[2] Dennis Gaitsgory, Sam Raskin. Proof of the geometric Langlands conjecture V: the multiplicity one theorem (v3). 2026. preprint; v1 2024-09-15, v3 2026-01-16. https://arxiv.org/abs/2409.09856v3
DOI: 10.48550/arXiv.2409.09856
查核範圍：核對 arXiv 版本史；閱讀 v3 HTML §0.1–0.4，特別核對重數一、低虧格限制與未處理方向。

[3] Sam Raskin. The Geometric Langlands Conjecture — Joint IAS/Princeton Arithmetic Geometry Seminar. 2024. official seminar record. https://www.ias.edu/video/geometric-langlands-conjecture
DOI: 未提供
查核範圍：已讀 IAS 摘要、日期、講者與 Yale affiliation；未觀看完整錄影。
