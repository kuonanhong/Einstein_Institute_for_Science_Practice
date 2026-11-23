# Nature Index 第 1–25 名：首輪研究群與論文盤點

2026 年版，資料年 2025。每家限於指定研究群；不宣稱全機構完整覆蓋。

## #1 Chinese Academy of Sciences (CAS)

限定高能所 LHAASO 與天文觀測的資料路線。

選可把觀測、粒子輸運與多信使限制串起來的原始成果。

研究單位：
- [Institute of High Energy Physics](https://english.ihep.cas.cn/)：LHAASO、宇宙射線與粒子天體物理
- [National Astronomical Observatories](https://www.nao.cas.cn/)：天文觀測、大型設施與巡天資料；本輪延伸單位，非本篇主要署名證據

限制：本輪是限定研究群盤點與一篇論文導讀，不代表全機構、所有分支或全部學門的成果已完成深挖。各單位與本篇的作者關係以 institutionLinks 為準；名單中的延伸單位不計為額外完成機構。

下一輪追問：
- 能取得哪些響應與事件級資料？
- 後續應優先擴展到哪個不同中科院研究所？

# 中科院 LHAASO：由天鵝座 γ 射線氣泡反演超高能宇宙射線輸運

Cygnus gamma-ray bubble: injection, diffusion and gas targets

學門：E05
機構：Chinese Academy of Sciences (CAS)
關係：2024 年論文 LHAASO Collaboration 包含中科院高能物理研究所；中科院官方報告明列高能所曹臻等研究者。這是跨機構合作，只以高能所隸屬關係映射 CAS，不把 UCAS 或 USTC 併入同一機構。
機構 ni2026-001：2024 年論文 LHAASO Collaboration 包含中科院高能物理研究所；中科院官方報告明列高能所曹臻等研究者。這是跨機構合作，只以高能所隸屬關係映射 CAS，不把 UCAS 或 USTC 併入同一機構。 [1](<https://arxiv.org/html/2310.10100v1>) [2](<https://english.cas.ac.cn/newsroom/news--archives/2024/research-news/202402/t20240222_1129010.shtml>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

哪些角向、能量與多信使資訊能區分持續注入的星團加速器與多個未解析源？

超高能光子能指出銀河內極端加速環境，卻不能單憑能量決定加速器。本題將天鵝座大尺度輻射與氣體分布聯合建模，分辨源注入、擴散係數及目標氣體的退化；再用微中子未檢出檢查強子解釋的可檢驗邊界。

## 前沿意義

前沿是空間解析的 PeV 粒子輸運反問題。Cygnus OB2 是候選，並非由氣泡形態唯一證實的源；擴散與注入譜仍互相補償。

## 先備理論

- 高能輻射過程
- 擴散偏微分方程與 Green 函數
- Poisson 似然及儀器響應

## 形式系統

```text
∂ₜnₚ=∇·(D∇nₚ)+Q；qγ(Eγ,r)=nH c∫nₚ(E,r)(dσpp/dEγ)dE
```

- nₚ 為每能量質子密度，D 為擴散係數。
- nH 為氫核數密度，qγ 為體積光子產率。

假設：
- 強子 pp 模型；目標氣體與源歷史有系統誤差。

觀測亮度是粒子與氣體乘積再經視線及儀器卷積，不能直接等同宇宙射線密度。

## 核心理論推導

### 1. 注入與傳播分離

```text
Q(E)=A E⁻ˢ exp(−E/Ec)；D(E)=D₀(E/TeV)ᵝ
```

將加速端與傳播端參數分開，避免用同一譜指數解釋兩個機制。 [1](<https://arxiv.org/html/2310.10100v1>)

成立條件：將星團區域參數化為單一有效源；冪律乘指數 cutoff 是可檢驗假設，不是唯一注入譜。

### 2. 連續源 Green 積分

```text
nₚ(E,r,t)=∫₀ᵗ Q(E,t′) exp[−r²/(4DΔt)]/(4πDΔt)³ᐟ² dt′
```

擴散長度 √(4DΔt) 把能量依賴映射為角尺度。 [1](<https://arxiv.org/html/2310.10100v1>)

成立條件：無限均勻介質、各向同性 D(E)、點源及可忽略能量損失；近源自由傳播、有限邊界與因果修正需另處理。

### 3. 碰撞與視線投影

```text
Iγ(Eγ,Ω)=(4π)⁻¹∫qγ(Eγ,r)dl
```

原子與分子雲熱點可來自較多靶物質，不必是新的加速器。 [1](<https://arxiv.org/html/2310.10100v1>)

成立條件：光薄且局部各向同性發射；若 γγ 吸收不可忽略，需在視線積分加入能量與距離相關衰減。

### 4. 前向儀器模型

```text
μb=∫Rb(E,Ω)Iγ(E,Ω)dE dΩ+Bb
```

以有效面積、能散與點擴散函數預測事件數，才可和各能段圖比較。 [1](<https://arxiv.org/html/2310.10100v1>)

成立條件：Rb 包含曝光、有效面積、能量遷移及角響應；b 是固定能段／像素箱，所有模板採相同單位。

### 5. 退化與多信使檢查

```text
log L=Σb[nb log μb−μb]；比較不同 (D₀,β,s,Ec)
```

輪廓似然與微中子模板檢驗可限制參數；未檢出不是零通量。 [1](<https://arxiv.org/html/2310.10100v1>) [3](<https://arxiv.org/abs/2402.17352v2>)

成立條件：在指定模型下各事件箱用條件獨立 Poisson 計數；背景、氣體模板及響應的不確定參數需聯合剖析。

## 證據與結果

原文報告延展超過百平方度、延伸至 PeV 的 γ 射線氣泡，並以氣體相關結構及中心成分支持高能粒子傳播圖像。 [1](<https://arxiv.org/html/2310.10100v1>)

證據閱讀範圍：full-text
限制：輻射組成、源距離與背景模型影響物理解釋；不等於辨認唯一加速天體。

後續以公開 IceCube 七年軌跡事件搜尋相關微中子，所用模板均未得到顯著訊號。 [3](<https://arxiv.org/abs/2402.17352v2>)

證據閱讀範圍：abstract
限制：上限依模板與能譜而異；不能宣稱否定全部強子模型。

## 方法

- 聯合氣體模板與能量分箱似然。
- 掃描注入譜及能量依賴擴散。
- 用微中子上限檢查可識別參數區。

## 未解問題

- 不同擴散指數與折斷注入譜均能擬合時，何種新增觀測能消除退化？（來源提出）[1](<https://arxiv.org/html/2310.10100v1>)
- 納入各向異性磁場與源活動歷史後，對中心源功率的區間會如何改變？（編輯延伸提案）[1](<https://arxiv.org/html/2310.10100v1>)

## 重現研究設計：重建氣泡譜與傳播模型比較

輸入：原文與附錄的譜點、氣體模板、曝光與背景資訊；後者若未公開須向合作組申請。

1. 固定原文資料期、區域與能段。
2. 取得譜點及協方差並登記公開程度。
3. 分別建立原子氣體、分子氣體及中心模板。
4. 以相同響應計算至少兩種擴散模型。
5. 對背景與距離做敏感度掃描。
6. 對照原圖與微中子模板上限，列出不能重建的事件級步驟。

基線：原文各向同性擴散擬合與替代注入譜

診斷：
- 譜殘差
- 空間殘差
- 參數相關
- 模板敏感度

交付：
- 版本與資料清單
- 對照圖表及誤差紀錄
- 無法重現項目與原因

計算資源：譜級積分可用 CPU；事件級分析取決於合作組資料與響應。
範圍：重建已發表模型對照，不宣稱取得 LHAASO 原始事件。
預期用途：本輪只建立可核對的重現方案，尚未執行；須完成指定資料、程式與對照後才能報告重現程度。

## 閱讀次序

- [1](<https://arxiv.org/html/2310.10100v1>) 先讀研究問題、方法與限制。
- [2](<https://english.cas.ac.cn/newsroom/news--archives/2024/research-news/202402/t20240222_1129010.shtml>) 核對機構關係。
- [3](<https://arxiv.org/abs/2402.17352v2>) 追查資料、方法背景與執行版本。

## 參考文獻

[1] LHAASO Collaboration. An ultrahigh-energy γ-ray bubble powered by a super PeVatron. 2023. preprint. https://arxiv.org/html/2310.10100v1
DOI: 未提供
查核範圍：閱讀作者 v1 全文與擴散模型；對應 Science Bulletin 69 (2024) 449–457，期刊 DOI 10.1016/j.scib.2023.12.040。

[2] Chinese Academy of Sciences. LHAASO Discovers Giant Ultra-high-energy Gamma-ray Bubble, Identifying the First Super PeVatron. 2024. official. https://english.cas.ac.cn/newsroom/news--archives/2024/research-news/202402/t20240222_1129010.shtml
DOI: 未提供
查核範圍：核對中科院高能所研究者與合作關係；新聞標題不作唯一源鑑定證據。

[3] Wenlian Li, Tian-Qi Huang, Donglian Xu, Huihai He. Search for neutrino emission from the Cygnus Bubble based on LHAASO γ-ray observations (v2). 2025. preprint. https://arxiv.org/abs/2402.17352v2
DOI: 未提供
查核範圍：核對摘要、七年 IceCube 公開事件與未檢出；首稿為 2024-02-27。


---

## #2 University of Science and Technology of China (USTC)

限定表面碼與洩漏控制研究群。

以一項具量化錯誤抑制證據的實驗區分硬體進步與容錯運算目標。

研究單位：
- [School of Physical Sciences](https://physics.ustc.edu.cn/main.htm)：量子資訊、超導電路及基礎物理
- [Hefei National Research Center for Physical Sciences at the Microscale](https://www.hfnl.ustc.edu.cn/zxjs/list.htm)：微尺度物質、量子物理與交叉實驗

限制：本輪是限定研究群盤點與一篇論文導讀，不代表全機構、所有分支或全部學門的成果已完成深挖。各單位與本篇的作者關係以 institutionLinks 為準；名單中的延伸單位不計為額外完成機構。

下一輪追問：
- 逐輪 syndrome 與校準資料是否可公開？
- 下一輪如何擴展到邏輯閘而非記憶體？

# 中國科大：微波洩漏抑制如何使表面碼跨入錯誤抑制區

All-microwave leakage suppression below the surface-code threshold

學門：X05
機構：University of Science and Technology of China (USTC)
關係：2025 年 PRL 署名包括 USTC 物理學院、合肥微尺度物質科學國家研究中心及校屬量子研究單位；本篇映射 USTC，不能因單位名稱有 CAS 而改算 CAS 總院。
機構 ni2026-002：2025 年 PRL 署名包括 USTC 物理學院、合肥微尺度物質科學國家研究中心及校屬量子研究單位；本篇映射 USTC，不能因單位名稱有 CAS 而改算 CAS 總院。 [1](<https://journals.aps.org/prl/abstract/10.1103/rqkg-dw31>) [2](<https://news.ustc.edu.cn/info/1048/93556.htm>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

清除洩漏帶來的額外閘錯誤，何時小於它移除的時間相關錯誤？

超導量子位會洩漏到計算子空間外，造成跨輪次相關錯誤；單純二能級 Pauli 噪聲模型因此可能高估糾錯能力。本題研究在每輪穩定子測量內插入微波洩漏清除，如何以有限碼距的邏輯錯誤率驗證整體收益，而非只報元件保真度。

## 前沿意義

問題在有洩漏、串擾及解碼器近似的真實記憶體上驗證隨碼距下降的邏輯錯誤；成果尚不包含通用容錯邏輯運算。

## 先備理論

- 穩定子碼與表面碼
- 開放量子系統與量子通道
- 時空解碼與統計估計

## 形式系統

```text
Pcomp=|0⟩⟨0|+|1⟩⟨1|；ℓ=1−Tr(Pcompρ)；Λ≈εL(d)/εL(d+2)
```

- ℓ 是洩漏人口，εL 是每輪邏輯錯誤率。
- d 是碼距，Λ>1 表示所比較碼距的錯誤抑制。

假設：
- 相同硬體與解碼評估條件；有限碼距不能推出任意尺度。

洩漏率與邏輯錯誤率是不同觀測量，兩者必須分別量測。

## 核心理論推導

### 1. 擴大噪聲狀態空間

```text
ρ=PcρPc+PlρPl+PcρPl+PlρPc
```

保留高能級人口及相干，才能追蹤洩漏重入引發的相關錯誤。 [1](<https://journals.aps.org/prl/abstract/10.1103/rqkg-dw31>)

成立條件：Pc 投影到 |0⟩、|1⟩，Pl=I−Pc；高能級與計算空間間相干尚未被任意忽略。

### 2. 比較完整校正週期

```text
Ecycle=Eread ∘ Ereset/LRU ∘ Esyndrome
```

以資料位洩漏清除與輔助位重設的完整通道計成本，不能只看清除成功率。 [1](<https://journals.aps.org/prl/abstract/10.1103/rqkg-dw31>) [3](<https://physics.aps.org/articles/v18/200>)

成立條件：僅為通道分解示意而非原脈衝的精確順序；洩漏清除和重設的額外噪聲及耗時必須計入整輪。

### 3. 由穩定子記錄形成偵測事件

```text
δs(a,t)=s(a,t)⊕s(a,t−1)
```

跨時間相關可由偵測事件關聯辨識，須用含洩漏資料校準解碼模型。 [1](<https://journals.aps.org/prl/abstract/10.1103/rqkg-dw31>)

成立條件：相同穩定子在連續兩輪可比較；初始化、終輪與邊界偵測事件須使用相應規則。

### 4. 分離初始化與每輪衰減

```text
Pfail(n)≈[1−A(1−2εL)ⁿ]/2
```

聯合不同輪數擬合 εL 與讀出邊界係數 A，避免把一次讀出錯誤算成每輪成本。 [1](<https://journals.aps.org/prl/abstract/10.1103/rqkg-dw31>)

成立條件：獨立同分布的有效邏輯翻轉近似、固定讀出邊界係數 A；若衰減非指數或相關長時存在，須改模型。

### 5. 跨碼距驗證淨收益

```text
εL(d+2)≈εL(d)/Λ
```

在相同條件對照開關清除機制，並對事件重抽樣，檢查 Λ 的區間是否仍大於一。 [1](<https://journals.aps.org/prl/abstract/10.1103/rqkg-dw31>)

成立條件：相同運作點、邏輯基底、解碼與輪次評估，並比較 d 與 d+2；Λ 是有限碼距經驗量。

## 證據與結果

PRL 摘要報告邏輯錯誤抑制因子 Λ=1.40(6)，支持此裝置與條件下增加碼距有收益。 [1](<https://journals.aps.org/prl/abstract/10.1103/rqkg-dw31>)

證據閱讀範圍：abstract
限制：限定量子記憶體及所測碼距；不是容錯電腦整機錯誤率。

40 輪後資料位洩漏降至 6.4(5)×10⁻⁴，相對對照抑制約 72 倍。 [1](<https://journals.aps.org/prl/abstract/10.1103/rqkg-dw31>)

證據閱讀範圍：abstract
限制：人口抑制倍數不能當邏輯錯誤改善倍數；額外控制誤差仍需衡量。

## 方法

- 分能級讀出與洩漏時間關聯分析。
- 將清除操作納入整輪控制誤差預算。
- 同資料條件比較碼距與解碼器。

## 未解問題

- 換用對相干誤差更敏感的週期基準，清除操作的淨誤差成本是否仍相同？（編輯延伸提案）[3](<https://physics.aps.org/articles/v18/200>)
- 在邏輯閘與晶格手術時，洩漏清除是否引入新的空間相關錯誤？（編輯延伸提案）[1](<https://journals.aps.org/prl/abstract/10.1103/rqkg-dw31>)

## 重現研究設計：重算不同碼距的邏輯衰減曲線

輸入：各碼距逐輪 syndrome、邏輯讀出、洩漏校準及解碼設定；目前未核實公開原始資料下載。

1. 整理原文碼距與輪數。
2. 取得含對照組的原始偵測事件。
3. 固定解碼器與訓練資料分割。
4. 重擬合每輪邏輯錯誤及信賴區間。
5. 重算 Λ 與洩漏人口抑制。
6. 檢查相關噪聲及額外清除成本。

基線：未啟用洩漏抑制的同裝置對照

診斷：
- 衰減擬合殘差
- 洩漏相關長度
- 解碼敏感度
- Λ 區間

交付：
- 版本與資料清單
- 對照圖表及誤差紀錄
- 無法重現項目與原因

計算資源：事件解碼可用 CPU 叢集；實驗需超導量子處理器及校準系統。
範圍：未取得逐輪資料前只能核對已發表摘要及方法脈絡。
預期用途：本輪只建立可核對的重現方案，尚未執行；須完成指定資料、程式與對照後才能報告重現程度。

## 閱讀次序

- [1](<https://journals.aps.org/prl/abstract/10.1103/rqkg-dw31>) 先讀研究問題、方法與限制。
- [2](<https://news.ustc.edu.cn/info/1048/93556.htm>) 核對機構關係。
- [3](<https://physics.aps.org/articles/v18/200>) 追查資料、方法背景與執行版本。

## 參考文獻

[1] Tan He, Weiping Lin, Rui Wang, Yuan Li, Jian-Wei Pan. Experimental Quantum Error Correction below the Surface Code Threshold via All-Microwave Leakage Suppression. 2025. peer-reviewed. https://journals.aps.org/prl/abstract/10.1103/rqkg-dw31
DOI: 10.1103/rqkg-dw31
查核範圍：核對期刊摘要、數值及作者單位；作者欄列部分作者，未宣稱讀到受限全文。

[2] University of Science and Technology of China. 中国科大实现低于阈值的表面码量子纠错研究. 2025. official. https://news.ustc.edu.cn/info/1048/93556.htm
DOI: 未提供
查核範圍：核對校方報告、研究單位與 PRL 連結。

[3] Joseph Emerson. Plugging Leaks in Quantum Computing. 2025. publisher-viewpoint. https://physics.aps.org/articles/v18/200
DOI: 未提供
查核範圍：閱讀 97 量子位記憶體、微波清除、輔助位重設及 interleaved benchmarking 限制。


---

## #3 University of Chinese Academy of Sciences (UCAS)

限定 UCAS 署名的系統生物學與胞外囊泡計算研究。

公開小資料便於從研究假設落實到可核對計算。

研究單位：
- [School of Life Sciences](https://bio.ucas.ac.cn/)：生命科學與科教融合培養
- [Hangzhou Institute for Advanced Study, UCAS](https://admission.ucas.ac.cn/info/ZhaoshengDanweiDetail/0C5EE6E2-3029-4855-BB6A-8C0E6C43CC74/8021632027)：生命健康與系統生物學；官方招生資料列重點實驗平台

限制：本輪是限定研究群盤點與一篇論文導讀，不代表全機構、所有分支或全部學門的成果已完成深挖。各單位與本篇的作者關係以 institutionLinks 為準；名單中的延伸單位不計為額外完成機構。

下一輪追問：
- tests 能重現哪些圖表而非僅成功啟動？
- 受控原始資料與純化對照可否合法取得？

# 國科大 SEVtras：從低 UMI 液滴辨認小型胞外囊泡

SEVtras: enrichment-based extracellular-vesicle droplet inference

學門：L01
機構：University of Chinese Academy of Sciences (UCAS)
關係：2023 年線上發表的原文列 UCAS、UCAS 杭州高等研究院系統生物學重點實驗室及中科院北京生命科學研究院。此處依 UCAS 署名映射國科大；趙方慶 2024 年新增的動物所任職不回填成原文單位。
機構 ni2026-003：2023 年線上發表的原文列 UCAS、UCAS 杭州高等研究院系統生物學重點實驗室及中科院北京生命科學研究院。此處依 UCAS 署名映射國科大；趙方慶 2024 年新增的動物所任職不回填成原文單位。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10864178/>) [2](<https://people.ucas.ac.cn/~fqzhao>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

極稀疏液滴中，富集分數與樣本組成偏差如何影響 sEV 認定及來源細胞分派？

標準單細胞流程常把低 RNA 含量液滴視為空滴，卻可能丟失胞外囊泡訊號。SEVtras 以基因集富集與迭代更新尋找 sEV 液滴，再推估樣本及細胞類型的相對分泌指標；關鍵是區分囊泡 RNA、游離 RNA 與細胞碎屑，且不把計算來源分派當直接追蹤。

## 前沿意義

方法將過去被丟棄的讀數轉為可分析訊號，但相似轉錄體與生合成能力只是來源推斷假設，無法單憑此建立囊泡傳遞的因果關係。

## 先備理論

- 單細胞計數模型
- 超幾何檢定與多重檢定
- EM 與秩相關
- 混合樣本反卷積

## 形式系統

```text
penrich(n;θ)=Pr[K≥kn]；ESAI=NsEV/Ncell
```

- θ 為自適應代表基因集。
- K 為抽樣命中基因數；ESAI 是液滴數比值。

假設：
- 低計數液滴仍保留可檢出的代表基因。
- 液滴捕捉率與處理程序會影響跨樣本比值。

ESAI 不是每個細胞每秒釋放的物理囊泡數。

## 核心理論推導

### 1. 從稀疏液滴到集合富集

```text
Pr(K≥k)=Σj≥k C(M,j)C(G−M,n−j)/C(G,n)
```

以檢出基因與候選 sEV 集合交集建立富集訊號。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10864178/>)

成立條件：超幾何虛無假設是固定 G 個基因中無放回抽 n 個，M 個為候選標記；生物表現並非真的均勻抽樣。

### 2. 迭代更新代表基因

```text
Zn←enrichment(xn,θ)；θ←高 Spearman(xg,Z) 基因
```

原文以 EM 脈絡交替更新液滴分數與基因集合；不額外宣稱通用似然單調性定理。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10864178/>)

成立條件：每次迭代使用同一資料轉換及背景集合；依原實作秩相關和選基因規則更新，不主張通用 EM 收斂定理。

### 3. 跨樣本整合

```text
θshared=vote(θ₁,…,θS)
```

先讓樣本各自收斂，再投票形成共同集合並重算分數，減少單樣本標記偏差。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10864178/>)

成立條件：各樣本已分別收斂且可對齊同一 gene universe；投票策略、集合大小與平手規則依原程式。

### 4. 以液滴數正規化

```text
ESAIs=NsEV,s/Ncell,s
```

提供與捕捉細胞數相對的指標；需另檢查解離與背景 RNA 改變分母的效應。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10864178/>)

成立條件：細胞液滴分母須大於零；跨樣本比較須相容捕獲與解離流程，ESAI 不是每個細胞的真實分泌率。

### 5. 來源細胞分派

```text
type(ev)=argmaxc[Similarityc+Biogenesisc]
```

PCA 空間近鄰細胞組成與 sEV 生合成基因富集共同給分；不相似者應排除。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10864178/>) [3](<https://github.com/bioinfo-biols/SEVtras>)

成立條件：需有相容 PCA 座標與可信細胞標籤；原文十近鄰及相似度門檻需保持，近鄰相似與生合成能力只是來源假設。

## 證據與結果

作者以細胞株、囊泡相關蛋白訊號及多組組織資料支持演算法能辨認 sEV 富集液滴。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10864178/>)

證據閱讀範圍：full-text
限制：驗證不表示所有低 UMI 液滴均為囊泡；組織、平台與污染仍可改變表現。

公開程式提供 sEV_recognizer 與 ESAI_calculator，含 tests 輸入供小規模功能與指標檢查。 [3](<https://github.com/bioinfo-biols/SEVtras>) [4](<https://ngdc.cncb.ac.cn/gsa-human/browse/HRA004708>)

證據閱讀範圍：full-text
限制：tests 不是全部研究資料；新增人類原始資料 HRA004708 為受控存取。

## 方法

- 重做富集迭代並追蹤基因集穩定性。
- 以背景污染、稀疏度及細胞比例做敏感度測試。
- 分開檢查樣本 ESAI 與來源細胞 ESAI_c。

## 未解問題

- 不同組織是否需要額外調整參數與代表基因集？（來源提出）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10864178/>)
- 加入實驗分離純化與細胞來源標記後，哪些錯誤分派仍無法辨識？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10864178/>)

## 重現研究設計：以作者 tests 重跑 sEV 與 ESAI 流程

輸入：作者 GitHub tests、sample_file、adata_cell.h5ad 與指定依賴；完整人類原始資料另需核准。

1. 固定倉庫 commit 與 Python/Scanpy 版本。
2. 驗證 tests 檔案與樣本名稱。
3. 執行 sEV_recognizer 並保存日誌。
4. 用輸出 sEV_SEVtras.h5ad 執行 ESAI_calculator。
5. 對照教學的液滴分類、ESAI 及來源細胞。
6. 變動門檻與近鄰數，列出結果敏感度。

基線：作者教學與 tests 預期輸出

診斷：
- 液滴數
- 基因集收斂
- ESAI 分母
- 未分派比例

交付：
- 版本與資料清單
- 對照圖表及誤差紀錄
- 無法重現項目與原因

計算資源：公開小資料可先試 CPU；依賴含 Scanpy、SciPy、GSEApy，原版環境需鎖定。
範圍：先重現作者小資料工作流，不能稱重現全部組織研究或受控原始數據。
預期用途：本導讀列出完整 pipeline 的後續重現方案，尚未完成；ESAI_celltype 的局部原始程式／資料結果由獨立重現報告記錄，不能擴張成全部 sEV 辨認與生物結論已重現。

## 部分原始結果重現

### CAS／UCAS：由原始液滴標籤重算三樣本 ESAI

原始論文：SEVtras delineates small extracellular vesicles at droplet resolution from single-cell transcriptomes (https://doi.org/10.1038/s41592-023-02117-1)
驗收位置：Results: Deconvoluting sEV secretion activity across various cell types；Fig. 3；來源表 Extend. 6b，交叉核對 Fig. 3a/3b、Extend. 6a
狀態：partial-original-result-reproduced
方法：執行作者固定 commit 的 ESAI_celltype 原函式。先閱讀原檔，僅用 AST 編譯該函式；將來源表 74,085 筆原始圖表液滴標籤分為 sEV 與 cell，保留樣本欄位並以單一 aggregate stratum 計算樣本 ESAI。obs／obsm 是最小相容資料介面；沒有重新推論細胞來源、訓練模型或生成合成資料。另以不同 source sheets 交叉核對計數。
範圍：僅重現三個樣本 ESAI 的計數比率主結果；原文單獨樣本平均 322% 明列未重現。這是公開 processed source data 與作者計算函式的局部原結果重現。

```json
{
  "target": {
    "locator": "Results: Deconvoluting sEV secretion activity across various cell types；Fig. 3；來源表 Extend. 6b，交叉核對 Fig. 3a/3b、Extend. 6a",
    "description": "從逐液滴已處理標籤重新計數，以作者函式計算樣本 ESAI=100×sEV droplets/cell droplets；主驗收為 MSC 369%、293F 274%、混合 320%。",
    "expected": {
      "ESAI_percent": {
        "MSCcell": 369,
        "293Fcell": 274,
        "MSCF1": 320
      }
    },
    "tolerance": {
      "absolutePercentagePoints": 0.5
    },
    "toleranceReason": "原文三個樣本比率均刊登為整數百分比，因此容差為 0.5 個百分點；兩個單獨樣本平均 322% 另外列為未重現比較。"
  },
  "observed": {
    "ESAI_percent": {
      "MSCcell": 368.7856870955462,
      "293Fcell": 273.5385144429161,
      "MSCF1": 319.57936147677407
    },
    "counts": {
      "MSCcell": {
        "sEVContainingDroplets": 19376,
        "cellContainingDroplets": 5254
      },
      "293Fcell": {
        "sEVContainingDroplets": 15909,
        "cellContainingDroplets": 5816
      },
      "MSCF1": {
        "sEVContainingDroplets": 21121,
        "cellContainingDroplets": 6609
      }
    },
    "absoluteDifferencesPercentagePoints": {
      "MSCcell": 0.21431290445377726,
      "293Fcell": 0.46148555708390404,
      "MSCF1": 0.4206385232259322
    },
    "meanOfTwoSingleSampleESAI_percent": 321.1621007692312,
    "sourceRows": 74085,
    "upstreamFunction": "SEVtras/functional.py:140-162 ESAI_celltype (unmodified AST)"
  },
  "checks": {
    "input_sha256_matches_manifest": true,
    "official_function_extracted_without_modification": true,
    "all_74085_source_rows_accounted_for": true,
    "independent_figure3a_counts_agree": true,
    "independent_mixture_sheets_agree": true,
    "MSCcell_matches_published_rounding": true,
    "293Fcell_matches_published_rounding": true,
    "MSCF1_matches_published_rounding": true
  },
  "unresolvedComparisons": [
    {
      "locator": "Results 同段：兩個單獨樣本 ESAI 平均值",
      "expected": {
        "mean_ESAI_percent": 322
      },
      "observed": {
        "mean_ESAI_percent": 321.1621007692312,
        "absoluteDifferencePercentagePoints": 0.8378992307688122
      },
      "tolerance": {
        "absolutePercentagePoints": 0.5
      },
      "reason": "公開計數的兩比率算術平均未落於 322% 的整數四捨五入區間。若先取整為 369%、274%，再平均 321.5% 並取整會得到 322%；這只是可能解釋，原文未明示此流程，仍不算已驗證，未用該假說取代原始計數結果。",
      "status": "not-reproduced"
    }
  ]
}
```

程式來源（author-implementation）：https://github.com/bioinfo-biols/SEVtras
固定版本：dfd2c7f2db3bfdf9b47e9a7592920dc1269c4313
授權：AGPL-3.0
執行官方 functional.py 的 ESAI_celltype 原函式，依公開來源液滴標籤建立最小 obs／obsm 介面；未安裝或執行完整 scanpy／EM pipeline。

本機執行程式：
- reproductions/scripts/reproduce_original_results.py：c21e3dea94f0015cd3245d95cbf0e6c522d7396d65a3373bb0b825210e81b63b
- reproductions/vendor/sevtras/SEVtras/functional.py：d5506d062000d0fbe4be8b3f5987571cfe7467f854d46e91b082ad06450d38d4

- 資料：https://static-content.springer.com/esm/art%3A10.1038%2Fs41592-023-02117-1/MediaObjects/41592_2023_2117_MOESM6_ESM.xlsx
  檔案：reproductions/data/sevtras/41592_2023_2117_MOESM6_ESM.xlsx
  SHA-256：29021c588d4f125bb45ee9656823c83eb1170705a85a2ed4cb14400cb76ac79a

重跑：
```sh
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 reproductions/scripts/reproduce_original_results.py
```

執行：2026-11-23T00:10:24.450838+00:00

實際環境：
```json
{
  "python": "3.9.12",
  "system": "Darwin",
  "machine": "x86_64",
  "numpy": "1.26.1",
  "scipy": "1.11.3",
  "pandas": "1.4.2",
  "openpyxl": "3.0.9",
  "matplotlib": "3.5.1",
  "device": "CPU",
  "networkDuringExecution": false
}
```

限制：從作者完成標註的液滴資料起算，未從 FASTQ／原始 UMI 重跑 EM 識別、UMAP、細胞來源 deconvolution 或 ESAI_c，也不驗證臨床預測。公開來源可支持三個樣本比率，不能補足未公開中間步驟或解釋平均值差異。
產物：reproductions/results/sevtras-esai-recomputed.csv, reproductions/results/sevtras-esai-reanalysis.png

## 閱讀次序

- [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10864178/>) 先讀研究問題、方法與限制。
- [2](<https://people.ucas.ac.cn/~fqzhao>) 核對機構關係。
- [3](<https://github.com/bioinfo-biols/SEVtras>) 追查資料、方法背景與執行版本。
- [4](<https://ngdc.cncb.ac.cn/gsa-human/browse/HRA004708>) 追查資料、方法背景與執行版本。

## 參考文獻

[1] Ruiqiao He, Junjie Zhu, Peifeng Ji, Fangqing Zhao. SEVtras delineates small extracellular vesicles at droplet resolution from single-cell transcriptomes. 2023. peer-reviewed. https://pmc.ncbi.nlm.nih.gov/articles/PMC10864178/
DOI: 10.1038/s41592-023-02117-1
查核範圍：閱讀全文方法、作者隸屬及資料聲明；2023 線上發表，卷頁為 Nature Methods 21 (2024) 259–266。

[2] University of Chinese Academy of Sciences. 赵方庆 — 中国科学院大学教师主页. 頁面未標年份. official. https://people.ucas.ac.cn/~fqzhao
DOI: 未提供
查核範圍：核對 UCAS 教學與履歷；原文單位仍以 2023 論文為準。

[3] SEVtras authors. SEVtras: source, tests and tutorials. 頁面未標年份. author-repository. https://github.com/bioinfo-biols/SEVtras
DOI: 未提供
查核範圍：閱讀 README 的兩階段 API、tests 與環境說明；本輪未執行完整 sEV_recognizer／ESAI_calculator pipeline；ESAI_celltype 的局部原結果另見重現報告。

[4] National Genomics Data Center. GSA-Human HRA004708. 頁面未標年份. author-repository. https://ngdc.cncb.ac.cn/gsa-human/browse/HRA004708
DOI: 未提供
查核範圍：核對資料頁明列 Controlled access；不可當作無條件可下載。


---

## #4 Nanjing University (NJU)

限定物理學院量子霍爾與偏振散射研究。

選能清楚區分理論自由度、實驗選擇律與宣稱邊界的研究。

研究單位：
- [School of Physics](https://physics.nju.edu.cn/)：凝態物理與量子輸運
- [Du Lab](https://du.nju.edu.cn/research/)：量子霍爾、拓撲物態與手性集體模

限制：本輪是限定研究群盤點與一篇論文導讀，不代表全機構、所有分支或全部學門的成果已完成深挖。各單位與本篇的作者關係以 institutionLinks 為準；名單中的延伸單位不計為額外完成機構。

下一輪追問：
- 原始偏振光譜及儀器校準可否重分析？
- 後續如何連結晶格分數拓撲態？

# 南京大學：分數量子霍爾液體的手性自旋二集體模

Chiral spin-two collective modes in fractional quantum Hall liquids

學門：P07
機構：Nanjing University (NJU)
關係：2024 年 Nature 論文含南京大學物理學院與固體微結構物理國家實驗室的作者，並與 Columbia、Princeton、Münster 等合作。校方及杜靈杰研究頁確認關係；不把凝態引力子模稱為基本引力子的發現。
機構 ni2026-004：2024 年 Nature 論文含南京大學物理學院與固體微結構物理國家實驗室的作者，並與 Columbia、Princeton、Münster 等合作。校方及杜靈杰研究頁確認關係；不把凝態引力子模稱為基本引力子的發現。 [1](<https://www.nature.com/articles/s41586-024-07201-w>) [2](<https://sslab.nju.edu.cn/sslab_en/20/94/c61666a794772/page.htm>) [4](<https://par.nsf.gov/servlets/purl/10572299>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

圓偏振光譜中的手性反轉，如何區分內部度規模與一般磁旋子或光學矩陣元差異？

分數量子霍爾液體的內部幾何可用面積不變度規描述。圓偏振共振非彈性光散射選擇不同角動量通道，讓中性自旋二激發的手性成為可觀測量。本題從導引中心幾何建立光譜選擇律，再檢查粒子電洞共軛、有限動量與無序的影響。

## 前沿意義

實驗把拓撲液體幾何與偏振可解析光譜接起來；有限溫度、無序與共振過程仍限制由光強反推普適幾何響應。

## 先備理論

- Landau 能級投影
- 分數量子霍爾拓撲序
- 線性響應與 Raman 散射

## 形式系統

```text
det g=1；O±=(Txx−Tyy)±2iTxy；I±(ω)=Σn|⟨n|O±|0⟩|²δ(ω−ωn0)
```

- g 為內部幾何度規。
- O± 為自旋 ±2 的四極響應記號，非基本時空引力場。

假設：
- 投影到指定 Landau 能級；須計有限厚度與能級混合修正。

理論譜函數與實際散射強度之間尚有共振矩陣元及儀器因素。

## 核心理論推導

### 1. 先投影動力學

```text
HLL=(1/2A)Σq V(q)|F(q)|²ρ̄qρ̄−q
```

去除高能迴旋自由度後，導引中心關聯決定中性低能譜。 [3](<https://arxiv.org/pdf/1106.3375v2>)

成立條件：強磁場、低能量且忽略 Landau 能級混合；V 為平移不變二體作用，略去常數自能，F 包含相應形狀因子。

### 2. 以度規變形辨識四極算子

```text
g=exp h；Tr h=0；δH=(∂H/∂gab)δgab
```

無跡變形保持面積，兩個剪切分量組成自旋二通道。這是依原文度規自由度所作的一般變分推導，並非逐字引述實驗論文的擬合式。 [3](<https://arxiv.org/pdf/1106.3375v2>)

成立條件：在正定度規的局部正交座標採對稱無跡 h；g=exp h 保持 det g=1，δH 是一般一階變分整理。

### 3. 轉為手性響應

```text
O±=(Txx−Tyy)±2iTxy
```

旋轉下的相位 e±2iθ 提供圓偏振散射的角動量選擇律。O± 是一般對稱張量分解記號；實測耦合還經過共振中間態。 [1](<https://www.nature.com/articles/s41586-024-07201-w>) [3](<https://arxiv.org/pdf/1106.3375v2>) [4](<https://par.nsf.gov/servlets/purl/10572299>)

成立條件：以對稱二階響應張量作一般理論導讀；角動量正負必須固定座標、磁場及入射／散射偏振慣例。

### 4. 由能譜到可見光峰

```text
I±(ω)∝Σn|⟨n|O±|0⟩|²δ(ω−ωn0)
```

對照兩個手性通道，並與有限動量磁旋子分開，而非只追一個峰。 [1](<https://www.nature.com/articles/s41586-024-07201-w>) [4](<https://par.nsf.gov/servlets/purl/10572299>)

成立條件：低溫線性響應與明確 O± 耦合；實測 RILS 另含共振中間態、背景及儀器響應，不能只用此譜函數取代。

### 5. 用填充因子與共軛作交叉控制

```text
ν: 1/3,2/5 ↔ 2/3,3/5
```

比較共軛態的偏振選擇，可檢查手性是否遵守理論關係；不只比較能量。 [1](<https://www.nature.com/articles/s41586-024-07201-w>) [4](<https://par.nsf.gov/servlets/purl/10572299>)

成立條件：同一最低 Landau 能級的近似粒子電洞共軛；有限厚度、能級混合及不同共振條件可能破壞理想對照。

### 6. 共振散射與背景的實驗判別

```text
B⊥=BT cosθ；qγ≈2kL sinθ；Iobs=R⊗IRILS+IPL
```

改變傾角時維持相同垂直場與填充因子，再比較峰位、線寬及偏振；背景發光與共振矩陣元不能用理想幾何譜權重取代。 [4](<https://par.nsf.gov/servlets/purl/10572299>)

成立條件：近背向散射；需處理折射與收集光學；原文不同傾角曾改變光譜儀狹縫，絕對強度不能直接相減。

## 證據與結果

原文報告 ν=1/3 與 2/5 的模手性為 −2，在 2/3 與 3/5 反向。 [1](<https://www.nature.com/articles/s41586-024-07201-w>) [4](<https://par.nsf.gov/servlets/purl/10572299>)

證據閱讀範圍：full-text
限制：手性正負須採原文場向及偏振約定；證據指向凝態中性集體模。

幾何理論將 FQH 關聯形狀的自由度表示為 unimodular 度規，提供四極激發的理論入口。 [3](<https://arxiv.org/pdf/1106.3375v2>)

證據閱讀範圍：full-text
限制：理論結構本身不保證所有樣本都具有可分辨長壽命光譜峰。

## 方法

- 分析不同圓偏振與填充因子的散射譜。
- 用 Landau 投影模型計四極譜權重。
- 比較磁場、溫度與有限動量系統誤差。

## 未解問題

- 如何把光學共振矩陣元與幾何譜權重分離，得到可跨樣本比較的積分和則？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-024-07201-w>)
- 在晶格分數 Chern 態中，缺乏連續旋轉對稱會如何改變手性及壽命？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-024-07201-w>)

## 重現研究設計：核對手性光譜與四極響應

輸入：原文及補充的偏振譜、填充因子、磁場方向、溫度和樣品參數；原始光譜可用性須另查。

1. 逐圖建立偏振及場向字典。
2. 取得原始譜與背景處理規則。
3. 使用同一線形與解析度重擬合峰。
4. 重算兩通道強度不對稱及區間。
5. 以小系統精確對角化計算投影四極譜。
6. 對照共軛填充態，分開有限尺寸與實驗誤差。

基線：原文填充因子配對與無手性對照模

診斷：
- 峰位與線寬
- 偏振消光比
- 共軛反轉
- 有限尺寸變化

交付：
- 版本與資料清單
- 對照圖表及誤差紀錄
- 無法重現項目與原因

計算資源：譜擬合用 CPU；多體對角化依軌域數快速增大；原實驗需低溫強磁場光學。
範圍：理論小系統只能檢查選擇律；不能替代實驗峰的獨立重現。
預期用途：本輪只建立可核對的重現方案，尚未執行；須完成指定資料、程式與對照後才能報告重現程度。

## 閱讀次序

- [1](<https://www.nature.com/articles/s41586-024-07201-w>) 先讀研究問題、方法與限制。
- [2](<https://sslab.nju.edu.cn/sslab_en/20/94/c61666a794772/page.htm>) 核對機構關係。
- [3](<https://arxiv.org/pdf/1106.3375v2>) 追查資料、方法背景與執行版本。
- [4](<https://par.nsf.gov/servlets/purl/10572299>) 閱讀實驗方法與替代解釋，與幾何理論分開核對。

## 參考文獻

[1] Jiehui Liang, Ziyu Liu, Zihao Yang, Yuelei Huang, Ursula Wurstbauer, Cory R. Dean, Ken W. West, Loren N. Pfeiffer, Lingjie Du, Aron Pinczuk. Evidence for chiral graviton modes in fractional quantum Hall liquids. 2024. peer-reviewed. https://www.nature.com/articles/s41586-024-07201-w
DOI: 10.1038/s41586-024-07201-w
查核範圍：核對期刊書目與摘要；另已讀 NSF 公開作者全文，詳見來源 B01-004-F。

[2] Nanjing University. 南京大学团队合作观察分数量子霍尔液体手性引力子模. 2024. official. https://sslab.nju.edu.cn/sslab_en/20/94/c61666a794772/page.htm
DOI: 未提供
查核範圍：核對校方研究報告及跨校合作，另查 Du Lab 研究頁。

[3] F. D. M. Haldane. Geometrical Description of the Fractional Quantum Hall Effect (v2). 2011. preprint. https://arxiv.org/pdf/1106.3375v2
DOI: 未提供
查核範圍：閱讀四頁原文：式 11 的高場條件、式 15 投影 Hamiltonian、式 22 的導引中心度規及式 23 面積保持變形生成元；期刊 DOI 10.1103/PhysRevLett.107.116801。

[4] Jiehui Liang, Ziyu Liu, Zihao Yang, Yuelei Huang, Ursula Wurstbauer, Cory R. Dean, Ken W. West, Loren N. Pfeiffer, Lingjie Du, Aron Pinczuk. Evidence for chiral graviton modes in fractional quantum Hall liquids — publicly archived author manuscript. 2024. accepted-manuscript. https://par.nsf.gov/servlets/purl/10572299
DOI: 10.1038/s41586-024-07201-w
查核範圍：閱讀 NSF 公開作者全文：署名、CP-RILS 幾何、低溫量測、光譜解析、有限動量、PL 背景與替代雙旋子解釋；沒有獨立重跑光譜資料。


---

## #5 Max Planck Society

限定兩所合作的重力波 Bayesian 推論。

選可逐式核查偏差、效率與物理誤差來源的研究。

研究單位：
- [Max Planck Institute for Gravitational Physics](https://www.aei.mpg.de/)：重力波波形、資料分析與基本引力
- [Max Planck Institute for Intelligent Systems, Tübingen](https://www.mpg.de/1342929/intelligent-systems-tuebingen)：機率機器學習、神經密度估計與智慧系統

限制：本輪是限定研究群盤點與一篇論文導讀，不代表全機構、所有分支或全部學門的成果已完成深挖。各單位與本篇的作者關係以 institutionLinks 為準；名單中的延伸單位不計為額外完成機構。

下一輪追問：
- 哪個 checkpoint 與 2023 事件表完全對應？
- 重尾及訓練外事件應使用何種失敗判準？

# 馬普 DINGO-IS：以重要性取樣校正神經重力波後驗

Neural importance sampling for gravitational-wave posterior verification

學門：E05
機構：Max Planck Society
關係：2023 年作者稿列 Max Planck Institute for Intelligent Systems 的 Dax、Wildberger、Macke、Schölkopf，以及 Max Planck Institute for Gravitational Physics 的 Green、Gair、Pürrer、Buonanno；兩所均屬 Max Planck Society。
機構 ni2026-005：2023 年作者稿列 Max Planck Institute for Intelligent Systems 的 Dax、Wildberger、Macke、Schölkopf，以及 Max Planck Institute for Gravitational Physics 的 Green、Gair、Pürrer、Buonanno；兩所均屬 Max Planck Society。 [1](<https://arxiv.org/pdf/2210.05686v2>) [2](<https://www.aei.mpg.de/>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

當神經提案未充分覆蓋多模態或長尾時，ESS 能否可靠暴露失敗，還需哪些獨立對照？

快速神經後驗若漏掉尾端或次模態，天體參數與模型證據都可能偏移。DINGO-IS 用可計算密度的 normalizing flow 提案，再用物理似然重新加權。研究重點是哪些錯誤可被校正、哪些可由有限樣本診斷，以及「證據無偏」與「對數證據無偏」的差別。

## 前沿意義

將攤銷推論與物理似然結合可降低事件分析成本，但有限樣本不能保證找到完全漏掉的後驗模態。

## 先備理論

- Bayesian 反問題
- 可逆神經密度估計
- 重要性取樣與蒙地卡羅誤差
- 重力波波形與噪聲譜

## 形式系統

```text
wi=L(d|θi)π(θi)/q(θi|d)；Ẑ=N⁻¹Σwi；ESS=(Σwi)²/Σwi²
```

- L(d|θi) 為固定應變資料 d 的似然，π 為所採先驗。
- Z 為 Bayesian evidence；q 必須能取樣及計算密度。

假設：
- q 覆蓋目標後驗支撐集。
- 誤差估計另需有限權重矩與足夠有效樣本。

重新加權校正的是既定似然與先驗下的推論，不會修正錯誤物理波形。

## 核心理論推導

### 1. 由模擬學習後驗提案

```text
minφ Eπ(θ)L(d|θ)[−log qφ(θ|d)]
```

這對應平均正向 KL，鼓勵覆蓋目標質量；有限訓練仍可能不足。 [1](<https://arxiv.org/pdf/2210.05686v2>)

成立條件：模擬資料依所定先驗與物理似然生成，q 可微且密度可算；正向 KL 覆蓋性不是有限訓練保證。

### 2. 明算重要性權重

```text
wi=L(d|θi)π(θi)/qφ(θi|d)
```

由變測度公式把快速提案轉為物理模型下的加權樣本，宜用 log 權重避免下溢。 [1](<https://arxiv.org/pdf/2210.05686v2>)

成立條件：θi 為 q 的樣本且 q 在目標非零處皆正；使用同一先驗、波形、頻段與噪聲功率譜。

### 3. 分開證據與後驗期望

```text
Ẑ=mean(w)；Ê[f]=Σwif(θi)/Σwi
```

前者在完整支撐及可積條件下無偏，後者自正規化在有限 N 通常有偏。 [1](<https://arxiv.org/pdf/2210.05686v2>)

成立條件：獨立取樣且 E_q|w| 有限；自正規化比值有限樣本有偏，Ẑ 無偏不推出 log Ẑ 無偏。

### 4. 從權重集中度看效率

```text
ε=ESS/N；σlogZ≈√[(1−ε)/(Nε)]
```

權重方差控制有效樣本數與近似對數證據誤差；極重尾時此誤差式可能失效。 [1](<https://arxiv.org/pdf/2210.05686v2>)

成立條件：此 σlogZ 是大樣本 delta-method 近似，需要有限權重二階矩；有限樣本 ESS 看不到完全漏取的模態。

### 5. 跨波形與傳統採樣驗證

```text
比較 p(θ|d,M₁)、p(θ|d,M₂) 及一維 JSD
```

把神經近似偏差、波形系統誤差與採樣誤差分開，避免用一個好看的邊際掩蓋聯合偏差。 [1](<https://arxiv.org/pdf/2210.05686v2>)

成立條件：先驗、資料、頻段與噪聲處理對齊後才比較演算法；一維 JSD 小不能證明聯合分布相同。

## 證據與結果

原文分析 42 個雙黑洞事件，兩種波形模型下中位取樣效率約 10%。 [1](<https://arxiv.org/pdf/2210.05686v2>)

證據閱讀範圍：full-text
限制：是該事件集與訓練範圍的統計，非所有重力波的固定效率。

與所用傳統採樣對照，研究報告對數證據的統計不確定度約降低十倍。 [1](<https://arxiv.org/pdf/2210.05686v2>)

證據閱讀範圍：full-text
限制：不表示 log Z 完全無偏，亦未移除噪聲或波形模型的系統誤差。

## 方法

- 固定先驗、波形及功率譜再比較演算法。
- 保存逐樣本 log 似然、先驗與提案密度。
- 重複取樣、檢查尾權重及獨立採樣對照。

## 未解問題

- 若 q 對一個真模態賦極小機率，高 ESS 的有限樣本是否仍可能誤導？（編輯延伸提案）[1](<https://arxiv.org/pdf/2210.05686v2>)
- 面對訓練外質量、自旋或非平穩噪聲，何時應自動切換傳統採樣？（編輯延伸提案）[1](<https://arxiv.org/pdf/2210.05686v2>)

## 重現研究設計：重做單一公開事件的重要性校正

輸入：Dingo 作者倉庫、相應 checkpoint、公開應變與功率譜、原文先驗及波形版本。

1. 固定歷史 commit、LALSuite 與 checkpoint。
2. 選原文已對照事件並重建相同頻段。
3. 產生提案樣本及 log q。
4. 重新計算每筆波形似然與權重。
5. 輸出 ESS、log Z 誤差與加權後驗。
6. 與原文表格及獨立 Bilby 結果比較。

基線：原文 GW150914 或 GW151012 的傳統採樣後驗

診斷：
- ESS
- 最大權重比例
- JSD
- 多次取樣 log Z 漂移

交付：
- 版本與資料清單
- 對照圖表及誤差紀錄
- 無法重現項目與原因

計算資源：權重重算可平行 CPU；原文重型波形曾用 64 核約十小時每事件，此數字非本機承諾；訓練需 GPU。
範圍：先重現一事件與一種波形，不推稱重現全部 42 事件。
預期用途：本輪只建立可核對的重現方案，尚未執行；須完成指定資料、程式與對照後才能報告重現程度。

## 閱讀次序

- [1](<https://arxiv.org/pdf/2210.05686v2>) 先讀研究問題、方法與限制。
- [2](<https://www.aei.mpg.de/>) 核對機構關係。
- [3](<https://github.com/dingo-gw/dingo>) 追查資料、方法背景與執行版本。

## 參考文獻

[1] Maximilian Dax, Stephen R. Green, Jonathan Gair, Michael Pürrer, Jonas Wildberger, Jakob H. Macke, Alessandra Buonanno, Bernhard Schölkopf. Neural Importance Sampling for Rapid and Reliable Gravitational-Wave Inference (author manuscript v2). 2023. preprint. https://arxiv.org/pdf/2210.05686v2
DOI: 未提供
查核範圍：讀取全文方法、表一、支撐集條件及作者單位；期刊 PRL 130,171403 已於 2023-04-26 發表，DOI 10.1103/PhysRevLett.130.171403。

[2] Max Planck Society. Max Planck Institute for Gravitational Physics. 頁面未標年份. official. https://www.aei.mpg.de/
DOI: 未提供
查核範圍：核對 MPI gravitational physics 與研究架構；另一研究所由 MPG 官方目錄確認。

[3] Dingo collaboration. Dingo: Deep INference for Gravitational-wave Observations. 頁面未標年份. author-repository. https://github.com/dingo-gw/dingo
DOI: 未提供
查核範圍：核對作者開源倉庫及訓練、推論入口；現行 main 不等同 2023 實驗版本。


---

## #6 Peking University (PKU)

限定 Deep Potential 與軟體共同開發相關研究。

選可從理論對稱一路核對至可執行原始軟體的論文。

研究單位：
- [Academy for Advanced Interdisciplinary Studies](https://www.aais.pku.edu.cn/)：機器學習與交叉計算科學
- [College of Engineering](https://www.coe.pku.edu.cn/)：計算力學、材料模擬與高能量密度物理

限制：本輪是限定研究群盤點與一篇論文導讀，不代表全機構、所有分支或全部學門的成果已完成深挖。各單位與本篇的作者關係以 institutionLinks 為準；名單中的延伸單位不計為額外完成機構。

下一輪追問：
- 哪個歷史 tag 與選定表格完全一致？
- 後續如何加入長程項及分布外認證？

# 北京大學 DeePMD-kit v2：從對稱局部能量到可微分原子勢

DeePMD-kit v2: symmetry-preserving energies, forces and validation

學門：X01
機構：Peking University (PKU)
關係：2023 年原始論文列 Duo Zhang 的北京大學前沿交叉學科研究院、Denghui Lu 的工學院相關中心等署名，另有多機構共同開發。此處不把所有開發者或 DeepModeling 組織都視為北大。
機構 ni2026-006：2023 年原始論文列 Duo Zhang 的北京大學前沿交叉學科研究院、Denghui Lu 的工學院相關中心等署名，另有多機構共同開發。此處不把所有開發者或 DeepModeling 組織都視為北大。 [1](<https://arxiv.org/pdf/2304.09409v1>) [2](<https://www.aais.pku.edu.cn/>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

在固定量子化學參考層級下，局部描述子、截斷及損失權重如何影響力誤差與長時間能量漂移？

機器學習原子勢需要同時滿足平移旋轉與同種原子置換對稱，且能量梯度應給出穩定力。DeePMD-kit v2 整合描述子、能量力聯合訓練與多種模型。本題檢查有限截斷環境如何產生可微能量，並區分低測試誤差、長時間動力學穩定與訓練分布外可靠性。

## 前沿意義

前沿在大尺度原子模擬的可驗證性與跨體系可用性；軟體支援很多模型，不表示單一局部模型已解決所有長程作用或化學轉移。

## 先備理論

- 統計力學與分子動力學
- 群對稱與原子描述子
- 自動微分
- 主動學習與分布外診斷

## 形式系統

```text
E(R)=Σi Ei(Di)；Fi=−∇RiE；L=pEℓE+pFℓF+pVℓV
```

- Di 為平滑局部環境描述子。
- ℓE、ℓF、ℓV 分別是能量、力與維里損失，單位不同。

假設：
- Born–Oppenheimer 參考勢能面與原文資料規格。
- 描述子 cutoff 及模型選項須明確記錄。

保守力由同一能量微分而來，但擬合出的勢能面仍可能在未取樣區域錯誤。

## 核心理論推導

### 1. 先消除平移自由度

```text
rij=Rj−Ri；Ni={j:rij<rc}
```

局部相對位置讓平移不變性成立，鄰居表與 cutoff 決定可見資訊。 [1](<https://arxiv.org/pdf/2304.09409v1>)

成立條件：週期體系使用一致最小影像及鄰居表；rc 固定且元素身分正確，局部建模本身不含無限長程作用。

### 2. 由嵌入構成對稱描述子

```text
Di=Invariant[{s(rij), r̂ij, Zj}j∈Ni]
```

以對稱聚合及內積等構造保留局部幾何，同種原子重標記不應改變能量。 [1](<https://arxiv.org/pdf/2304.09409v1>)

成立條件：Invariant 是模型類型的抽象記號；實際嵌入、對稱收縮與元素處理須選定一種 v2 描述子。

### 3. 平滑截止避免力跳躍

```text
s(rc)=0；按模型要求控制 s′(rc)
```

能量連續仍不足，微分後的力與應力也要穩定；需檢查 cutoff 鄰域。 [1](<https://arxiv.org/pdf/2304.09409v1>)

成立條件：截止函數需達訓練力／高階導數所要求的可微階數；鄰居進出也須保持數值一致。

### 4. 用同一能量產生力與維里

```text
Fi=−∂E/∂Ri；Ξ=−∂E/∂εstrain
```

聯合監督能量與導數可限制勢能面斜率，避免獨立回歸力破壞保守性。 [1](<https://arxiv.org/pdf/2304.09409v1>)

成立條件：E 對位置及應變可微；比較維里必須統一符號、體積與每原子正規化，固定參考電子結構方法。

### 5. 損失尺度及外插檢查

```text
L=pEℓE+pFℓF+pVℓV；σF=stdmodels(F)
```

調整權重時須保留量綱與每原子正規化；模型分歧是探索指標，並非已校準誤差界。 [1](<https://arxiv.org/pdf/2304.09409v1>)

成立條件：pE、pF、pV 配合各量的單位及正規化；模型分歧需獨立初始化或資料，仍非覆蓋率保證。

## 證據與結果

v2 論文提供多種 Deep Potential 描述子、模型與訓練部署能力，讓能量、力及相關性質使用共同軟體流程。 [1](<https://arxiv.org/pdf/2304.09409v1>)

證據閱讀範圍：full-text
限制：功能清單不等於每一模型在每個材料體系都已驗證。

原文跨資料集 benchmark 指出沒有一種描述子在所有資料上最準；壓縮後模型在所測平台有約 1–10 倍速度差異。 [1](<https://arxiv.org/pdf/2304.09409v1>)

證據閱讀範圍：full-text
限制：區間涵蓋不同平台與模型，非保證每種模型皆十倍加速；壓縮只支援指定描述子，精度與平滑性需另檢查。

## 方法

- 檢查平移旋轉置換與力協變性。
- 對照解析自動微分及有限差分力。
- 比較固定測試集與溫壓外插動力學。

## 未解問題

- 局部 cutoff 在離子或極化體系的誤差，如何與明確長程分項分離？（編輯延伸提案）[1](<https://arxiv.org/pdf/2304.09409v1>)
- 模型分歧很小但共同外插錯誤時，可用哪些新增量子化學點偵測？（編輯延伸提案）[1](<https://arxiv.org/pdf/2304.09409v1>)

## 重現研究設計：重跑一組作者 v2 小型勢能訓練與力測試

輸入：DeePMD-kit 歷史 v2 版本、作者範例資料與 input.json；完整研究各模型資料需另逐項確認。

1. 固定 v2 tag 及數值後端。
2. 核對元素順序、能量單位及 train/test 分割。
3. 重跑原設定訓練並保留 learning curve。
4. 測試旋轉、置換與有限差分力。
5. 比較原文對應誤差指標。
6. 做短 NVE 軌跡與 cutoff 敏感度診斷。

基線：作者對應範例的能量／力誤差與訓練曲線

診斷：
- 每原子能量誤差
- 力 RMSE
- 能量漂移
- 對稱誤差

交付：
- 版本與資料清單
- 對照圖表及誤差紀錄
- 無法重現項目與原因

計算資源：小範例可 CPU；原論文各大規模 benchmark 需另依模型與資料配置 GPU。
範圍：先驗證一個原版設定，不能把範例成功當作全部 v2 性能重現。
預期用途：本輪只建立可核對的重現方案，尚未執行；須完成指定資料、程式與對照後才能報告重現程度。

## 閱讀次序

- [1](<https://arxiv.org/pdf/2304.09409v1>) 先讀研究問題、方法與限制。
- [2](<https://www.aais.pku.edu.cn/>) 核對機構關係。
- [3](<https://github.com/deepmodeling/deepmd-kit>) 追查資料、方法背景與執行版本。
- [4](<https://pubmed.ncbi.nlm.nih.gov/37526163/>) 追查資料、方法背景與執行版本。

## 參考文獻

[1] Jinzhe Zeng, Duo Zhang, Denghui Lu, Han Wang. DeePMD-kit v2: A software package for deep potential models. 2023. preprint. https://arxiv.org/pdf/2304.09409v1
DOI: 未提供
查核範圍：閱讀作者稿描述子、訓練及作者單位；作者欄節錄。期刊 JCP 159,054801，2023-08-07，DOI 10.1063/5.0155600。

[2] Peking University. 北京大学前沿交叉学科研究院. 頁面未標年份. official. https://www.aais.pku.edu.cn/
DOI: 未提供
查核範圍：核對 AAIS 的北大隸屬；歷史作者關係另由原稿署名確認。

[3] DeepModeling developers. DeePMD-kit source and examples. 頁面未標年份. author-repository. https://github.com/deepmodeling/deepmd-kit
DOI: 未提供
查核範圍：核對官方開發倉庫、範例及文件入口；沒有把現行 main 稱作 v2 原版。

[4] Jinzhe Zeng, Duo Zhang, Denghui Lu. DeePMD-kit v2 — publication record. 2023. peer-reviewed. https://pubmed.ncbi.nlm.nih.gov/37526163/
DOI: 10.1063/5.0155600
查核範圍：核對期刊日期及北京大學相關作者單位；作者欄節錄。


---

## #7 Zhejiang University (ZJU)

限定超導量子處理器與多體相干研究。

選有原始程式與資料、可清楚區分製備和保護的成果。

研究單位：
- [School of Physics](https://physics.zju.edu.cn/)：量子多體、凝態與超導量子處理器
- [Institute of Optics and Quantum Information](https://physics.zju.edu.cn/2023/0907/c77282a2798817/page.htm)：量子資訊、量子操控與光學

限制：本輪是限定研究群盤點與一篇論文導讀，不代表全機構、所有分支或全部學門的成果已完成深挖。各單位與本篇的作者關係以 institutionLinks 為準；名單中的延伸單位不計為額外完成機構。

下一輪追問：
- 哪些圖可只以原始公開資料在 CPU 重算？
- 如何定義對任意初態而非 GHZ 的保護基準？

# 浙江大學：巨型 GHZ 相干與貓態疤痕離散時間晶體

Large GHZ states and cat-scar discrete-time-crystal protection

學門：P05
機構：Zhejiang University (ZJU)
關係：2024 年原文署名含浙江大學物理學院、杭州國際科創中心及量子晶片相關實驗室；研究另有 UCAS、中科院與合肥單位合作，本篇只依浙江大學作者映射 ZJU。
機構 ni2026-007：2024 年原文署名含浙江大學物理學院、杭州國際科創中心及量子晶片相關實驗室；研究另有 UCAS、中科院與合肥單位合作，本篇只依浙江大學作者映射 ZJU。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11470142/>) [2](<https://physics.zju.edu.cn/2025/0828/c69694a3076520/page.htm>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

觀察到週期倍增時，如何證明它保護了量子疊加的相干，而不只是經典磁化的交替？

多體 GHZ 疊加能顯示跨整個系統的相干，但也極易受噪聲破壞。本研究把大規模製備與 Floquet 貓態疤痕保護分開處理：製備達 60 個量子位，保護實驗則在 36 個量子位進行。導讀聚焦如何由準能量配對、奇偶振盪與有限系統相干估計判斷保護機制。

## 前沿意義

疤痕是熱化背景中的特殊態子空間；保護選定 GHZ 不表示任意量子資訊都受保護，也不等同容錯量子記憶體。

## 先備理論

- Floquet 理論
- 多體量子疤痕與熱化
- 量子態見證
- 超導量子控制

## 形式系統

```text
|GHZs,φ⟩=(|s⟩+eiφ|s̄⟩)/√2；UF=U₂U₁
```

- s 與 s̄ 為互補位元串。
- U₁ 含近 π 翻轉與小擾動，U₂ 為可調 Ising 型交互作用。

假設：
- 有限系統與選定初態；脈衝誤差及退相干不可忽略。

人口回返與非對角相干是不同量，必須一起量測。

## 核心理論推導

### 1. 以目標兩分支定義相干

```text
F=⟨GHZ|ρ|GHZ⟩=(ρss+ρs̄s̄)/2+Re(eiφρss̄)
```

人口與奇偶相位掃描共同約束 GHZ fidelity，僅有兩個亮態人口不足。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11470142/>)

成立條件：ρ 為同一 N 位系統密度矩陣，s 與 s̄ 正交且目標相位固定；讀出校正及非目標人口需列入。

### 2. 構造週期驅動

```text
UF=exp[−iΣj Jj Z̃j Z̃j+1]U₁；Z̃=cosλ Z+sinλ X
```

近全域翻轉與強相互作用形成週期二結構，微擾測試其穩定性。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11470142/>)

成立條件：每週期脈衝與 Ising 交互作用按原文次序，Z̃ 的旋轉軸及週期 T 固定；近 π 翻轉擾動需小且可控制。

### 3. 辨識準能量配對

```text
ε−−ε+≈π/T ⇒ exp[−in(ε−−ε+)T]≈(−1)ⁿ
```

兩個貓態疤痕準能量配對，使選定分支出現長壽命交替。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11470142/>)

成立條件：兩個相關 Floquet 態在指定初態有顯著權重；準能量只定義模 2π/T，近配對有限時間仍會去相位。

### 4. 檢查計算基底局域度

```text
IPRα=Σs|⟨s|φα⟩|⁴
```

理想兩分支貓態 IPR=1/2；需與熱化態及非理想驅動比較，且同看相干。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11470142/>)

成立條件：IPR 定義在計算基底且本徵向量歸一；兩分支等權貓態得 1/2，值依基底選擇而變。

### 5. 控制切換與相干衰減

```text
UF′=Xj UF Xj；C(n)=2|ρss̄(n)|
```

相應改變目標分支與驅動，使保護條件隨目標態切換；比較無驅動與無相互作用衰減。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11470142/>)

成立條件：Xj 需連同目標態與驅動作一致共軛；此為選定翻轉控制關係，不是所有誤差下的容錯保護。

## 證據與結果

原文展示 60 量子位 GHZ 製備，並在另一 36 量子位設定研究貓態疤痕的相干保護。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11470142/>)

證據閱讀範圍：full-text
限制：不得把兩個規模合併成「60 量子位保護已驗證」。

36 位保護實驗將 DTC 與等週期的無交互作用 Rabi 驅動比較；完全 idle 的相干衰減約為 DTC 的三倍快。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11470142/>)

證據閱讀範圍：full-text
限制：依特定初態、驅動與噪聲條件；不能當所有量子態或所有量子位數的通用壽命提升因子。

## 方法

- 將 GHZ 人口與相位掃描聯合擬合。
- 對比保護、自由演化及擾動條件。
- 小系統對角化檢查準能量與 IPR。

## 未解問題

- 當量子位數增大，實驗相干壽命與疤痕子空間偏離如何共同縮放？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11470142/>)
- 能否保護超過一對互補分支且仍能實施邏輯操作，而不失去局部可控性？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11470142/>)

## 重現研究設計：重分析作者 GHZ 相干與驅動對照圖

輸入：Zenodo 13785116、ghz-60q 原始程式及其環境；實驗裝置參數以論文補充為準。

1. 固定資料 DOI 與倉庫 commit。
2. 辨認 60 位製備與 36 位保護的檔案。
3. 重畫人口分布及奇偶相位掃描。
4. 重算 fidelity、相干包絡與誤差條。
5. 以原作者可行小系統程式核對準能量配對。
6. 比較各保護控制組，記錄資料處理差異。

基線：作者原圖與未保護控制組

診斷：
- 人口歸一化
- 奇偶對比度
- 擬合區間
- IPR 及準能量差

交付：
- 版本與資料清單
- 對照圖表及誤差紀錄
- 無法重現項目與原因

計算資源：圖表重分析可 CPU；小系統模擬依維度，完整 60 位態向量不可視為一般筆電工作。
範圍：重分析公開資料可核對處理流程，但不會獨立重做量子硬體實驗。
預期用途：本輪只建立可核對的重現方案，尚未執行；須完成指定資料、程式與對照後才能報告重現程度。

## 閱讀次序

- [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11470142/>) 先讀研究問題、方法與限制。
- [2](<https://physics.zju.edu.cn/2025/0828/c69694a3076520/page.htm>) 核對機構關係。
- [3](<https://github.com/ZJU-zbao/ghz-60q>) 追查資料、方法背景與執行版本。
- [4](<https://zenodo.org/records/13785116>) 追查資料、方法背景與執行版本。

## 參考文獻

[1] Zehang Bao, Shibo Xu, Zixuan Song, Qiujiang Guo, Biao Huang, H. Wang. Creating and controlling global Greenberger-Horne-Zeilinger entanglement on quantum processors. 2024. peer-reviewed. https://pmc.ncbi.nlm.nih.gov/articles/PMC11470142/
DOI: 10.1038/s41467-024-53140-5
查核範圍：閱讀全文 Floquet 模型、60/36 位區別、作者單位及資料程式聲明；作者欄節錄。

[2] Zhejiang University. 浙江大学物理学院研究进展. 2025. official. https://physics.zju.edu.cn/2025/0828/c69694a3076520/page.htm
DOI: 未提供
查核範圍：核對官方研究回顧引用的 2024 GHZ 工作與研究群。

[3] Zehang Bao and collaborators. ghz-60q: original analysis and simulation code. 頁面未標年份. author-repository. https://github.com/ZJU-zbao/ghz-60q
DOI: 未提供
查核範圍：核對原文指定倉庫；本輪未執行。

[4] Study authors. Data for Creating and controlling global Greenberger-Horne-Zeilinger entanglement on quantum processors. 2024. author-repository. https://zenodo.org/records/13785116
DOI: 10.5281/zenodo.13785116
查核範圍：核對原文資料聲明與 Zenodo 紀錄。


---

## #8 Tsinghua University

限定 scFoundation 合作群與單細胞機器學習。

以代表性大模型檢查資料規模、科學問題及可重現評估之間的差距。

研究單位：
- [Department of Automation — Life Foundation Model Laboratory](https://www.au.tsinghua.edu.cn/info/1062/3677.htm)：生命系統與單細胞基礎模型
- [Institute for AI Industry Research (AIR)](https://air.tsinghua.edu.cn/ndbg/newsletter2024zhongwen.pdf)：AI for Science；2024 官方年刊記載 scFoundation 合作

限制：本輪是限定研究群盤點與一篇論文導讀，不代表全機構、所有分支或全部學門的成果已完成深挖。各單位與本篇的作者關係以 institutionLinks 為準；名單中的延伸單位不計為額外完成機構。

下一輪追問：
- 能否取得完整預訓練來源去重名單？
- 哪些外部分割能檢查真正未見研究的轉移？

# 清華 scFoundation：讀深度條件化的單細胞基礎模型

scFoundation: read-depth-aware single-cell representation learning

學門：X02
機構：Tsinghua University
關係：2024 年清華官方報告明列自動化系張學工、電子系／AIR 馬劍竹與百圖生科宋樂合作。原文與作者程式均確認此合作；不把百圖生科的全部訓練資源或成果歸為清華單方。
機構 ni2026-008：2024 年清華官方報告明列自動化系張學工、電子系／AIR 馬劍竹與百圖生科宋樂合作。原文與作者程式均確認此合作；不把百圖生科的全部訓練資源或成果歸為清華單方。 [1](<https://pubmed.ncbi.nlm.nih.gov/38844628/>) [2](<https://www.au.tsinghua.edu.cn/info/1062/3677.htm>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

模型改善下游預測時，有多少來自生物表徵，有多少來自資料重疊、讀深度或下游訓練方式？

單細胞表現量同時反映生物狀態與測序深度，直接把數字當詞語可能混淆零值、掉落與真實低表現。scFoundation 用連續值嵌入、非對稱編解碼與來源／目標讀深度條件學習表徵，再接下游任務。本題重點是去噪與跨資料泛化是否可被獨立驗證。

## 前沿意義

大規模預訓練提供可轉移表示，但跨研究、病人及未見擾動的泛化仍需嚴格分割；補值不會創造新實驗觀測。

## 先備理論

- 單細胞統計與批次效應
- Transformer 與連續嵌入
- 自監督學習
- 外部分布驗證

## 形式系統

```text
hgene=egene+fvalue(xg)；x̂=Dec(Enc(xvisible,S,T),all genes)
```

- S、T 為來源與目標總讀數條件。
- 非零輸入稀疏性降低編碼成本，解碼涵蓋完整基因面板。

假設：
- 基因名稱與模型固定面板須對齊。
- 訓練與評估研究來源應分離。

條件化預測是由訓練分布推估表現值，不等同新的定量測序。

## 核心理論推導

### 1. 固定基因座標

```text
xraw→gene alignment→normalize/log
```

連續數值與基因身分一起輸入；缺失基因不能無條件視為真零。 [3](<https://github.com/biomap-research/scFoundation>)

成立條件：使用作者基因面板、計數轉換與索引；重複基因、未測基因及真正零表現須先明確區分。

### 2. 顯式保留讀深度

```text
input=(xlow,S,T)；target=xhigh
```

以降採樣構成條件恢復任務，避免標準化抹去總讀數訊息後無法辨識噪聲強度。 [1](<https://pubmed.ncbi.nlm.nih.gov/38844628/>) [3](<https://github.com/biomap-research/scFoundation>)

成立條件：降採樣僅用訓練可得高深度計數；S/T 的 log 尺度與作者 checkpoint 相容，評估不得使用隱藏目標。

### 3. 稀疏編碼與完整解碼

```text
H=Enc(nonzero/unmasked tokens)；x̂=Dec(H,all gene tokens)
```

將昂貴上下文編碼集中在有資訊的 token，同時保留完整輸出座標。 [3](<https://github.com/biomap-research/scFoundation>) [2](<https://www.au.tsinghua.edu.cn/info/1062/3677.htm>)

成立條件：作者編碼端採稀疏非零／未遮罩輸入，解碼端對齊完整面板；不能據此刪除零值的目標損失。

### 4. 只對任務遮罩建立重建目標

```text
Lmask=Σg∈M ℓ(x̂g,xtarget,g)
```

遮罩與降採樣需分別消融，避免把記住高表現基因誤當擾動機制學習。 [3](<https://github.com/biomap-research/scFoundation>)

成立條件：M 是訓練時隨機遮罩集合，目標來自相應原始 profile；式子是回歸結構而非補充材料的完整權重式。

### 5. 凍結表示後做可比較遷移

```text
zg=Enc/Dec(x)g；ŷ=ftask(z)
```

逐一固定 pooling、是否凍結及下游模型，才能歸因表示的增益。 [3](<https://github.com/biomap-research/scFoundation>)

成立條件：每項下游任務需固定 train/test split、pooling、凍結策略及模型容量；不同任務不能共用不相容的評分。

## 證據與結果

原文描述約一億參數、涵蓋約兩萬基因、使用超過五千萬人類單細胞表現譜預訓練的模型。 [1](<https://pubmed.ncbi.nlm.nih.gov/38844628/>)

證據閱讀範圍：abstract
限制：資料量是訓練規模，不是所有細胞狀態的代表性或因果知識保證。

原始摘要報告基因表現增強、藥物反應、擾動預測、細胞註解與基因模組任務的實驗改善，作者程式分別提供對應流程。 [1](<https://pubmed.ncbi.nlm.nih.gov/38844628/>) [3](<https://github.com/biomap-research/scFoundation>)

證據閱讀範圍：abstract
限制：此處未取得完整期刊補充表逐項稽核，不引入未讀數字；不能將作者當時的比較擴張成目前所有任務最佳。

## 方法

- 先依研究／供者分割，再比較嵌入。
- 以讀深度與降採樣分層測量表現。
- 與 PCA、簡單正規化及相同下游模型比較。

## 未解問題

- 同一供者或公開資料集若同時出現在預訓練與測試，如何量化樂觀偏差？（編輯延伸提案）[1](<https://pubmed.ncbi.nlm.nih.gov/38844628/>) [3](<https://github.com/biomap-research/scFoundation>)
- 在未見的細胞類型與擾動組合上，讀深度恢復是否仍保存差異表現方向？（編輯延伸提案）[3](<https://github.com/biomap-research/scFoundation>)

## 重現研究設計：重跑凍結表徵及一個下游任務

輸入：作者倉庫、相應 checkpoint、基因索引、作者任務資料與分割；預訓練全資料另行盤點。

1. 固定 checkpoint、commit 與基因清單。
2. 檢查原始計數及 S/T 的定義。
3. 選擇一個作者下游任務與原分割。
4. 重跑表徵並記錄 pooling 與凍結設定。
5. 用相同下游模型比較簡單表示及模型表示。
6. 另做研究來源隔離測試，分開原結果重現與新增評估。

基線：作者原任務設定以及同一資料分割的簡單表示

診斷：
- 基因對齊率
- 讀深度分層誤差
- 資料重疊
- 未見擾動表現

交付：
- 版本與資料清單
- 對照圖表及誤差紀錄
- 無法重現項目與原因

計算資源：主要推論及下游訓練建議 GPU；每細胞完整基因嵌入很大，依作者流程即時計算。
範圍：不重新訓練五千萬細胞基礎模型；只重現指定 checkpoint 的一項下游流程。
預期用途：本輪只建立可核對的重現方案，尚未執行；須完成指定資料、程式與對照後才能報告重現程度。

## 閱讀次序

- [1](<https://pubmed.ncbi.nlm.nih.gov/38844628/>) 先讀研究問題、方法與限制。
- [2](<https://www.au.tsinghua.edu.cn/info/1062/3677.htm>) 核對機構關係。
- [3](<https://github.com/biomap-research/scFoundation>) 追查資料、方法背景與執行版本。

## 參考文獻

[1] Minsheng Hao, Jing Gong, Xin Zeng, Chiming Liu, Yucheng Guo, Xingyi Cheng, Taifeng Wang, Jianzhu Ma, Xuegong Zhang, Le Song. Large-scale foundation model on single-cell transcriptomics. 2024. peer-reviewed. https://pubmed.ncbi.nlm.nih.gov/38844628/
DOI: 10.1038/s41592-024-02305-7
查核範圍：核對原始論文摘要與書目；期刊全文受限，具體可執行設定以作者倉庫為依據。

[2] Tsinghua University. 清华大学自动化系生命基础模型实验室合作发表人工智能细胞大模型. 2024. official. https://www.au.tsinghua.edu.cn/info/1062/3677.htm
DOI: 未提供
查核範圍：核對自動化系、電子系／AIR 與百圖生科的明確合作。

[3] scFoundation authors. scFoundation: models and downstream pipelines. 頁面未標年份. author-repository. https://github.com/biomap-research/scFoundation
DOI: 未提供
查核範圍：閱讀作者 README、基因面板、表徵與 GEARS 路線；未宣稱已執行或讀完未取得補充資料。


---

## #9 French National Centre for Scientific Research (CNRS)

限定 IJCLab／LLR 的量子多體核計算。

選能逐式核查量子資源節省究竟來自哪個模型結構的工作。

研究單位：
- [Laboratoire de physique des 2 infinis — Irène Joliot-Curie (IJCLab)](https://www.in2p3.cnrs.fr/fr/recherche)：核理論、粒子與天體物理；UMR 9012
- [Laboratoire Leprince-Ringuet (LLR)](https://llr.in2p3.fr/annuaire)：粒子物理與相關量子計算；École polytechnique／CNRS 共同單位

限制：本輪是限定研究群盤點與一篇論文導讀，不代表全機構、所有分支或全部學門的成果已完成深挖。各單位與本篇的作者關係以 institutionLinks 為準；名單中的延伸單位不計為額外完成機構。

下一輪追問：
- 可否取得原始測量核及協方差？
- 哪種非可因子化多體模型適合下一輪？

# CNRS：以兩量子位量測生成座標核求解 Lipkin 模型

Two-qubit generator-coordinate kernels for the Lipkin model

學門：P05
機構：French National Centre for Scientific Research (CNRS)
關係：2024 年 PRC 論文兩位作者署名 IJCLab（Université Paris-Saclay／CNRS-IN2P3），Yann Beaujeault-Taudière 另署 LLR（École polytechnique／CNRS）。均是共同研究單位，不能稱 CNRS 單獨擁有。
機構 ni2026-009：2024 年 PRC 論文兩位作者署名 IJCLab（Université Paris-Saclay／CNRS-IN2P3），Yann Beaujeault-Taudière 另署 LLR（École polytechnique／CNRS）。均是共同研究單位，不能稱 CNRS 單獨擁有。 [1](<https://arxiv.org/pdf/2312.04703v1>) [2](<https://www.in2p3.cnrs.fr/fr/recherche>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

核的取樣誤差經 N 次方與近奇異重疊矩陣放大後，量子量測還能否給出穩定低能譜？

生成座標法將多體態展開於非正交平均場組態，計算難點轉為 Hamiltonian 與重疊核。本研究利用 Lipkin 模型的可因子化結構，把核量測降為兩量子位電路，再於經典電腦解廣義本徵問題。關鍵並非把任意 N 體波函數壓入兩位，而是明確利用特殊對稱。

## 前沿意義

前沿是量子子程序與非正交多體變分基底的分工，以及噪聲正則化；原文使用 IBM Lagos 噪聲模擬器，兩位成本依賴 Lipkin 集體結構，不能外推為一般核子問題常數成本。

## 先備理論

- 角動量代數與 Lipkin 模型
- 生成座標變分法
- 非正交廣義本徵問題
- 量子測量與誤差緩解

## 形式系統

```text
H=εJz+(V/2)(J+²+J−²)；|Ψ⟩=Σq fq|Φ(q)⟩；Hf=ENf
```

- Nqq′=⟨Φ(q)|Φ(q′)⟩ 為重疊矩陣，N 同時也常指粒子數，閱讀時應區別。
- χ=V(Nparticles−1)/ε 是無量綱耦合。

假設：
- 全對稱集體自旋子空間與原文乘積生成態。

量子子程序設計用來提供核元素；原文數值測試含噪聲模擬，非獨立量子硬體實驗。非正交混合與能譜求解在經典端完成。

## 核心理論推導

### 1. 選擇可因子化生成態

```text
|Φ(q)⟩=|u(q)⟩⊗Nparticles
```

以不同平均場方向建立非正交變分空間，保留超越單一平均場的組態混合。 [1](<https://arxiv.org/pdf/2312.04703v1>)

成立條件：Lipkin 全對稱集體自旋與所有粒子相同單體旋量；一般糾纏生成態不滿足此乘積化約。

### 2. 化約重疊與一體核

```text
i=⟨u|u′⟩；Nqq′=iᴺ；⟨Φ|Jz|Φ′⟩=(N/2)ziᴺ⁻¹
```

一體轉移振幅與單位重疊可由少量量子位電路估計。 [1](<https://arxiv.org/pdf/2312.04703v1>)

成立條件：i、z 為同一對旋量的複數轉移元素；Jz=(1/2)Σσz，不能把重疊 i 誤作虛數單位。

### 3. 化約二體交互作用

```text
⟨Φ|Jx²−Jy²|Φ′⟩=N(N−1)(x²−y²)iᴺ⁻²/4
```

二體項使用乘積結構，實際多體資訊依賴已知解析因子化。 [1](<https://arxiv.org/pdf/2312.04703v1>)

成立條件：x,y 為 σx、σy 轉移元素，H 交互作用等於 V(Jx²−Jy²)；相同粒子平方差項抵消。

### 4. 測核而非直接製備完整多體態

```text
ancilla interference → Re/Im(i,x,y,z)
```

兩量子位干涉電路量測轉移振幅，再組裝核；shot 誤差會經高次方傳播。 [1](<https://arxiv.org/pdf/2312.04703v1>)

成立條件：兩位含干涉輔助位且電路須能準備所選單體旋量；有限 shots 與讀出誤差需傳播到所有核元素。

### 5. 穩定解廣義本徵問題

```text
N=U diag(λ)U†；H̃=λ⁻¹ᐟ²U†HUλ⁻¹ᐟ²
```

只保留可信正特徵值方向再求能譜；截斷會改變變分空間，需掃描穩定窗。 [1](<https://arxiv.org/pdf/2312.04703v1>)

成立條件：理想重疊矩陣半正定；只在保留正特徵值子空間逆平方根，截斷及噪聲可能使能量失去變分上界。

## 證據與結果

原文提出兩量子位核量測流程，並以 Lipkin 模型測試生成座標混合的能譜計算。 [1](<https://arxiv.org/pdf/2312.04703v1>)

證據閱讀範圍：full-text
限制：量子位數小來自模型因子化，不是一般 N 體問題的通用壓縮定理。

原文以 IBM Lagos backend 的噪聲模擬器測試，並以零噪聲外推與 scaling 修正核元素；低激發態較容易保持精度。 [1](<https://arxiv.org/pdf/2312.04703v1>)

證據閱讀範圍：full-text
限制：不是實體硬體執行證據；高激發態與較大粒子數對核誤差更敏感，截斷與緩解設定須完整公開。

## 方法

- 用集體自旋精確對角化作經典參照。
- 比較解析核、有限 shots 與 Lagos 噪聲模擬核。
- 掃描重疊譜截斷與生成座標網格。

## 未解問題

- 能否以核協方差自動選取重疊譜截斷，避免事後挑選最接近精確能量的設定？（編輯延伸提案）[1](<https://arxiv.org/pdf/2312.04703v1>)
- 放棄 Lipkin 乘積因子化後，哪些核仍可用少量量子位測得而不丟失關聯？（編輯延伸提案）[1](<https://arxiv.org/pdf/2312.04703v1>)

## 重現研究設計：重算 Lipkin 核矩陣與噪聲穩定窗

輸入：原文 Hamiltonian、生成座標網格、電路與 Lagos backend 噪聲參數；未核實有完整作者程式與逐 shot 模擬資料公開。

1. 固定粒子數、χ 及座標網格。
2. 先解析重建重疊與 Hamiltonian 核。
3. 對照集體自旋精確對角化能譜。
4. 依原文電路估計有限 shots 核。
5. 掃描重疊特徵值截斷及噪聲強度。
6. 取得作者噪聲後端版本與核資料後比較原圖；若自行實作，明列為獨立方法驗證。

基線：相同粒子數與耦合的精確多體能譜

診斷：
- 核 Hermitian 誤差
- 最小重疊特徵值
- 能量殘差
- 截斷穩定窗

交付：
- 版本與資料清單
- 對照圖表及誤差紀錄
- 無法重現項目與原因

計算資源：經典核、小矩陣與兩位噪聲電路模擬可用 CPU；須鎖定 Lagos backend 模型及模擬器版本，無需聲稱取得真實硬體。
範圍：目前只能規劃方法重建，未取得作者原程式／核資料前不稱原始結果重現。
預期用途：本輪只建立可核對的重現方案，尚未執行；須完成指定資料、程式與對照後才能報告重現程度。

## 閱讀次序

- [1](<https://arxiv.org/pdf/2312.04703v1>) 先讀研究問題、方法與限制。
- [2](<https://www.in2p3.cnrs.fr/fr/recherche>) 核對機構關係。
- [3](<https://doi.org/10.1103/PhysRev.89.1102>) 追查資料、方法背景與執行版本。

## 參考文獻

[1] Yann Beaujeault-Taudière, Denis Lacroix. Solving the Lipkin model using quantum computers with two qubits only with a hybrid quantum-classical technique based on the generator coordinate method. 2023. preprint. https://arxiv.org/pdf/2312.04703v1
DOI: 未提供
查核範圍：閱讀全文核化約、廣義本徵方程、IBM Lagos noisy emulator 測試與作者隸屬；非實體硬體實驗。期刊 PRC 109,024327，2024-02-27，DOI 10.1103/PhysRevC.109.024327。

[2] CNRS. CNRS Nucléaire & Particules — Recherche et laboratoires. 頁面未標年份. official. https://www.in2p3.cnrs.fr/fr/recherche
DOI: 未提供
查核範圍：官方目錄核對 IJCLab UMR 9012 與 LLR UMR 7638，保留共同研究單位性質。

[3] David Lawrence Hill, John Archibald Wheeler. Nuclear Constitution and the Interpretation of Fission Phenomena. 1953. peer-reviewed. https://doi.org/10.1103/PhysRev.89.1102
DOI: 10.1103/PhysRev.89.1102
查核範圍：核對生成座標／集體描述歷史背景及原始書目，不以歷史文獻支撐 2024 硬體數據。


---

## #10 Shanghai Jiao Tong University (SJTU)

限定附屬醫院合作的空間免疫研究與計算整合。

以具體作者署名建立跨機構合作路徑，避免誤認演算法主導機構。

研究單位：
- [Shanghai Immune Therapy Institute](https://www.shsmu.edu.cn/english/info/1247/1552.htm)：腫瘤免疫、慢性炎症與免疫治療；醫學院／仁濟合作單位
- [Renji Hospital — tumor microenvironment research](https://www.shsmu.edu.cn/english/info/1335/4028.htm)：附屬仁濟醫院腫瘤微環境與免疫細胞研究；GUI Jun 官方研究頁

限制：本輪是限定研究群盤點與一篇論文導讀，不代表全機構、所有分支或全部學門的成果已完成深挖。各單位與本篇的作者關係以 institutionLinks 為準；名單中的延伸單位不計為額外完成機構。

下一輪追問：
- 原始切片與模態配準資訊是否完整公開？
- 如何以獨立空間實驗核實新推定子群？

# 上海交大合作 SpatialGlue：空間多組學的雙層注意力整合

SpatialGlue: spatial and cross-modality graph integration

學門：L01
機構：Shanghai Jiao Tong University (SJTU)
關係：2024 年論文 Lai Guan Ng 署名 Shanghai Immune Therapy Institute、上海交通大學醫學院附屬仁濟醫院。這是 SJTU 附屬醫院研究者參與的合作，不是 Jinmiao Chen 的主導演算法團隊整體隸屬 SJTU。
機構 ni2026-010：2024 年論文 Lai Guan Ng 署名 Shanghai Immune Therapy Institute、上海交通大學醫學院附屬仁濟醫院。這是 SJTU 附屬醫院研究者參與的合作，不是 Jinmiao Chen 的主導演算法團隊整體隸屬 SJTU。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11399094/>) [2](<https://www.shsmu.edu.cn/english/info/1247/1552.htm>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

在邊界、稀少細胞與模態品質不均的區域，圖平滑與跨模態一致性會保留訊號還是抹去差異？

同一切片的 RNA、蛋白與染色質資料各有噪聲及解析度。SpatialGlue 先在每模態整合空間鄰居與表現相似圖，再以位置相關注意力整合模態。本題檢查這種結構如何保存組織邊界，以及模型注意力能否支持生物學詮釋而不被當作因果權重。

## 前沿意義

多模態空間表示有機會辨認單一測量遺漏的結構，但一致性損失可能強迫真實模態特異訊號對齊。

## 先備理論

- 圖卷積與注意力模型
- 空間組學預處理
- 跨模態表示學習
- 空間統計與外部標記驗證

## 形式系統

```text
Yim=Σg αimg Himg；Zi=Σm βim Yim；L=Lrecon+Lcorr
```

- g 區分空間圖與特徵圖，m 區分模態。
- α、β 是可學習整合係數，非因果效應。

假設：
- 模態對應同一組或可對齊的位置。
- 特徵正規化與圖鄰居設定依技術而異。

域分群是組織結構假設，不能直接把每個群命名成純細胞類型。

## 核心理論推導

### 1. 每模態保留兩種鄰近

```text
As=spatial-kNN；Af,m=feature-kNN(Xm)
```

空間近與分子相似不相同，分別建圖可避免在輸入階段強迫兩者等價。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11399094/>)

成立條件：各模態有相同且已對齊的 spot 索引；空間距離與正規化特徵距離分別定義，k 與邊對稱化固定。

### 2. 共享編碼器產生雙圖表示

```text
Hs,m=GCNm(Xm,As)；Hf,m=GCNm(Xm,Af,m)
```

同模態共享權重，讓差異主要來自圖結構而非任意兩套特徵尺度。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11399094/>)

成立條件：同模態空間圖及特徵圖用共享 GCN 參數；鄰接矩陣的自迴圈與正規化一致。

### 3. 模態內與模態間注意力

```text
Ym=αs,mHs,m+αf,mHf,m；Z=ΣmβmYm
```

逐位置分配兩層權重，允許不同區域依賴不同訊號來源。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11399094/>)

成立條件：同層輸出維度相容，注意力權重按相應圖／模態歸一；高權重不等於因果必要性。

### 4. 從整合表示重建原模態

```text
Lrecon=Σmγm‖Xm−Dm(Z,As)‖F²
```

模態特定解碼器保留各自測量空間；權重需依平台固定並記錄。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11399094/>)

成立條件：模態特定 decoder 輸出到原文預處理空間；γ 依平台固定，不由測試標註挑選最佳值。

### 5. 約束跨模態往返

```text
Lcorr=Σmηm‖Ym−Eother(Dother(Ym))‖F²
```

用另一模態的解碼再編碼檢查潛空間相容，不只要求兩個表現矩陣數值相近。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11399094/>)

成立條件：本式為期刊兩模態的往返 correspondence loss；原文總損失沒有加入此處未讀取的對抗項。

## 證據與結果

作者在多種空間 RNA／蛋白與表觀組學資料上呈現較細的組織域解析，包括腦皮層層次。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11399094/>)

證據閱讀範圍：full-text
限制：對照限於所選資料與評分，不能推論所有空間平台都一致改善。

脾臟案例辨識位於不同區域的巨噬細胞子群，RNA 與蛋白對不同區域的整合權重不同。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11399094/>)

證據閱讀範圍：full-text
限制：子群詮釋依標記與空間證據；注意力權重不是調控因果或免疫治療效果。

## 方法

- 對照空間圖、特徵圖與雙注意力消融。
- 檢查重建及 correspondence loss 的分別影響。
- 用外部標記與組織切片檢查域邊界。

## 未解問題

- 若模態局部錯位或缺測，跨模態一致性是否會產生錯誤邊界？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11399094/>)
- 移除一個高權重模態後的效能變化，是否支持對注意力的解釋？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11399094/>)

## 重現研究設計：重跑一張作者公開空間多組學切片

輸入：SpatialGlue 作者倉庫、官方教學對應資料、預處理及平台權重設定。

1. 固定 commit、資料版本與位置對應。
2. 重建作者空間與特徵近鄰圖。
3. 以原平台權重及 epoch 訓練。
4. 重畫整合域與兩層注意力。
5. 比較作者域標註與基線方法。
6. 增加取消 correspondence 或打亂一模態的診斷，但與原結果分開報告。

基線：作者對應切片的原始分群及單模態對照

診斷：
- 空間位置一致
- ARI 等外部指標
- 域邊界
- 模態權重穩定性

交付：
- 版本與資料清單
- 對照圖表及誤差紀錄
- 無法重現項目與原因

計算資源：小切片可試 CPU，較大圖建議 GPU；峰值記憶體隨點數與圖規模增長。
範圍：一張切片的流程重現不代表全部平台或細胞亞群結論皆獨立驗證。
預期用途：本輪只建立可核對的重現方案，尚未執行；須完成指定資料、程式與對照後才能報告重現程度。

## 閱讀次序

- [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11399094/>) 先讀研究問題、方法與限制。
- [2](<https://www.shsmu.edu.cn/english/info/1247/1552.htm>) 核對機構關係。
- [3](<https://github.com/JinmiaoChenLab/SpatialGlue>) 追查資料、方法背景與執行版本。
- [4](<https://spatialglue-tutorials.readthedocs.io/en/latest/index.html>) 追查資料、方法背景與執行版本。

## 參考文獻

[1] Yahui Long, Kok Siong Ang, Raman Sethi, Lai Guan Ng, Jinmiao Chen. Deciphering spatial domains from spatial multi-omics with SpatialGlue. 2024. peer-reviewed. https://pmc.ncbi.nlm.nih.gov/articles/PMC11399094/
DOI: 10.1038/s41592-024-02316-4
查核範圍：閱讀全文圖模型、公式 13–17、仁濟醫院署名與結果；作者欄節錄。

[2] Shanghai Jiao Tong University School of Medicine. Shanghai Immune Therapy Institute — SJTU School of Medicine. 2022. official. https://www.shsmu.edu.cn/english/info/1247/1552.htm
DOI: 未提供
查核範圍：查得醫學院與仁濟醫院共同建設 SITI 的官方說明；原文歷史署名另由 PMC 全文核對。

[3] Jinmiao Chen Lab. SpatialGlue source. 頁面未標年份. author-repository. https://github.com/JinmiaoChenLab/SpatialGlue
DOI: 未提供
查核範圍：核對原始倉庫與使用文件。

[4] SpatialGlue authors. SpatialGlue tutorials and datasets. 頁面未標年份. author-repository. https://spatialglue-tutorials.readthedocs.io/en/latest/index.html
DOI: 未提供
查核範圍：核對作者教學的 lymph node、SPOTS、Stereo-CITE-seq 與 spatial-ATAC-RNA 路線。


---

## #11 Helmholtz Association of German Research Centres

限定 Helmholtz Munich 計算生物與計算健康群。

以參照映射和供者層次分析示範母機構內一個明確研究群。

研究單位：
- [Institute of Computational Biology, Helmholtz Munich](https://www.helmholtz-munich.de/en/icb)：單細胞、計算生物與多組學機器學習
- [Computational Health Center, Helmholtz Munich](https://www.helmholtz-munich.de/en/computational-health-center)：計算健康、AI 與跨尺度生醫資料

限制：本輪是限定研究群盤點與一篇論文導讀，不代表全機構、所有分支或全部學門的成果已完成深挖。各單位與本篇的作者關係以 institutionLinks 為準；名單中的延伸單位不計為額外完成機構。

下一輪追問：
- 哪個原版環境可完整重跑圖表？
- 下一輪應擴展到 Helmholtz 的哪個不同研究中心？

# Helmholtz scPoli：同時學習細胞與樣本層次的整合表示

scPoli: sample embeddings and cell prototypes for atlas mapping

學門：L01
機構：Helmholtz Association of German Research Centres
關係：2023 年作者 Carlo De Donno、Mohammad Lotfollahi、Fabian J. Theis 等列 Helmholtz Center Munich 計算生物研究所；Helmholtz 官方中心名錄確認 Munich 為母協會成員。原文亦有 TUM、Sanger 合作，不能併成同一機構。
機構 ni2026-011：2023 年作者 Carlo De Donno、Mohammad Lotfollahi、Fabian J. Theis 等列 Helmholtz Center Munich 計算生物研究所；Helmholtz 官方中心名錄確認 Munich 為母協會成員。原文亦有 TUM、Sanger 合作，不能併成同一機構。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10630133/>) [2](<https://www.helmholtz-munich.de/en/ehc/news-detail/interpreting-large-scale-medical-datasets>) [4](<https://www.helmholtz.de/ueber-uns/helmholtz-zentren/zentren-a-z/>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

當疾病效應與批次完全共線時，樣本嵌入與細胞潛表示的分工是否可識別？

單細胞整合容易把批次去除與病人差異消除混為一談。scPoli 將樣本嵌入放入條件變分自編碼器，同時用細胞類型原型維持生物結構，支援新樣本映射。本題追問樣本表示保存了哪些資訊，以及未知細胞如何在參照圖譜中被辨認而非強行貼標。

## 前沿意義

群體規模圖譜需要把細胞與供者層次連接，但深度模型本身不能從混淆設計中辨識技術與生物來源。

## 先備理論

- 變分推論與條件生成模型
- 負二項計數模型
- 半監督原型學習
- 批次混淆與可識別性

## 形式系統

```text
qφ(z|x,es)；pθ(x|z,es)；L=−ELBO+ηΣlabeled‖zi−pyi‖p
```

- es 為樣本 s 的可學習嵌入。
- pk 為細胞類型原型；原型距離不自動是校準後驗。

假設：
- 原文依資料選擇負二項或其他重建模型。
- 參照標籤品質限制原型學習。

樣本嵌入可以攜帶技術與生物資訊，不能直接稱為純疾病表型。

## 核心理論推導

### 1. 以樣本嵌入條件化

```text
es=Embedding(s)；z∼qφ(z|x,es)
```

把樣本差異放進可學習低維條件，避免每個樣本只是一個無結構代碼。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10630133/>)

成立條件：sample ID 及供者關係明確；同一樣本嵌入在 encoder/decoder 中一致使用，未自動分離所有混淆因子。

### 2. 保留計數生成與 KL 正則

```text
ELBO=Eq log pθ(x|z,es)−KL(qφ(z|x,es)‖p(z))
```

重建項與潛分布正則共同限制表示；參數化分布要與輸入轉換一致。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10630133/>)

成立條件：KL 與重建採同一條件生成模型；原始計數的負二項與正規化資料的其他重建模型不可混用。

### 3. 加入已標記細胞原型

```text
pk≈mean{zi:yi=k}；Lproto=Σi∈labeled‖zi−pyi‖p
```

原型約束避免只追求批次混合而損失細胞身份；未標記原型不進此監督損失。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10630133/>)

成立條件：只對有參照標籤的細胞施加監督原型損失；p 是固定距離指數，錯誤標籤會傳播到原型。

### 4. 新樣本以有限參數映射

```text
freeze(θ,φ)；optimize enew
```

固定參照模型、只調整新樣本嵌入，使新增樣本不任意移動既有圖譜。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10630133/>)

成立條件：參照已訓練，query 基因面板與資料轉換對齊；凍結 encoder/decoder，只更新允許的新樣本條件參數。

### 5. 以距離分類並保留未知

```text
k̂=argmink‖z−pk‖p；u=min distance
```

距離可提示新群，但閾值需外部校準；不能把最近原型等同真實標籤。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10630133/>)

成立條件：原型覆蓋的類型可作最近距離分類；未知拒判需另定閾值，距離數值不是後驗機率。

## 證據與結果

原文在跨樣本整合與圖譜映射測試中，以樣本嵌入及原型聯合表示細胞與樣本層次。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10630133/>)

證據閱讀範圍：full-text
限制：性能依資料、標籤與混合指標；樣本層次關聯並不等於去混淆的因果結論。

作者比較移除原型損失及使用 one-hot 條件的變體，將生物訊號保存的改善主要歸因於原型損失。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10630133/>)

證據閱讀範圍：full-text
限制：整合與分類是不同目標；原文的純分類指標仍有線性 SVM 表現更好，不能宣稱全面勝過所有方法。

## 方法

- 分別量測批次混合與生物保真。
- 以供者隔離檢查 query mapping。
- 做原型、樣本嵌入與重建模型消融。

## 未解問題

- 疾病與技術平台共線時，哪些設計或外部對照能讓樣本嵌入有可識別解釋？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10630133/>)
- 未知細胞的最小原型距離能否在新組織上形成可靠拒判門檻？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10630133/>)

## 重現研究設計：重跑一個原文圖譜映射 benchmark

輸入：scPoli_reproduce 的 envs、benchmark notebook、相應公開資料與標籤；核心套件採歷史相容版本。

1. 固定 notebook、環境與資料版本。
2. 重建原文基因篩選及標籤層級。
3. 執行參照預訓練與原型訓練。
4. 凍結參照後映射保留樣本。
5. 重算批次混合、生物保真與分類指標。
6. 加入未知類型保留測試並單獨報告新增評估。

基線：作者 benchmark 設定與原型／樣本嵌入消融

診斷：
- 標籤洩漏
- batch mixing
- cell-type conservation
- 拒判錯誤

交付：
- 版本與資料清單
- 對照圖表及誤差紀錄
- 無法重現項目與原因

計算資源：小型參照可 CPU 試跑，圖譜規模建議 GPU；八百萬細胞案例不列為筆電重現目標。
範圍：只重現指定 benchmark，不宣稱所有群體生物結論得到獨立確認。
預期用途：本輪只建立可核對的重現方案，尚未執行；須完成指定資料、程式與對照後才能報告重現程度。

## 閱讀次序

- [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10630133/>) 先讀研究問題、方法與限制。
- [2](<https://www.helmholtz-munich.de/en/ehc/news-detail/interpreting-large-scale-medical-datasets>) 核對機構關係。
- [3](<https://github.com/theislab/scPoli_reproduce>) 追查資料、方法背景與執行版本。
- [4](<https://www.helmholtz.de/ueber-uns/helmholtz-zentren/zentren-a-z/>) 核對機構關係。

## 參考文獻

[1] Carlo De Donno, Soroor Hediyeh-Zadeh, Amir Ali Moinfar, Marco Wagenstetter, Luke Zappia, Mohammad Lotfollahi, Fabian J. Theis. Population-level integration of single-cell datasets enables multi-scale analysis across samples. 2023. peer-reviewed. https://pmc.ncbi.nlm.nih.gov/articles/PMC10630133/
DOI: 10.1038/s41592-023-02035-2
查核範圍：閱讀全文模型、原型與 query mapping、作者單位及資料聲明。

[2] Helmholtz Munich. Multi-Scale Representations of Cells and Samples. 2023. official. https://www.helmholtz-munich.de/en/ehc/news-detail/interpreting-large-scale-medical-datasets
DOI: 未提供
查核範圍：核對 scPoli 研究與 ICB／Computational Health Center 關係。

[3] Theis Lab. scPoli Reproducibility Repo. 頁面未標年份. author-repository. https://github.com/theislab/scPoli_reproduce
DOI: 未提供
查核範圍：核對 envs、figure_notebooks、benchmarks 與不再維護聲明。

[4] Helmholtz Association. Helmholtz centres A–Z. 頁面未標年份. official. https://www.helmholtz.de/ueber-uns/helmholtz-zentren/zentren-a-z/
DOI: 未提供
查核範圍：核對 Helmholtz Munich 成員身分，連接論文研究所至排名母機構。


---

## #12 Harvard University

限定 MIR／SEAS 的機器學習原子模擬。

用可追溯數值基準區分局部等變架構的精度與可擴展性。

研究單位：
- [Materials Intelligence Research group](https://mir.g.harvard.edu/)：等變機器學習、第一原理材料與原子動力學
- [Harvard John A. Paulson School of Engineering and Applied Sciences](https://seas.harvard.edu/person/boris-kozinsky)：應用物理與計算材料；Boris Kozinsky 官方研究頁

限制：本輪是限定研究群盤點與一篇論文導讀，不代表全機構、所有分支或全部學門的成果已完成深挖。各單位與本篇的作者關係以 institutionLinks 為準；名單中的延伸單位不計為額外完成機構。

下一輪追問：
- 論文版權重與完整訓練設定是否仍可取得？
- 應如何將長程作用納入而保持清楚的成本模型？

# Harvard Allegro：嚴格局部等變張量表示與原子動力學

Allegro: local equivariant tensor products for atomistic dynamics

學門：C05
機構：Harvard University
關係：2023 年論文多位作者列 Harvard University，Boris Kozinsky 另有 Bosch 關係；MIR 官方研究頁確認 Harvard 材料智慧研究群。這是跨學界產業合作，並不將 Bosch 作者全部歸屬 Harvard。
機構 ni2026-012：2023 年論文多位作者列 Harvard University，Boris Kozinsky 另有 Bosch 關係；MIR 官方研究頁確認 Harvard 材料智慧研究群。這是跨學界產業合作，並不將 Bosch 作者全部歸屬 Harvard。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC9898554/>) [2](<https://mir.g.harvard.edu/>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

在固定截斷半徑內增加張量體階，如何改善精度而不把大尺度運算能力誤認為分布外物理可靠性？

等變原子勢可以在旋轉時同步變換向量與高階張量，但一般多層訊息傳遞會擴大作用範圍。Allegro 在固定局部鄰域內以張量積逐步增加多體表達能力，並保留標量能量與保守力。本題把等變性、局部性、泛化誤差與平行擴展成本分別檢驗。

## 前沿意義

局部高階等變表示使大規模模擬更可行，但長程作用與訓練外反應仍可能超出模型資訊範圍。

## 先備理論

- SO(3)／O(3) 不可約表示
- 球諧函數與張量積
- 分子動力學及保守力
- 數值誤差與模型泛化

## 形式系統

```text
Ail=Σk∈Ni wikYl(r̂ik)；Vij,new=[Vij⊗Ai]l,p；E=ΣijEij
```

- l、p 為角動量與宇稱。
- Ni 是固定 cutoff 的中心原子鄰域；Eij 為學得局部能量貢獻。

假設：
- 需使用對稱相容張量積與平滑截斷。
- 訓練標籤所用量子化學層級固定。

增加局部張量階數不會自動引入遠距離電荷與極化。

## 核心理論推導

### 1. 由局部幾何形成不可約表示

```text
aℓm(rij)=R(rij)Yℓm(r̂ij)
```

徑向純量與球諧分開，旋轉作用由已知表示矩陣追蹤。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC9898554/>)

成立條件：r 是非零相對位移；徑向函數為旋轉純量，球諧與張量採一致正規化及 O(3) 宇稱。

### 2. 學習中心環境密度

```text
Aiℓ=Σk∈Ni wikYℓ(r̂ik)
```

鄰居求和保持置換對稱，權重從先前標量特徵學得，而非固定手工基底。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC9898554/>)

成立條件：所有鄰居在同一固定 cutoff 內，權重為標量；求和不依同種原子的排列順序。

### 3. 以張量積增加關聯階

```text
[Vℓ₁⊗Aℓ₂]ℓm=Σm₁m₂ Cℓmℓ₁m₁,ℓ₂m₂ Vm₁Am₂
```

Clebsch–Gordan 耦合只保留允許角動量與宇稱通道，並用雙線性先聚合節省成本。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC9898554/>)

成立條件：只保留三角不等式與宇稱相容的耦合路徑；截斷 lmax 後須仍維持表示封閉。

### 4. 標量與張量交互更新

```text
xnew=MLP(xold ⊕ Vℓ=0,p=+1)
```

旋轉不變標量讀回張量資訊，再產生下一層環境權重；所有層仍只看固定中心鄰域。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC9898554/>)

成立條件：僅 l=0 且偶宇稱通道進標量 MLP；每層中心環境不越過原局部鄰域。

### 5. 保守力與可擴展測試

```text
Fi=−∇RiE；E=Σij MLP(xij)
```

局部能量可作空間分區，但數值擴展、測試精度及長時間穩定必須各自評量。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC9898554/>)

成立條件：平滑局部能量可微且分區通訊完整；效能擴展不保證原訓練分布外力場精度。

## 證據與結果

原文在 revised MD17 與 3BPA 等基準比較能量和力；3BPA 以 300 K 訓練，另測 600 K、1200 K 外插。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC9898554/>)

證據閱讀範圍：full-text
限制：不是所有指標皆最優；例如原表部分 3BPA 指標 NequIP 更低。

Allegro 採固定局部環境的張量積架構，避免隨網路層數增大空間感受範圍。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC9898554/>)

證據閱讀範圍：full-text
限制：嚴格局部性利於分散運算，同時限制未明確加入的長程物理。

## 方法

- 逐層檢查旋轉與反射等變。
- 固定訓練集比較溫度轉移誤差。
- 分開效能擴展與物理穩定測試。

## 未解問題

- 對反應或離子體系，局部誤差與長程缺項應如何以獨立參照分辨？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC9898554/>)
- 同樣計算預算下，提高 lmax、增加通道或擴大 cutoff 哪者最有效？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC9898554/>)

## 重現研究設計：重跑 3BPA 溫度轉移基準

輸入：作者 Allegro 倉庫、原文超參數與 3BPA 原始資料；需固定與 2023 相容的 NequIP/e3nn 版本。

1. 鎖定歷史 commit、依賴及資料分割。
2. 依原文只用 300 K 訓練資料。
3. 按原種子設定訓練並保存權重。
4. 分別評估 300、600、1200 K 能量及力。
5. 重算多種子平均與樣本標準差。
6. 加做旋轉、力有限差分與短軌跡診斷。

基線：原文表二與相同訓練資料的 NequIP 對照

診斷：
- 能量／力 RMSE
- 多種子變異
- 等變誤差
- 長時間漂移

交付：
- 版本與資料清單
- 對照圖表及誤差紀錄
- 無法重現項目與原因

計算資源：訓練建議 GPU；小資料評估可 CPU；大型平行效能圖需另有 HPC 資源。
範圍：聚焦公開分子基準，不宣稱重現大規模材料或生物分子部署。
預期用途：本輪只建立可核對的重現方案，尚未執行；須完成指定資料、程式與對照後才能報告重現程度。

## 閱讀次序

- [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC9898554/>) 先讀研究問題、方法與限制。
- [2](<https://mir.g.harvard.edu/>) 核對機構關係。
- [3](<https://github.com/mir-group/allegro>) 追查資料、方法背景與執行版本。

## 參考文獻

[1] Albert Musaelian, Simon Batzner, Anders Johansson, Lixin Sun, Cameron J. Owen, Mordechai Kornbluth, Boris Kozinsky. Learning local equivariant representations for large-scale atomistic dynamics. 2023. peer-reviewed. https://pmc.ncbi.nlm.nih.gov/articles/PMC9898554/
DOI: 10.1038/s41467-023-36329-y
查核範圍：閱讀張量積架構、局部性、表一表二與作者隸屬；不把後續新聞大型案例混入原文結果。

[2] Harvard MIR group. Materials Intelligence Research group at Harvard. 頁面未標年份. official. https://mir.g.harvard.edu/
DOI: 未提供
查核範圍：核對官方研究群的材料、等變模型、第一原理與開源軟體方向。

[3] MIR group developers. Allegro: local equivariant interatomic potentials. 頁面未標年份. author-repository. https://github.com/mir-group/allegro
DOI: 未提供
查核範圍：核對原始開發倉庫；重現須追溯論文相容版本而非直接用最新 main。


---

## #13 Fudan University

限定 FuXi-S2S 與復旦資料科學合作群。

選可由原始機率建模推導到資料單位和公平回報驗證的研究。

研究單位：
- [Artificial Intelligence Innovation and Incubation Institute](https://ai3.fudan.edu.cn/info/1050/1724.htm)：AI for Science、氣象預報與機率模型
- [School of Data Science](https://sds.fudan.edu.cn/17428/list.htm)：資料科學、能源氣候系統及統計建模；官方師資名錄核對吴力波

限制：本輪是限定研究群盤點與一篇論文導讀，不代表全機構、所有分支或全部學門的成果已完成深挖。各單位與本篇的作者關係以 institutionLinks 為準；名單中的延伸單位不計為額外完成機構。

下一輪追問：
- 可取得哪些小型預報切片與對照回報？
- 同成員數及跨年代評估會如何改變優勢？

# 復旦 FuXi-S2S：流依賴擾動與次季節集合預報

FuXi-S2S: flow-dependent uncertainty in subseasonal forecasting

學門：E03
機構：Fudan University
關係：2024 年原文 Hao Li、Yuan Qi 等署名復旦人工智能創新與產業研究院，Libo Wu 署名復旦大數據學院及研究院；並與上海科學智能研究院、中國氣象局及海外機構合作。本篇不把 CMA 或上海科學智能研究院當復旦校內單位。
機構 ni2026-013：2024 年原文 Hao Li、Yuan Qi 等署名復旦人工智能創新與產業研究院，Libo Wu 署名復旦大數據學院及研究院；並與上海科學智能研究院、中國氣象局及海外機構合作。本篇不把 CMA 或上海科學智能研究院當復旦校內單位。 [1](<https://escholarship.org/content/qt6c6841zm/qt6c6841zm.pdf>) [2](<https://ai3.fudan.edu.cn/info/1050/1724.htm>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

流依賴擾動的優勢在控制集合成員數與氣候基準後仍有多大，且能否跨極端事件與氣候年代保持校準？

兩至六週預報位於天氣初值與慢邊界條件共同影響的困難區間。FuXi-S2S 在隱空間加入隨流場變化的機率擾動，以自回歸方式形成集合預報。本題檢查不確定性訓練、MJO 技巧及公平比較，尤其分清重分析總期間、訓練期間與獨立測試。

## 前沿意義

模型可改善特定變數與時效的技巧，但不能由個案顯著圖推出新的因果遙相關機制，更不代表所有次季節變數都優於數值模式。

## 先備理論

- 大氣動力學與 MJO
- 集合預報與機率評分
- 條件生成模型
- 時序驗證與氣候基準

## 形式系統

```text
zt∼N(μt,UtUtᵀ+diag vt)；X̂t+1=Dec(ht+Wzt)；L=λLKL(Pt,Qt)+‖X̂t+1−Xt+1‖₁
```

- P 從過去流場給擾動分布；Q 在訓練時使用目標時刻資訊。
- 測試只能從 P 取樣，不能使用未來觀測。

假設：
- ERA5 格點與變數正規化一致。
- 評估日期、氣候態及集合成員數須明列。

擾動建模的是預測分布；物理守恆與因果可解釋性仍需另驗。

## 核心理論推導

### 1. 區分訓練與驗證時間

```text
ERA5 1950–2021；train 1950–2016；test 2017–2021
```

七十二年是資料總跨度；不應說全部年份同時用來訓練並獨立測試。 [1](<https://escholarship.org/content/qt6c6841zm/qt6c6841zm.pdf>)

成立條件：此分割針對所核對 2024 研究／官方資料卡；標準化、氣候態與超參數不能使用測試未來資訊。

### 2. 低秩隨流擾動

```text
Σt=UtUtᵀ+diag vt；zt∼N(μt,Σt)
```

讓空間相關擾動依過去流場改變，比固定各向獨立噪聲更有結構。 [1](<https://escholarship.org/content/qt6c6841zm/qt6c6841zm.pdf>)

成立條件：diag vt 為非負對角項、低秩因子 U 定義固定；實際先取較低維 Gaussian 再學習映射至隱空間。

### 3. 以目標條件教師訓練

```text
Q: (Xt,Xt+1)→Nq；P: (Xt−1,Xt)→Np
```

訓練用教師分布引導 P；推論移除 Q，須核對不含目標洩漏。 [1](<https://escholarship.org/content/qt6c6841zm/qt6c6841zm.pdf>)

成立條件：Q 只在訓練用目標 (Xt,Xt+1)，P 在推論只取過去兩步與 lead time；不可把教師輸入帶入測試。

### 4. 自回歸聯合損失

```text
Lmulti=Σt[λLKL(Pt,Qt)+‖X̂t+1−Xt+1‖₁]
```

以逐步延長的 rollout 訓練處理累積誤差；L1／KL 訓練損失須和 TCC／RPSS 等評估指標分開。 [1](<https://escholarship.org/content/qt6c6841zm/qt6c6841zm.pdf>)

成立條件：KL 次序與實作採原文定義 LKL(P,Q)，L1 為輸出誤差；逐步延長 rollout 的課程不可任意省略。

### 5. 依原文區分確定性與機率技巧

```text
RPS=Σₖ₌₁³(F_forecast(k)−F_observed(k))²；RPSS=1−⟨RPS_forecast⟩/⟨RPS_clim⟩
```

三分位事件累積機率與觀測類別的平方差構成 RPS；以氣候預報為基線形成 RPSS。原文另用緯度加權時間異常相關 TCC 評估集合平均、BSS 評估極端事件。 [1](<https://escholarship.org/content/qt6c6841zm/qt6c6841zm.pdf>)

成立條件：三分位門檻、去趨勢及氣候態須依原文2002–2016回報期建立；模型和ERA5的門檻分別計算，平均範圍與緯度權重保持一致，氣候RPS不可為零。

## 證據與結果

原文在 2017–2021 評估 51 成員 FuXi-S2S 與 11 成員 ECMWF C47r3 回報，降水與向外長波輻射等項目有改善。 [1](<https://escholarship.org/content/qt6c6841zm/qt6c6841zm.pdf>)

證據閱讀範圍：full-text
限制：集合大小、變數與週平均定義限定結論，不可宣稱全面優於所有傳統模式。

研究報告 MJO 有技巧預報期由約 30 天延至 36 天，並分析巴基斯坦洪災個案。 [1](<https://escholarship.org/content/qt6c6841zm/qt6c6841zm.pdf>)

證據閱讀範圍：full-text
限制：技巧門檻與測試期間特定；個案及 saliency 不是極端事件因果機制的直接驗證。

## 方法

- 核對集合離散度、準確度與校準。
- 以同時段和相同氣候態比較週平均預報。
- 分開 MJO 指標、降水概率與個案解釋。

## 未解問題

- 將兩模型抽成相同成員數後，原文 RPSS 優勢及不確定區間如何改變？若再以 CRPS 作新增延伸評估，結論是否一致？（編輯延伸提案）[1](<https://escholarship.org/content/qt6c6841zm/qt6c6841zm.pdf>)
- 在訓練年代之外及罕見複合極端事件，擾動分布是否仍具可靠覆蓋率？（編輯延伸提案）[1](<https://escholarship.org/content/qt6c6841zm/qt6c6841zm.pdf>)

## 重現研究設計：重算一個公開預報切片的機率技巧

輸入：作者 FuXi-S2S 預報資料、ERA5 驗證、ECMWF C47r3 回報及氣候態；Hugging Face 資料需接受存取條件。

1. 確認資料權限、版本及實際變數單位。
2. 選 2017–2021 中明確日期與區域切片。
3. 依資料卡將需要的降水小時平均換算日累積。
4. 依2002–2016回報期建立去趨勢、氣候異常與各模型／觀測的三分位門檻，再重建第3–6週平均。
5. 按原文重算緯度加權 TCC、三分位 RPSS 及極端事件 BSS，另做同成員數抽樣；CRPS 如加入，另標新增延伸評估。
6. 對照原圖並以日期區塊重抽樣估計不確定度。

基線：原文相同日期的 ECMWF C47r3 及氣候預報

診斷：
- 累積量單位
- 成員數效應
- 時間洩漏
- 面積權重
- 區塊信賴區間

交付：
- 版本與資料清單
- 對照圖表及誤差紀錄
- 無法重現項目與原因

計算資源：切片評估可 CPU；完整資料卡列 TB 級資料，不應全量盲下載；原文訓練使用 8 張 A100。
範圍：先做已生成預報的驗證重現，未重新訓練模式，也未承諾取得所有受條件限制資料。
預期用途：本輪只建立可核對的重現方案，尚未執行；須完成指定資料、程式與對照後才能報告重現程度。

## 閱讀次序

- [1](<https://escholarship.org/content/qt6c6841zm/qt6c6841zm.pdf>) 先讀研究問題、方法與限制。
- [2](<https://ai3.fudan.edu.cn/info/1050/1724.htm>) 核對機構關係。
- [3](<https://huggingface.co/datasets/FudanFuXi/FuXi-S2S>) 追查資料、方法背景與執行版本。
- [4](<https://zenodo.org/records/10402083>) 追查資料、方法背景與執行版本。

## 參考文獻

[1] Lei Chen, Xiaohui Zhong, Hao Li, Jie Wu, Bo Lu, Deliang Chen, Shang-Ping Xie, Libo Wu, Qingchen Chao, Chensen Lin, Zixin Hu, Yuan Qi. A machine learning model that outperforms conventional global subseasonal forecast models. 2024. peer-reviewed. https://escholarship.org/content/qt6c6841zm/qt6c6841zm.pdf
DOI: 10.1038/s41467-024-50714-1
查核範圍：閱讀 UCSD 官方館藏期刊全文，包括作者單位、低秩擾動、L1/KL 損失、51/11 成員及測試期。 整合複核再讀期刊 Evaluation method 式4–9，確認主指標為TCC／RPSS／BSS，非CRPS。

[2] Fudan University. 李昊／陆波／漆远团队揭秘 FuXi-S2S. 2024. official. https://ai3.fudan.edu.cn/info/1050/1724.htm
DOI: 未提供
查核範圍：核對復旦 AI3 官方研究報告及合作單位；未由網址猜新聞日期。

[3] FudanFuXi. FuXi-S2S official forecast dataset. 頁面未標年份. author-repository. https://huggingface.co/datasets/FudanFuXi/FuXi-S2S
DOI: 10.57967/hf/4277
查核範圍：核對 2002–2021 預報、1950–2016 訓練／2017–2021 評估、降水乘 24 規則、6.58 TB 及需接受條件的存取狀態。

[4] FuXi-S2S authors. FuXi-S2S original data record. 頁面未標年份. author-repository. https://zenodo.org/records/10402083
DOI: 未提供
查核範圍：核對原始資料入口；部分資料依連結或聯絡作者取得，不宣稱無條件全公開。


---

## #14 Sun Yat-sen University (SYSU)

限定珠海物理與天文學院及其量子測控團隊；深圳共同隸屬只記錄於論文關係。

兩能級平台能清楚連結研究理論、量測和反例，適合建立開放量子系統導讀。

研究單位：
- [物理與天文學院](https://spa.sysu.edu.cn/zh-hans/article/2598)：囚禁離子與非厄米量子態動力學。
- [量子資訊與測控科研團隊（羅樂研究組）](https://spa.sysu.edu.cn/zh-hans/node/2370)：學院內團隊；原子量子模擬、耗散操控與量子速度限制。

限制：本輪只完成所列研究單位及一篇代表作的限定盤點；單位可能為母系所及其研究群，不能相加視為獨立機構。未覆蓋全校、全部研究成果、專利或完整合作網路。

下一輪追問：
- 可取得哪些逐時間點層析原始資料與校準？
- 如何將條件態保護與實際操作成功率放入同一評估？

# 非厄米離子量子動力學：耗散躍遷後還能保留何種拓樸？

Dynamical Topology and State Transfer around Exceptional Points

學門：P05, P03, M04, X05
機構：Sun Yat-sen University (SYSU)
關係：原文作者均列中山大學物理與天文學院；部分作者另列中山大學深圳研究院量子資訊技術中心等單位。官方報導確認羅樂為通訊作者。粵港澳大灣區量子科學中心的共同隸屬不據此併入中山大學。
機構 ni2026-014：原文作者均列中山大學物理與天文學院；部分作者另列中山大學深圳研究院量子資訊技術中心等單位。官方報導確認羅樂為通訊作者。粵港澳大灣區量子科學中心的共同隸屬不據此併入中山大學。 [1](<https://www.nature.com/articles/s42005-025-01989-3>) [2](<https://spa.sysu.edu.cn/zh-hans/article/2598>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

在同一繞行幾何下，如何用平行傳輸基底、耗散誘發躍遷和初態條件，預測順逆時針操作是否得到不同終態？

以囚禁離子實現含時非厄米哈密頓量，沿參數閉合路徑繞過例外點。導讀的核心是區分瞬時能譜的幾何與真實時間演化：耗散會把微小分量放大，慢速操作也可能偏離瞬時本徵態，不能直接套用厄米絕熱定理。

## 前沿意義

研究將態層析可見的終態選擇連結到有效動力學的拓樸，並明確留下高速非絕熱過程的失效邊界。這比只在複能平面畫出例外點更接近可操作、可反駁的量子控制問題。

## 先備理論

- 非厄米雙正交本徵系統與例外點
- 開放系統有效哈密頓量與條件演化
- 絕熱微擾、非絕熱耦合與態層析

## 形式系統

```text
iℏ ∂ₜψ = H(t)ψ；ψ = R(t)c；H̃ = R⁻¹HR − iℏR⁻¹∂ₜR
```

- R 的列為平行傳輸規範下的瞬時右本徵向量；R⁻¹提供對偶基底。
- H̃ 是包含基底運動的有效生成元；不能只保留對角能量。

假設：
- 路徑避開本徵向量合併點，R 才可逆。
- 實驗的條件態須另記存活機率，歸一化態保真度不代表無條件成功率。

基底變換式是研究方法的整理；動力學旋度須依原文的能量分支及繞行方向慣例計算。

## 核心理論推導

### 1. 建立條件生成元

```text
H_eff = H_coh − (iℏ/2)Σ L†L
```

從自旋選擇耗散建立無跳躍演化，再移除不影響歸一化態的共同衰減。 [1](<https://www.nature.com/articles/s42005-025-01989-3>)

成立條件：有效非厄米描述對應指定監測／條件子空間。

### 2. 追蹤譜分支

```text
det(H−EI)=0；E₊−E₋→0 於 EP
```

沿閉合路徑連續追蹤兩分支，避免每一步依實部排序造成假的交換。 [1](<https://www.nature.com/articles/s42005-025-01989-3>)

成立條件：路徑不穿越 EP；需維持相同分支規則。

### 3. 保留基底運動

```text
H̃ = R⁻¹HR − iℏR⁻¹Ṙ
```

平行傳輸去掉規範任意性，但非對角時間導數仍驅動躍遷。 [1](<https://www.nature.com/articles/s42005-025-01989-3>)

成立條件：左右向量須雙正交，不能把逆矩陣當共軛轉置。

### 4. 分析耗散選擇

```text
|c₊/c₋| ∝ exp[∫Im(E₊−E₋)dt/ℏ]
```

不同虛部使微弱非絕熱分量被放大，說明慢速也會出現耗散誘發跳轉。 [1](<https://www.nature.com/articles/s42005-025-01989-3>)

成立條件：此式表示局部對角傳播的振幅比，完整解仍須保留耦合。

### 5. 以實驗區分拓樸和速度

```text
ν_D ∈ {0, ±1/2}；F=⟨ψ_target|ρ|ψ_target⟩
```

將有效譜的旋度、順逆繞行終態和層析保真度並列，再以快速路徑尋找失效。 [1](<https://www.nature.com/articles/s42005-025-01989-3>)

成立條件：旋度符號依原文方向慣例；保真度附統計誤差。

## 證據與結果

作者在離子量子比特上觀測到與初態、繞行方向相關的手徵及非互易態轉移。 [1](<https://www.nature.com/articles/s42005-025-01989-3>)

證據閱讀範圍：abstract
限制：限於受控兩能級有效系統；未證明任意多體開放系統都適用。

原文討論動力學旋度為 0 或 ±1/2 的路徑，並指出速度誘發非絕熱躍遷會破壞相應態轉移。 [1](<https://www.nature.com/articles/s42005-025-01989-3>)

證據閱讀範圍：full-text
限制：已讀討論與噪聲實驗段落；拓樸保護不等於對所有速度或所有雜訊有效。

## 方法

- 對同一初態安排順、逆時針路徑並量測時間解析態層析。
- 以雙正交基底計算非絕熱耦合及複數動力學相位。
- 分開掃描隨機路徑擾動與演化週期，檢查耗散與速度誘發躍遷。

## 未解問題

- 加入未被後選排除的量子跳躍後，終態偏向與總成功機率是否仍有可用優勢？（編輯延伸提案）[1](<https://www.nature.com/articles/s42005-025-01989-3>)
- 若路徑雜訊有長時間相關或逼近 EP，旋度與實驗保真度何時開始分離？（編輯延伸提案）[1](<https://www.nature.com/articles/s42005-025-01989-3>)

## 重現研究設計：重建原文順逆繞行的時間解析態轉移

輸入：原文／補充資料的 Δ(t)、J(t)、γ、演化週期、初態、態層析讀出校準；資料取得狀態待逐檔確認。

1. 先依原文重建 PT 與 anti-PT 兩組生成元及共同衰減。
2. 以複數 ODE 積分原始路徑，同時計算條件態及未歸一化範數。
3. 在雙正交基底連續追蹤分支與非絕熱項，對照原文相同初態的順逆路徑。
4. 按原文噪聲強度與週期重新掃描，逐點對照態層析及補充圖。

基線：使用相同參數的完整 Schrödinger 積分，並與忽略非絕熱項的絕熱近似比較。

診斷：
- 時間步長減半後終態保真度與存活率的收斂。
- 分支交換、條件化規則和實驗讀出誤差的敏感度。

交付：
- 逐路徑狀態軌跡、保真度與存活率表。
- 有效旋度與高速失效區域的對照圖。

計算資源：兩能級數值模型可用 CPU；實驗重現另需離子阱、雷射與態層析控制。
範圍：目標為原始實驗參數的理論曲線及資料重分析，不是自造例外點示意模型。
預期用途：預期產出可逐圖對照的數值與差異報告；本導讀尚未下載完整輸入、執行原始工作流程或重現原論文結果。

## 閱讀次序

- [2](<https://spa.sysu.edu.cn/zh-hans/article/2598>) 辨明珠海學院、研究團隊與共同隸屬。
- [1](<https://www.nature.com/articles/s42005-025-01989-3>) 先讀模型、噪聲測試及討論中的速度限制。
- [3](<https://spa.sysu.edu.cn/zh-hans/node/2370>) 比較同團隊較早的開放系統量子速度極限問題。

## 參考文獻

[1] Pengfei Lu, Yang Liu, Qifeng Lao, Teng Liu, Xinxin Rao, Ji Bian, Hao Wu, Feng Zhu, Le Luo. Dynamical topology of chiral and nonreciprocal state transfers in a non-Hermitian quantum system. 2025. peer-reviewed. https://www.nature.com/articles/s42005-025-01989-3
DOI: 10.1038/s42005-025-01989-3
查核範圍：期刊直開轉登入；已由期刊索引全文擷取核對摘要、有效基底、噪聲測試、討論及作者隸屬，未逐頁讀補充資料。

[2] 中山大學物理與天文學院. 罗乐教授研究组在非厄米量子态拓扑调控的实验研究方面取得重要进展. 2025. official. https://spa.sysu.edu.cn/zh-hans/article/2598
DOI: 未提供
查核範圍：直開 403；搜尋索引提供官方完整內文，核對作者、團隊與論文連結。

[3] 中山大學物理與天文學院. 开放系统中量子比特操控的速度极限被实现. 2024. official. https://spa.sysu.edu.cn/zh-hans/node/2370
DOI: 未提供
查核範圍：核對官方索引內文的量子資訊與測控科研團隊、PT／anti-PT 操作背景；不是本篇額外實驗證據。


---

## #15 Sichuan University (SCU)

生命科學學院代表論文深讀，加化學學院研究入口核對。

可把遺傳因果、酵素化學與公開轉錄體接成可審核的研究鏈。

研究單位：
- [生命科學學院](https://science.scu.edu.cn/zh/news/232737/)：植物免疫、訊號轉導與水楊酸生合成。
- [化學學院](https://chem.scu.edu.cn/kyjz/8.htm)：官方科研進展列有有機催化與反應方法研究；作本輪相鄰學科入口，未宣稱其參與本篇。

限制：本輪只完成所列研究單位及一篇代表作的限定盤點；單位可能為母系所及其研究群，不能相加視為獨立機構。未覆蓋全校、全部研究成果、專利或完整合作網路。

下一輪追問：
- 三個反應步驟有無完整質譜原始檔和酵素初速資料？
- 跨物種同源基因的定位及表達條件能否對齊？

# 植物水楊酸生合成：用遺傳互補與酵素重建閉合三步路徑

Causal Reconstruction of Three-Step Salicylic Acid Biosynthesis

學門：C06, L01, L02, C04
機構：Sichuan University (SCU)
關係：2025 原文及校方新聞確認四川大學生命科學學院劉亞楠、張陽、張躍林等參與，張躍林為通訊作者；徐璐、李昕的 UBC 關係另列，不將跨校合作算成四川大學分支。
機構 ni2026-015：2025 原文及校方新聞確認四川大學生命科學學院劉亞楠、張陽、張躍林等參與，張躍林為通訊作者；徐璐、李昕的 UBC 關係另列，不將跨校合作算成四川大學分支。 [1](<https://www.nature.com/articles/s41586-025-09185-7>) [2](<https://science.scu.edu.cn/zh/news/232737/>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

如何證明 BEBT、BBO、BSH 構成活體水楊酸供應路徑，而非只有體外酵素能接受人工底物？

這篇研究把植物防禦訊號的來源問題拆成可驗證的酵素步驟：先形成苯甲酸苄酯，再羥化成水楊酸苄酯，最後水解釋出水楊酸。重點是生化可行性、活體必要性與跨物種保守性三種證據必須相互支持。

## 前沿意義

擬南芥已知途徑不能直接代表所有種子植物。將酵素產物、突變體代謝表型和異源互補連起來，才能改寫跨植物類群的防禦代謝架構，並留下通量與組織分區問題。

## 先備理論

- 代謝網路與酵素動力學
- 植物正反向遺傳學、CRISPR 與互補設計
- LC–MS 定性定量與轉錄體差異分析

## 形式系統

```text
benzoyl-CoA + benzyl alcohol → BB + CoA；BB → BS；BS + H₂O → SA + benzyl alcohol
```

- BB：benzyl benzoate；BS：benzyl salicylate；SA：salicylic acid。
- 三箭頭依序由 BEBT、BBO、BSH 催化；中間羥化另需氧化還原輔因子。

假設：
- 反應箭頭表示已識別的化學轉換，不預設各組織中的穩態通量。
- 同源序列存在不等於同一生理功能，必須用互補或敲除驗證。

路徑化學計量與活體基因證據互補；終點 SA 下降本身無法定位受損步驟。

## 核心理論推導

### 1. 從誘導訊號縮小候選

```text
log₂FC = log₂(expression₆ₕ / expression₀ₕ)
```

公開轉錄體包含病原刺激前後樣本，篩出候選但不把差異表達當作催化證明。 [1](<https://www.nature.com/articles/s41586-025-09185-7>) [3](<https://ngdc.cncb.ac.cn/bioproject/browse/PRJCA039746>)

成立條件：須做文庫正規化、多重檢定及生物重複；不能直接對原始計數取比。

### 2. 確立酯化底物來源

```text
benzoyl-CoA + benzyl alcohol → BB + CoA
```

BEBT 產物與標準品對照，讓後續氧化步驟有明確化學起點。 [1](<https://www.nature.com/articles/s41586-025-09185-7>)

成立條件：需區分背景酯化、底物雜質與反應產物。

### 3. 定位氧化中間體

```text
BB + [O] → BS
```

BBO 的 P450 試驗把羥化定位到酯化中間物，並以缺少輔因子或酵素的對照測試。 [1](<https://www.nature.com/articles/s41586-025-09185-7>)

成立條件：[O] 為氧化轉換簡記，非完整輔因子化學計量。

### 4. 閉合水解及回補

```text
BS + H₂O → SA + benzyl alcohol
```

BSH 釋出 SA；將代謝缺口與基因互補相配，避免僅憑峰值推定反應方向。 [1](<https://www.nature.com/articles/s41586-025-09185-7>)

成立條件：產物需保留時間與質量雙重確認，且排除內源水解。

### 5. 區分必要性與保守性

```text
基因敲除 → SA↓；同源基因互補 → 表型回復
```

在不同遺傳背景與水稻測試功能，形成生化反應到活體途徑的因果鏈。 [1](<https://www.nature.com/articles/s41586-025-09185-7>)

成立條件：互補受啟動子、定位與表達量影響，過量表達不等於原生通量。

## 證據與結果

作者在菸草模式植物中識別 BEBT→BBO→BSH 三步，並以中間產物與酵素試驗支持 SA 的形成。 [1](<https://www.nature.com/articles/s41586-025-09185-7>)

證據閱讀範圍：abstract
限制：不代表細胞中只有單一路徑；未在本輪重算所有質譜峰及酵素參數。

不同雙子葉植物及水稻同源基因可互補 SA 缺乏表型；水稻相關基因敲除支持其生理必要性。 [1](<https://www.nature.com/articles/s41586-025-09185-7>)

證據閱讀範圍：abstract
限制：跨物種結果針對實測基因與條件，不能擴張為每種植物、每個器官均有相同通量。

## 方法

- 把誘導轉錄體候選與 SA 缺乏突變表型交叉篩選。
- 使用底物、輔因子與無酵素對照的產物 LC–MS 鑑定。
- 用單／雙基因擾動、異源互補及水稻敲除區分功能冗餘與保守性。

## 未解問題

- 感染時各器官的 SA 有多少比例來自本途徑，能否用穩定同位素與通量模型區分其他來源？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-025-09185-7>)
- 提高一個步驟會增加防禦訊號，還是累積中間酯並造成生長代價？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-025-09185-7>)

## 重現研究設計：重分析誘導轉錄體並核對三步酵素證據矩陣

輸入：PRJCA039746／CRA025483 的 0 h、6 h 六份 RNA-seq；LAB360 參考基因組；論文 Source Data 與標準品質譜。

1. 記錄原始讀段、基因組及註釋版本與雜湊。
2. 依原方法對齊、定量，檢查三個生物重複與批次品質。
3. 重算候選基因差異表達及多重檢定，對照論文候選表。
4. 逐一核對酵素產物、敲除及互補的原始數值，分開標註只有轉錄關聯與有功能證據者。

基線：相同樣本及參考版本下復現作者差異表達方向；生化基線為空載體、無輔因子及標準品。

診斷：
- 樣本對應、讀段品質、比對率與重複一致性。
- 質譜峰歸屬、同源基因錯配與多重檢定敏感度。

交付：
- 候選酵素差異表達表與證據矩陣。
- 各步驟缺失對照及未能取得資料清單。

計算資源：RNA-seq 需要多核心 CPU、足夠磁碟與記憶體；精確規格須依讀段量估算。酵素與植物重現需實驗平台。
範圍：優先重分析原始公開轉錄體；不以 RNA-seq 的成功重算冒稱完整代謝路徑實驗已重現。
預期用途：預期產出可逐圖對照的數值與差異報告；本導讀尚未下載完整輸入、執行原始工作流程或重現原論文結果。

## 閱讀次序

- [2](<https://science.scu.edu.cn/zh/news/232737/>) 核對跨校作者與植物免疫研究背景。
- [1](<https://www.nature.com/articles/s41586-025-09185-7>) 按酯化、羥化、水解及跨物種互補順序閱讀。
- [3](<https://ngdc.cncb.ac.cn/bioproject/browse/PRJCA039746>) 核對樣本數、處理時間與資料提交單位。

## 參考文獻

[1] Yanan Liu, Lu Xu, Mingsong Wu, Jingjie Wang, Dan Qiu, Jiameng Lan, Junxing Lu, Yang Zhang, Xin Li, Yuelin Zhang. Three-step biosynthesis of salicylic acid from benzoyl-CoA in plants. 2025. peer-reviewed. https://www.nature.com/articles/s41586-025-09185-7
DOI: 10.1038/s41586-025-09185-7
查核範圍：已查摘要、資料可用性、作者貢獻與延伸圖 3 圖說；未讀取所有主文、原始色譜及補充表。

[2] 四川大學學報（自然科學版）. 学术快讯：张跃林教授团队在Nature上发表高水平论文. 2025. official. https://science.scu.edu.cn/zh/news/232737/
DOI: 未提供
查核範圍：已讀官方內文，確認生命科學學院與 SCU／UBC 作者關係。

[3] Mingsong Wu. PRJCA039746: Pst.DC3000-responsive genes in Nicotiana benthamiana. 2025. author-deposited. https://ngdc.cncb.ac.cn/bioproject/browse/PRJCA039746
DOI: 未提供
查核範圍：已核對官方資料目錄、六個 BioSample、CRA025483、處理時間及 Sichuan University 提交單位；未下載 reads。


---

## #16 The University of Tokyo (UTokyo)

限定工學系與資訊理工的量子資訊研究；研究當時理學系及 Photon Science Center 關係保留於論文導讀，不以現職改寫歷史隸屬。

以嚴格資源定理補足網站量子計算議題，避免只介紹硬體新聞。

研究單位：
- [Graduate School of Engineering](https://www.t.u-tokyo.ac.jp/en/press/pr2025-11-26-002)：量子容錯理論及應用物理；官方發布單位。
- [Graduate School of Information Science and Technology](https://www.t.u-tokyo.ac.jp/hubfs/press-release/2025/1126/002/text.pdf)：官方 2025 新聞列山崎隼汰任此研究科副教授，並註明研究當時為理學系助教；研究方向為量子計算複雜度與容錯資源。

限制：本輪只完成所列研究單位及一篇代表作的限定盤點；單位可能為母系所及其研究群，不能相加視為獨立機構。未覆蓋全校、全部研究成果、專利或完整合作網路。

下一輪追問：
- 正式版與預印本的 decoder 假設有何改動？
- 哪組有限尺寸碼參數可產生實際可比較的資源表？

# 容錯量子電腦的時空開銷：把解碼等待時間放回門檻證明

Constant-Space and Polylogarithmic-Time Quantum Fault Tolerance

學門：X05, M08, X01
機構：The University of Tokyo (UTokyo)
關係：原始預印本列 Tamiya、Koashi 於東京大學工學系應用物理，Koashi 兼 Photon Science Center；Yamasaki 列東京大學理學系物理。正式刊版增列資訊理工計算機科學關係；Nanofiber Quantum Technologies 是共同隸屬公司，不是大學分支。
機構 ni2026-016：原始預印本列 Tamiya、Koashi 於東京大學工學系應用物理，Koashi 兼 Photon Science Center；Yamasaki 列東京大學理學系物理。正式刊版增列資訊理工計算機科學關係；Nanofiber Quantum Technologies 是共同隸屬公司，不是大學分支。 [1](<https://www.nature.com/articles/s41567-025-03102-5>) [2](<https://www.t.u-tokyo.ac.jp/en/press/pr2025-11-26-002>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

在古典解碼也需要非零時間、等待期間仍會累積錯誤時，如何同時維持常數量子空間開銷和多對數時間開銷？

把高碼率量子 LDPC 記憶與串接 Steane 碼的閘態準備結合，目標不是小型示範電路的低錯誤率，而是整族大型計算的可證明資源上界。導讀聚焦 partial circuit reduction 如何處理局部模組與周圍電路的錯誤相關。

## 前沿意義

只證明單個糾錯模組成功，不足以證明全電路門檻。這項結果修補模組化錯誤分析的缺口，把高平行度閘操作、輔助態空間及解碼迴圈放進同一漸近證明。

## 先備理論

- 穩定子碼、CSS 碼與量子 LDPC
- 容錯電路 gadget、Pauli 錯誤與門檻定理
- 計算複雜度、局部隨機雜訊及機率界

## 形式系統

```text
W_FT/W = O(1)；D_FT/D = O(polylog(n/ε))；TV(P_FT,P_ideal) ≤ ε
```

- W、D：原始電路寬度與深度；n：多項式大小電路族指標。
- ε：允許的輸出分布總變差誤差；FT 表示容錯編譯。

假設：
- 物理錯誤率低於構造的門檻，且符合論文局部隨機雜訊模型。
- 原文假設任意一對物理量子位可在單一時間步執行 CNOT，無幾何局域性限制；未證明二維最近鄰同樣開銷。

O(1) 指不隨問題規模增長的漸近比例，不等於目前裝置只需很少物理量子位。

## 核心理論推導

### 1. 碼率固定記憶成本

```text
K/N ≥ r₀ > 0
```

每個碼塊儲存 K 個邏輯量子位，使資料儲存的物理位元比例有常數上界。 [1](<https://www.nature.com/articles/s41567-025-03102-5>) [3](<https://arxiv.org/html/2411.03683v2>)

成立條件：碼族還需距離與可容錯解碼性，正碼率本身不充分。

### 2. 小碼塊控制失敗機率

```text
p_fail ≲ exp(−c d)；N = polylog(n/ε)
```

由解碼失敗隨距離衰減，選出足夠小的碼塊，避免輔助態成本吞沒空間優勢。 [1](<https://www.nature.com/articles/s41567-025-03102-5>)

成立條件：符號式省略常數；距離與塊長關係必須依所選 expander code。

### 3. 用閘傳送取得平行度

```text
同時操作數 = Θ(W/polylog(n/ε))
```

限制同時消耗的輔助區塊，將串接碼準備成本攤入多對數排程。 [1](<https://www.nature.com/articles/s41567-025-03102-5>)

成立條件：不能假定所有邏輯閘無限並行，需把空閒及輸送計入。

### 4. 縮約仍保留外部相關

```text
局部 gadget + 邊界錯誤 → 等效較小電路
```

逐步替換功能模組並追蹤其與未縮約部分的關係，才可拼成整體門檻證明。 [1](<https://www.nature.com/articles/s41567-025-03102-5>) [3](<https://arxiv.org/html/2411.03683v2>)

成立條件：這是方法依存關係摘要；具體噪聲界依原引理，不以獨立性假設替代。

### 5. 等待與資源一併封口

```text
p < p_th ⇒ TV ≤ ε
```

解碼器單次迭代使用 O(N) 古典平行處理，控制等待造成的錯誤，再合併寬度、深度及總失敗界。 [1](<https://www.nature.com/articles/s41567-025-03102-5>)

成立條件：古典處理器規模是額外資源；量子常數空間並未消除其成本。

## 證據與結果

論文建立非零古典處理時間下的常數空間、多對數時間容錯上界。 [1](<https://www.nature.com/articles/s41567-025-03102-5>)

證據閱讀範圍：abstract
限制：這是條件式漸近定理，不是實測處理速度或可直接採購的量子位數。

partial circuit reduction 將少數 gadget 的錯誤分析提升到全電路，並支援較高的閘平行度。 [1](<https://www.nature.com/articles/s41567-025-03102-5>)

證據閱讀範圍：full-text
限制：已讀主文定理、方法說明及預印本對應章節入口；未形式化機器檢查全部附錄證明。

## 方法

- 以非消失碼率 QLDPC 儲存邏輯資料，串接 Steane 碼準備閘傳送輔助態。
- 用部分電路縮約保持與未縮約電路之間的噪聲關係。
- 對解碼器的單次量測、迭代速度、殘餘錯誤抑制和總資源逐項計數。

## 未解問題

- 在具體二維互連與受限控制線下，哪些路由成本會破壞原本的漸近上界？（編輯延伸提案）[1](<https://www.nature.com/articles/s41567-025-03102-5>)
- 有限尺寸下輔助態工廠與解碼延遲的常數，何時才優於既有架構？（編輯延伸提案）[1](<https://www.nature.com/articles/s41567-025-03102-5>)

## 重現研究設計：重建定理依存圖與有限尺寸資源帳本

輸入：正式主文、完整補充證明、arXiv 2411.03683v2、指定 expander code 與 small-set-flip decoder 的原始定義。

1. 列出每項噪聲、碼距與解碼假設，對照正式刊版和預印本差異。
2. 逐個 gadget 建立輸入／輸出錯誤界及 partial reduction 的適用條件。
3. 按文中參數選擇重算塊長、並行數、輔助態數、等待深度及總變差界。
4. 以相同計算模型對照串接碼或既有常數空間方案，分開記錄已知常數與未指定常數。

基線：復現論文的漸近界及引理依存；若未給可用常數，不擅自填入實際量子位數。

診斷：
- 每個推論有無偷換錯誤獨立性或把古典運算當零時間。
- 寬度、深度、解碼處理器數與通訊成本是否分開計數。

交付：
- 可逐條追溯的證明依存圖。
- 有限尺寸參數表與尚未可數值化的常數清單。

計算資源：證明核對與符號資源估算主要使用 CPU；完整大規模量子態模擬不必要，也不能取代定理證明。
範圍：目標是原始理論結果的獨立推導核查，並非以短碼模擬宣稱證明大型系統門檻。
預期用途：預期產出可逐圖對照的數值與差異報告；本導讀尚未下載完整輸入、執行原始工作流程或重現原論文結果。

## 閱讀次序

- [2](<https://www.t.u-tokyo.ac.jp/en/press/pr2025-11-26-002>) 先辨認大學團隊與設計動機。
- [1](<https://www.nature.com/articles/s41567-025-03102-5>) 讀正式版主定理、partial reduction 及解碼時間條件。
- [3](<https://arxiv.org/html/2411.03683v2>) 核對完整 gadget 構造與證明，注意版本隸屬差異。

## 參考文獻

[1] Shiro Tamiya, Masato Koashi, Hayata Yamasaki. Fault-tolerant quantum computation with polylogarithmic time and constant space overheads. 2026. peer-reviewed. https://www.nature.com/articles/s41567-025-03102-5
DOI: 10.1038/s41567-025-03102-5
查核範圍：已讀期刊索引擷取的主定理、平行度、partial circuit reduction、古典解碼條件及隸屬；線上 2025、卷期 2026 分開記錄，未逐條驗證所有附錄。

[2] The University of Tokyo. Resolving the dilemma between hardware scale and computational speed in fault-tolerant quantum computers. 2025. official. https://www.t.u-tokyo.ac.jp/en/press/pr2025-11-26-002
DOI: 未提供
查核範圍：已讀工學系官方發布，核對作者、正式篇名及 DOI。

[3] Shiro Tamiya, Masato Koashi, Hayata Yamasaki. Polylog-time- and constant-space-overhead fault-tolerant quantum computation with quantum low-density parity-check codes. 2024. preprint. https://arxiv.org/html/2411.03683v2
DOI: 10.48550/arXiv.2411.03683
查核範圍：已讀作者隸屬、緒論與證明章節架構；屬 2024 v2，不冒充正式版完整附錄的逐式查證。


---

## #17 Jilin University (JLU)

限定物理學院的高壓光譜研究及校內高壓平台入口。

和山東的體超導題形成互補：本篇主軸是能隙反演，不重複材料 Tc 報導。

研究單位：
- [物理學院](https://news.jlu.edu.cn/info/1021/60210.htm)：高壓量子材料與超導能隙量測。
- [綜合極端條件高壓科學中心](https://lvpecf.jlu.edu.cn/zxgk/zxjj.htm)：高溫高壓、非平衡條件及原位多物理量協同量測。

限制：本輪只完成所列研究單位及一篇代表作的限定盤點；單位可能為母系所及其研究群，不能相加視為獨立機構。未覆蓋全校、全部研究成果、專利或完整合作網路。

下一輪追問：
- 原始接點譜是否包含未正規化電導與電流資料？
- 如何量化接點傳輸區間偏離理想 BTK 的系統誤差？

# 高壓鎳酸鹽的雙能隙：Andreev 譜能支持多強的配對結論？

High-Pressure Andreev Spectroscopy and Two-Gap Inference in Nickelates

學門：P07, C04, X06
機構：Jilin University (JLU)
關係：郭鑒寧、陳昱志等及黃曉麗的吉林大學物理學院關係由原文及校方新聞交叉確認；王猛團隊屬中山大學共同作者，並非吉林分支。本輪機構完成度只記吉林大學。
機構 ni2026-017：郭鑒寧、陳昱志等及黃曉麗的吉林大學物理學院關係由原文及校方新聞交叉確認；王猛團隊屬中山大學共同作者，並非吉林分支。本輪機構完成度只記吉林大學。 [1](<https://www.nature.com/articles/s41467-025-65865-y>) [2](<https://news.jlu.edu.cn/info/1021/60210.htm>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

在接點介於準彈道與準擴散、樣品超導體積分率偏低的條件下，雙 BTK 模型的兩個能隙是否仍可穩健識別？

研究在金剛石對頂砧內建立微型接觸，從電阻轉變跨到能隙光譜。博士層級的關鍵是辨認接觸傳輸區間與背景正規化如何影響雙能隙擬合，並防止把較佳 s 波模型擬合直接升格為配對相位的唯一證明。

## 前沿意義

鎳酸鹽的高壓超導已由輸運推進到微觀配對尺度，但接點幾何、氧缺陷及展寬帶來反問題退化。建立能被替代模型挑戰的證據，才有機會約束非常規配對理論。

## 先備理論

- Bogoliubov–de Gennes 散射與 Andreev 反射
- BTK 模型、有限溫度卷積與多能帶超導
- 高壓輸運、非線性擬合及參數可識別性

## 形式系統

```text
G(V,T)=w G_BTK(V,T;Δ₁,Z₁,Γ₁)+(1−w)G_BTK(V,T;Δ₂,Z₂,Γ₂)
```

- Δ：超導能隙；Z：界面障壁；Γ：譜展寬；w：兩通道權重。
- G_BTK 包含熱分布導數對零溫散射電導的卷積。

假設：
- 兩通道加權是有效模型；不預設兩條能帶的相位關係。
- 接觸未必為理想彈道，幾何及非超導通道必須納入限制。

數個參數可共同改變峰形；最小殘差不能代替模型比較和誤差區間。

## 核心理論推導

### 1. 先驗證輸運背景

```text
μ₀H_c2(0)=Φ₀/(2πξ²)
```

由轉變隨磁場的變化推估相干尺度，再和接點幾何共同判斷光譜是否來自超導。 [1](<https://www.nature.com/articles/s41467-025-65865-y>)

成立條件：H_c2 外插依模型；不可把外插 97.7 T 當成直接量測。

### 2. 檢查接點區間

```text
R_S=4ρl/(3πa²)
```

以電阻率及自由程估計有效半徑，指出 ideal ballistic BTK 的近似程度。 [1](<https://www.nature.com/articles/s41467-025-65865-y>)

成立條件：多條微小傳輸通道的有效半徑不等於肉眼看到的電極尺寸。

### 3. 由反射機率到電導

```text
g(E)=1+A(E)−B(E)
```

電子入射的 Andreev／正常反射共同形成低偏壓訊號，有限 Γ 與障壁改變峰形。 [1](<https://www.nature.com/articles/s41467-025-65865-y>)

成立條件：散射模型及背景需在所有溫度保持一致的定義。

### 4. 納入熱展寬與兩通道

```text
G(V,T)=∫g(E)[−∂f(E−eV,T)/∂E]dE
```

對兩組能隙分別熱卷積再加權，將溫度依賴和單條曲線的參數退化連結。 [1](<https://www.nature.com/articles/s41467-025-65865-y>)

成立條件：權重、展寬與能隙不可任意逐點變動後仍宣稱唯一解。

### 5. 限制配對推論

```text
χ²=Σ[(G_obs−G_fit)/σ]²；r=2Δ/(k_BT_c)
```

比較可觀測峰形及耦合尺度，明確把 s-like 光譜和 s± 相位辨識分開。 [1](<https://www.nature.com/articles/s41467-025-65865-y>)

成立條件：需要誤差、自由度及替代模型；本式為重分析的統計記帳。

## 證據與結果

原文報告可由約 23 meV 與 6 meV 的雙能隙描述高壓微分電導，較大能隙的耦合比約 7.41。 [1](<https://www.nature.com/articles/s41467-025-65865-y>)

證據閱讀範圍：full-text
限制：數值依特定接點及模型；強耦合比採對應的轉變溫度，不能混用其他樣品 Tc。

作者用 Nb 接點取得約 1.5 meV 校準能隙，並估計鎳酸鹽接點尺度約為平均自由程的五倍。 [1](<https://www.nature.com/articles/s41467-025-65865-y>)

證據閱讀範圍：full-text
限制：校準支持儀器功能，並不消除鎳酸鹽接點的準擴散、加熱或非均勻性疑慮。

## 方法

- 以多個壓力腔與磁場掃描檢查電阻轉變及接點可重複性。
- 將不同溫度微分電導正規化後，比較單／雙能隙與不同對稱性 BTK 模型。
- 用 Sharvin 估算、正常態電阻與 Nb 標準測試界定接點模型適用範圍。

## 未解問題

- 允許接點加熱與非超導平行通道後，兩能隙的信賴區間是否仍分離？（編輯延伸提案）[1](<https://www.nature.com/articles/s41467-025-65865-y>)
- 哪些相位敏感實驗可區分符號改變的 s±、s++ 與其他可擬合光譜的態？（編輯延伸提案）[1](<https://www.nature.com/articles/s41467-025-65865-y>)

## 重現研究設計：重擬合原文 Andreev 電導與接點穩健性

輸入：原文 Source Data／補充譜線、各壓力腔溫度及場值、背景正規化流程與完整 BTK 參數表。

1. 逐接點對齊電壓、溫度、壓力及正規化參考，不混合不同腔體。
2. 先復現 Nb 標準及原作者單條低溫譜擬合。
3. 固定同一卷積及背景規則，聯合擬合溫度序列的單、雙能隙模型。
4. 重抽樣與多初值評估 Δ、Γ、Z、w 的共變，測試額外非超導通道後差異。

基線：原作者公布的兩能隙曲線與參數；替代基線為相同自由度控制下的單能隙及背景模型。

診斷：
- 能隙與展寬參數相關、邊界解及溫度連續性。
- 正規化、偏壓範圍、加熱假設對模型選擇的敏感度。

交付：
- 逐接點原圖重建與參數共變表。
- 替代模型差異及無法識別的配對性質清單。

計算資源：譜線擬合可用 CPU；新實驗需高壓低溫磁場與微接點量測系統。
範圍：重現原始光譜分析與限制，不以擬合結果冒稱已直接確定配對機制。
預期用途：預期產出可逐圖對照的數值與差異報告；本導讀尚未下載完整輸入、執行原始工作流程或重現原論文結果。

## 閱讀次序

- [2](<https://news.jlu.edu.cn/info/1021/60210.htm>) 確認吉林與中山團隊分工。
- [1](<https://www.nature.com/articles/s41467-025-65865-y>) 先讀接點估計與 Nb 校準，再讀雙能隙比較。
- [3](<https://lvpecf.jlu.edu.cn/zxgk/zxjj.htm>) 了解高壓協同量測平台，避免把所有高壓成果當作同一實驗。

## 參考文獻

[1] Jianning Guo, Yuzhi Chen, Yulong Wang, Hualei Sun, Deyuan Hu, Meng Wang, Xiaoli Huang, Tian Cui. Revealing superconducting gap in La3Ni2O7−δ by Andreev reflection spectroscopy under high pressure. 2025. peer-reviewed. https://www.nature.com/articles/s41467-025-65865-y
DOI: 10.1038/s41467-025-65865-y
查核範圍：已讀期刊索引全文中的輸運、Nb 校準、接點尺寸、BTK 段落及原文 PDF 索引首頁；直開 PDF 轉登入，未逐圖分析補充數據。

[2] 吉林大學. 物理学院黄晓丽教授等人在高压超导能隙测量技术研究中取得重要进展. 2025. official. https://news.jlu.edu.cn/info/1021/60210.htm
DOI: 未提供
查核範圍：已讀官方報導，核對共同第一作者與吉林／中山通訊團隊。

[3] 吉林大學. 中心简介：吉林大学综合极端条件高压科学中心. 頁面未標年份. official. https://lvpecf.jlu.edu.cn/zxgk/zxjj.htm
DOI: 未提供
查核範圍：已核對官方高壓科學中心頁及高壓原位多物理量協同量測設施；此頁不證明本論文使用其中所有設備。


---

## #18 Nankai University (NKU)

限定化學學院與新物質創造前沿中心的鈣鈦礦代表作。

可把高效率宣稱拆成結構、能量和量測校準，避免單一紀錄數字導向。

研究單位：
- [College of Chemistry](https://en.nankai.edu.cn/2025/0310/c23047a563822/page.htm)：半導體光電材料、量子點與溶液製程。
- [Frontiers Science Center for New Organic Matter](https://en.nankai.edu.cn/2025/0310/c23047a563822/page.htm)：本篇官方列明的研究平台；界面配體、材料結構及光電轉換。

限制：本輪只完成所列研究單位及一篇代表作的限定盤點；單位可能為母系所及其研究群，不能相加視為獨立機構。未覆蓋全校、全部研究成果、專利或完整合作網路。

下一輪追問：
- 完整計算結構與實際環境自由能項是否公開？
- 壽命測試能否與效率、初始亮度、面積和驅動模式一同取得？

# 純紅鈣鈦礦異質磊晶：從界面應變到可驗證的 LED 效率

Heterointerface Strain and Pure-Red Perovskite Light Emission

學門：C05, P07, P03, C03
機構：Nankai University (NKU)
關係：南開大學官方報導確認化學學院袁明鑒、陳軍、張偉團隊主導，南開為第一及唯一通訊作者單位；原文含多校合著。海河實驗室列為合作研究平台，不把它直接當成南開的獨立校內分支。
機構 ni2026-018：南開大學官方報導確認化學學院袁明鑒、陳軍、張偉團隊主導，南開為第一及唯一通訊作者單位；原文含多校合著。海河實驗室列為合作研究平台，不把它直接當成南開的獨立校內分支。 [1](<https://www.nature.com/articles/s41586-024-08503-9>) [2](<https://en.nankai.edu.cn/2025/0310/c23047a563822/page.htm>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

如何辨別紅光效率改善主要來自界面誘發相穩定、缺陷鈍化或光取出率，而非僅憑最高 EQE 值推定單一機制？

小尺寸 CsPbI₃ 量子點能發純紅光，卻容易在成膜時失去相穩定性。研究利用量子點與準二維鈣鈦礦的異質界面改變八面體傾斜，再把結構證據和發光、載子輸運、器件量測串起來。

## 前沿意義

材料的最佳溶液性質不會自動保留到導電固體。界面配體排列把奈米晶的熱力學、應變與電荷傳輸耦合；原子影像、理論能量與器件統計必須彼此相容。

## 先備理論

- 鹵化物鈣鈦礦相穩定與表面熱力學
- 電子顯微鏡、晶格應變與密度泛函理論
- 半導體發光動力學、載子平衡與量子效率

## 形式系統

```text
ΔG = G_δ − G_tilted；EQE = η_inj × η_rad × η_out；ε_xx=(a_x−a_ref)/a_ref
```

- δ 為非發光相；tilted 為界面誘發傾斜的發光結構，此處明定 ΔG 正值有利後者。
- η_inj、η_rad、η_out 分別為注入平衡、輻射效率與光取出；ε_xx 是相對晶格應變。

假設：
- 自由能比較需相同化學組成及熱力學條件。
- 單張 TEM 圖無法代表整片膜；器件效率亦受面積和角分布校準影響。

式子整理材料到器件的因果鏈；沒有把 DFT 總能量直接當成室溫完整自由能。

## 核心理論推導

### 1. 辨明真正三維界面

```text
ε_xx=(a_x−a_ref)/a_ref
```

用電子斷層排除投影重疊，再從原子像取得量子點與準二維相的取向關係。 [1](<https://www.nature.com/articles/s41586-024-08503-9>)

成立條件：需一致晶格參考與低劑量條件，避免束流改變材料。

### 2. 從配體到結構變形

```text
δ_bond = 180° − φ；φ = angle(Pb−I−Pb)
```

比較單側及雙側附著造成的橋鍵偏折與原文傾角空間分布，使界面設計成為可測結構控制量。 [1](<https://www.nature.com/articles/s41586-024-08503-9>)

成立條件：δ_bond 是橋鍵偏折角，與個別八面體傾角依三維幾何及投影而定；僅對稱反向等角旋轉時 θ_oct≈δ_bond/2。

### 3. 對照相穩定能量

```text
ΔG=ΔE_DFT+ΔF_vib−TΔS_other
```

把作者的結構計算置於完整熱力學框架，清楚列出哪些項有計算、哪些仍未包含。 [1](<https://www.nature.com/articles/s41586-024-08503-9>) [3](<https://pure.kaist.ac.kr/en/publications/perovskite-heteroepitaxy-for-high-efficiency-and-stable-pure-red-/>)

成立條件：此分解是導讀檢核框架，不宣稱作者已計算所有熵與振動項。

### 4. 區分光物理通道

```text
PLQY = k_r/(k_r+k_nr)
```

以功率依賴 PLQY 與瞬態吸收判斷能量轉移及非輻射損失，不能只從發光變亮推定輸運改善。 [1](<https://www.nature.com/articles/s41586-024-08503-9>)

成立條件：單一速率式僅作有效通道記帳；高注入與多相動力學需擴充。

### 5. 接回外部效率

```text
EQE=出射光子數/注入電子數
```

用 J–V–L、光譜與角分布核算外部效率，再比較面積擴大後的分布。 [1](<https://www.nature.com/articles/s41586-024-08503-9>) [3](<https://pure.kaist.ac.kr/en/publications/perovskite-heteroepitaxy-for-high-efficiency-and-stable-pure-red-/>)

成立條件：光取出、電流校準與樣本統計應與材料機制分開報告。

## 證據與結果

論文報告以界面配體排列誘發八面體傾斜，製得發光可調於 600–710 nm 的導電量子點膜。 [1](<https://www.nature.com/articles/s41586-024-08503-9>) [3](<https://pure.kaist.ac.kr/en/publications/perovskite-heteroepitaxy-for-high-efficiency-and-stable-pure-red-/>)

證據閱讀範圍：abstract
限制：已核對摘要與延伸結構圖說；未獨立重算 DFT，自由能機制仍依作者模型。

630 nm 器件的認證最高 EQE 為 24.6%；另報告 1 cm² 器件 20.5%。 [1](<https://www.nature.com/articles/s41586-024-08503-9>) [3](<https://pure.kaist.ac.kr/en/publications/perovskite-heteroepitaxy-for-high-efficiency-and-stable-pure-red-/>)

證據閱讀範圍：abstract
限制：兩數值對應不同器件尺度，不能視為量產平均。壽命需同時列初始亮度與驅動條件，故此處不單獨轉述最高壽命。

## 方法

- 用單側／雙側邊緣附著界面作結構對照，配合電子斷層及低劑量原子影像。
- 將局部應變與八面體傾角帶入結構能量比較，檢查相穩定解釋。
- 將瞬態吸收、PLQY、J–V–L 與角分布量測分別連到載子動力學和 EQE。

## 未解問題

- 匹配薄膜厚度、PLQY 與注入平衡後，界面應變本身能解釋多少效率和壽命提升？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-024-08503-9>)
- 連續電流、熱與濕度共同作用下，配體排列和八面體傾斜是否發生不可逆鬆弛？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-024-08503-9>)

## 重現研究設計：重建結構－光物理－器件的證據對照

輸入：原文補充 Notes 1–8、原始 TEM／斷層與應變資料、計算結構與設定、PLQY 及 J–V–L／角分布／壽命記錄。

1. 逐樣品核對單側與雙側磊晶的配體組成及尺寸分布。
2. 按原影像處理重建晶格應變與傾角，對照延伸圖 6–7。
3. 使用作者相同結構和計算設定重算相對能量並另列未包含的自由能項。
4. 由原始光電資料重新積分 EQE，分開比較小面積與 1 cm² 器件及驅動條件。

基線：原文 se-epitaxy／de-epitaxy 結構與器件對照；不得以外部最新紀錄替代本論文基線。

診斷：
- 影像區域選擇、參考晶格與電子劑量敏感度。
- 器件面積、角分布、初始亮度及重複器件統計。

交付：
- 結構、光譜及效率的可追溯配對表。
- 相對能量與器件重算差異及資料缺口。

計算資源：影像與曲線分析可用 CPU；原文 DFT 規模需先取得設定再估算工作站／叢集，製程重現需材料與光電設備。
範圍：目標為原作的材料及器件證據重分析；未取得完整 DFT 與量測檔前不宣稱機制重現。
預期用途：預期產出可逐圖對照的數值與差異報告；本導讀尚未下載完整輸入、執行原始工作流程或重現原論文結果。

## 閱讀次序

- [2](<https://en.nankai.edu.cn/2025/0310/c23047a563822/page.htm>) 核對主導團隊與海河平台的合作關係。
- [1](<https://www.nature.com/articles/s41586-024-08503-9>) 先讀結構延伸圖，再對照器件統計。
- [3](<https://pure.kaist.ac.kr/en/publications/perovskite-heteroepitaxy-for-high-efficiency-and-stable-pure-red-/>) 交叉核對摘要的效率、面積和出版資料。
- [4](<https://www.nature.com/articles/s41578-022-00459-4>) 以產業尺度與可靠度要求對照單一器件紀錄，留意該回顧的作者校正。

## 參考文獻

[1] Keyu Wei, Tong Zhou, Yuanzhi Jiang, Changjiu Sun, Yulong Liu, Saisai Li, Siyu Liu, Xinliang Fu, Cejun Hu, Shun Tian, Yingguo Yang, Xuewen Fu, Najla AlMasoud, Saif M. H. Qaid, Mohammad Khaja Nazeeruddin, Hsien Yi Hsu, Wen Di Li, Ji Tae Kim, Run Long, Wei Zhang, Jun Chen, Mingjian Yuan. Perovskite heteroepitaxy for high-efficiency and stable pure-red LEDs. 2025. peer-reviewed. https://www.nature.com/articles/s41586-024-08503-9
DOI: 10.1038/s41586-024-08503-9
查核範圍：已查期刊摘要、延伸圖 1–10 圖說及出版資訊；未讀到完整付費主文與補充計算輸入，推導明示檢核式並非補造作者計算。

[2] Nankai University. NKU Team Cracks the Technical Problem of Pure Red Perovskite LEDs, and the Results Published in Nature. 2025. official. https://en.nankai.edu.cn/2025/0310/c23047a563822/page.htm
DOI: 未提供
查核範圍：已讀官方內文，確認化學學院、第一／通訊單位與三個研究平台名稱。

[3] KAIST. KAIST institutional publication record: Perovskite heteroepitaxy for high-efficiency and stable pure-red LEDs. 2025. official. https://pure.kaist.ac.kr/en/publications/perovskite-heteroepitaxy-for-high-efficiency-and-stable-pure-red-/
DOI: 未提供
查核範圍：已讀合著機構保存的完整摘要、作者表、DOI 及出版紀錄；與 P 為同一研究，不算獨立重現或額外實驗。

[4] Tae-Hee Han, Kyung Yeon Jang, Yitong Dong, Richard H. Friend, Edward H. Sargent, Tae-Woo Lee. A roadmap for the commercialization of perovskite light emitters. 2022. peer-reviewed. https://www.nature.com/articles/s41578-022-00459-4
DOI: 10.1038/s41578-022-00459-4
查核範圍：已核對期刊摘要、作者、題名及校正提示；作器件尺度與商業化限制的背景，不作 2025 器件結果的獨立驗證。


---

## #19 Massachusetts Institute of Technology (MIT)

限定 CSAIL／Julia Lab 的生成式相圖研究，並核對數學系共同隸屬。

可直接銜接物理機率模型、開放原始程式與相界的解析對照。

研究單位：
- [Computer Science and Artificial Intelligence Laboratory（CSAIL）](https://news.mit.edu/2024/scientists-use-generative-ai-complex-questions-physics-0516)：科學計算、機率模型及機器學習。
- [Julia Lab](https://julia.mit.edu/)：CSAIL 相關研究群；科學計算語言及物理生成模型。

限制：本輪只完成所列研究單位及一篇代表作的限定盤點；單位可能為母系所及其研究群，不能相加視為獨立機構。未覆蓋全校、全部研究成果、專利或完整合作網路。

下一輪追問：
- 作者原例是否可在現有 Julia 版本原樣執行？
- 完整生成模型成本加入後，效率比較是否仍一致？

# 用生成式分類器找相界：把量測機率模型轉成物理診斷

Phase Diagrams from Generative Classifiers and Measurement Statistics

學門：P04, X02, X01, P05
機構：Massachusetts Institute of Technology (MIT)
關係：原文列 Frank Schäfer 於 MIT CSAIL，Alan Edelman 於 CSAIL 及數學系；Julian Arnold、Christoph Bruder 於 University of Basel。MIT 官方新聞確認 Julia Lab 合作，本篇為 MIT 與 Basel 合著而非 MIT 單獨成果。
機構 ni2026-019：原文列 Frank Schäfer 於 MIT CSAIL，Alan Edelman 於 CSAIL 及數學系；Julian Arnold、Christoph Bruder 於 University of Basel。MIT 官方新聞確認 Julia Lab 合作，本篇為 MIT 與 Basel 合著而非 MIT 單獨成果。 [1](<https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.132.207301>) [2](<https://news.mit.edu/2024/scientists-use-generative-ai-complex-questions-physics-0516>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

在同樣樣本與參數網格下，已知或估計的量測分布能否比直接訓練分類器更有效辨認相界，並避免標籤不平衡產生假訊號？

相圖可以視為參數區域的分類問題，但研究的出發點是量測分布而非黑箱標籤。以 Boltzmann 分布或量子態測量機率構造生成式分類器，將物理先驗轉成可計算的後驗機率及相變指標。

## 前沿意義

生成模型未必用於產生圖片；它也可直接表示多體系統的統計量。前沿難點在於將有限尺寸、機率模型誤差和相界指標分開，而非把分類準確率當作新相的物理證明。

## 先備理論

- 統計系綜、配分函數與有限尺寸相變
- Bayesian 分類與機率密度估計
- 量子基態、測量基底及數值多體方法

## 形式系統

```text
P(y|x)=P(x|y)P(y)/Σ_zP(x|z)P(z)；P(x|y)=|Γ_y|⁻¹Σ_{γ∈Γ_y}P(x|γ)
```

- γ：哈密頓量或溫度參數；Γ_y：標籤 y 對應的參數點集合。
- x：量測結果；每類先驗取相等時，需在類內除以點數。

假設：
- 量測分布需歸一化或以一致方式估計，不能任意省略各參數的配分函數。
- 有限系統的急變是相界估計，不是熱力學極限的自動證明。

把物理機率模型與標籤規則分開，才能測試分類器改善究竟來自何種先驗。

## 核心理論推導

### 1. 由系統建立似然

```text
P(x|γ)=exp[−βE_γ(x)]/Z_γ；或 P(x|γ)=|⟨x|ψ_γ⟩|²
```

古典與量子系統各用適合的機率表示，將物理模型誤差顯式保留。 [3](<https://arxiv.org/html/2306.14894v2>)

成立條件：量子式依指定測量基底；古典式適用相應平衡系綜。

### 2. 類內平均避免樣本偏置

```text
P(x|y)=Σ_{γ∈Γ_y}P(x|γ)/|Γ_y|
```

把參數點集合轉成類別似然，避免網格較密一側自動取得較高先驗。 [3](<https://arxiv.org/html/2306.14894v2>)

成立條件：類內均勻抽樣與類別均勻先驗是兩個不同選擇。

### 3. 以 Bayes 規則封閉分類

```text
P(y|x)∝P(x|y)P(y)
```

不另訓練判別器即可計算後驗；若似然靠神經網路近似，訓練成本仍需計入。 [3](<https://arxiv.org/html/2306.14894v2>)

成立條件：所有類別必須使用相同歸一化及數值精度。

### 4. 將單次測量平均回參數空間

```text
P(y|γ)=E_{x∼P(x|γ)}[P(y|x)]
```

相區的後驗隨參數急變提供邊界指標；有限 Monte Carlo 樣本應附不確定度。 [3](<https://arxiv.org/html/2306.14894v2>)

成立條件：自相關樣本不可當成同數量獨立樣本。

### 5. 用可驗證相界檢查指標

```text
各向異性 Ising：sinh(2βJ_x)sinh(2βJ_y)=1
```

原例的解析臨界線提供對照，另對量子鏈比較基態指標及有限尺寸效應。 [3](<https://arxiv.org/html/2306.14894v2>) [4](<https://github.com/arnoldjulian/Mapping-out-phase-diagrams-with-generative-classifiers>)

成立條件：解析線為無限系統基準；作者有限 L=20 資料允許偏移。

## 證據與結果

研究將生成式分類框架應用於古典平衡系統與量子基態相圖。 [1](<https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.132.207301>) [3](<https://arxiv.org/html/2306.14894v2>)

證據閱讀範圍：abstract
限制：範例成功不代表未知量測分布可免費取得；模型建構和採樣成本須一併計算。

原文推導等類別先驗的後驗，指出未校正的類別點數不平衡會扭曲相界訊號。 [3](<https://arxiv.org/html/2306.14894v2>)

證據閱讀範圍：full-text
限制：已讀主文式 1–2 及分類架構；對具體任務仍需核對參數網格與資料切分。

## 方法

- 以量測統計生成 P(x|γ)，將參數點粗粒化為類別。
- 比較已知相區、局部二分類與參數預測等不同相界指標。
- 在 anisotropic Ising 與 cluster-Ising 原例對照生成式與判別式方法。

## 未解問題

- 當生成模型在稀有構型上有偏差時，相界指標會比平均似然更早失真嗎？（編輯延伸提案）[3](<https://arxiv.org/html/2306.14894v2>)
- 在沒有解析相界的系統，能否用不同測量基底、尺寸與獨立物理可觀測量交叉驗證？（編輯延伸提案）[3](<https://arxiv.org/html/2306.14894v2>)

## 重現研究設計：執行作者 Julia 相圖程式與原始小系統資料

輸入：作者 repo 的 source、data 及 package 環境；README 明列 anisotropic Ising L=20、cluster-Ising L=7，部分資料需解壓。

1. 固定作者 repo commit、Julia 版本、環境及輸入資料雜湊。
2. 按 README activate／instantiate，先執行原版 run_main_2D.jl。
3. 重建原例相界圖，確認類別先驗、參數點集合及同一採樣資料。
4. 用作者相同設定執行量子鏈及判別式對照，另外記錄牆鐘時間與資料生成成本。

基線：原論文圖及各向異性 Ising 解析臨界線；以同一有限尺寸和資料切分比較。

診斷：
- 後驗歸一化、類別不平衡與樣本自相關。
- 相界定位誤差、亂數種子、模型近似及執行時間。

交付：
- 原圖對照、相界點座標與誤差表。
- 固定版本的命令、環境和資料清單。

計算資源：作者提供 L=7 量子鏈及 L=20 古典例，為 CPU 重現候選；完整成本須實際量測，不預先保證所需時間。
範圍：使用作者原始程式與公開原例資料，目標為原研究圖表；本導讀未執行，也不以另寫教具替代。
預期用途：預期產出可逐圖對照的數值與差異報告；本導讀尚未下載完整輸入、執行原始工作流程或重現原論文結果。

## 閱讀次序

- [2](<https://news.mit.edu/2024/scientists-use-generative-ai-complex-questions-physics-0516>) 辨認 MIT／Basel 合著與 Julia Lab 關係。
- [3](<https://arxiv.org/html/2306.14894v2>) 讀式 1–2、三種相圖任務及資料生成補充。
- [4](<https://github.com/arnoldjulian/Mapping-out-phase-diagrams-with-generative-classifiers>) 依 README 取得原始例和環境，先做最小可行復現。
- [1](<https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.132.207301>) 核對 2024 PRL 正式出版紀錄。

## 參考文獻

[1] Julian Arnold, Frank Schäfer, Alan Edelman, Christoph Bruder. Mapping Out Phase Diagrams with Generative Classifiers. 2024. peer-reviewed. https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.132.207301
DOI: 10.1103/PhysRevLett.132.207301
查核範圍：核對正式題名、摘要、DOI 與出版日期；方法閱讀使用 A 的 2023 v2，未聲稱逐字比對兩版本全部差異。

[2] Adam Zewe. Scientists use generative AI to answer complex questions in physics. 2024. official. https://news.mit.edu/2024/scientists-use-generative-ai-complex-questions-physics-0516
DOI: 未提供
查核範圍：已讀 MIT 官方報導，確認 CSAIL、Julia Lab、MIT 數學系與 Basel 作者分工。

[3] Julian Arnold, Frank Schäfer, Alan Edelman, Christoph Bruder. Mapping out phase diagrams with generative classifiers. 2023. preprint. https://arxiv.org/html/2306.14894v2
DOI: 10.48550/arXiv.2306.14894
查核範圍：已讀作者隸屬、Bayes 分類與參數粗粒化公式、方法及補充架構；HTML 另有動態排版日期，出版年以 arXiv 版本及 PRL 為準。

[4] Julian Arnold, Frank Schäfer, Alan Edelman, Christoph Bruder. Author Julia implementation: Mapping out phase diagrams with generative classifiers. 頁面未標年份. author-deposited. https://github.com/arnoldjulian/Mapping-out-phase-diagrams-with-generative-classifiers
DOI: 未提供
查核範圍：已讀作者 README，核對 L=20／L=7 範例、data 目錄及 Julia 執行方式；尚未 checkout 固定 commit 或執行。


---

## #20 Shandong University (SDU)

限定晶體材料研究所／研究院網站與全國重點實驗室；同一母機構不重複計數。

與吉林能隙題分工，著重體超導、材料品質及判據的可追溯性。

研究單位：
- [晶體材料研究所（論文所用單位名稱）](https://www.icm.sdu.edu.cn/yjsgk.htm)：晶體生長、結構與物性；保留論文發表時 Institute of Crystal Materials 名稱。
- [晶體材料全國重點實驗室](https://jty.sdu.edu.cn/yjygk/yjyjs.htm)：依托山東大學的研究平台，2024 重組；本篇單晶生長及超導研究主體。

限制：本輪只完成所列研究單位及一篇代表作的限定盤點；單位可能為母系所及其研究群，不能相加視為獨立機構。未覆蓋全校、全部研究成果、專利或完整合作網路。

下一輪追問：
- 資料 v1 與正式刊版後的新版本改了哪些數值？
- 所有高壓曲線能否與同一晶體的氧含量及結構一一對應？

# 從常壓長晶到高壓體超導：96 K 鎳酸鹽需要哪些相互獨立證據？

Crystal Quality, Structural Phases and Bulk Superconductivity in Sm-Substituted Nickelates

學門：P07, C05, C04, X06
機構：Shandong University (SDU)
關係：原文第一隸屬為 State Key Laboratory of Crystal Materials, Institute of Crystal Materials, Shandong University；李飛宇、陶緒堂、張俊杰等屬此單位。官方確認山東團隊牽頭，HPSTAR、SHARPS、中科院及其他合作者各自獨立；未將它們併為山東分支。
機構 ni2026-020：原文第一隸屬為 State Key Laboratory of Crystal Materials, Institute of Crystal Materials, Shandong University；李飛宇、陶緒堂、張俊杰等屬此單位。官方確認山東團隊牽頭，HPSTAR、SHARPS、中科院及其他合作者各自獨立；未將它們併為山東分支。 [1](<https://www.nature.com/articles/s41586-025-09954-4>) [2](<https://www.view.sdu.edu.cn/info/1003/208440.htm>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

Sm 等價取代造成的晶格畸變，如何與氧缺陷、相夾雜和靜水壓條件分離，才能判斷 Tc 提升與體超導的來源？

這篇工作把晶體生長品質、壓力介質、結構相與超導判據放在同一材料序列比較。導讀刻意分開最高電阻起始溫度、零電阻和 Meissner 訊號，讓讀者看見「體超導」是多種量測共同支撐的命題。

## 前沿意義

高壓鎳酸鹽若只有局部導電通路轉變，尚不足以建立材料機制。常壓助熔劑長晶與多種體敏感表徵提高了可重複研究的可能，也把結構－超導的單一對稱性敘事推向更細緻檢驗。

## 先備理論

- 晶體繞射、局部結構與核四極共振
- 超導輸運、磁化率與退磁因子
- 氧化物缺陷化學及高壓相圖分析

## 形式系統

```text
v_Ni = 2.5−δ（La、Sm 均為 +3）；ρ=RA/L；T_c,onset ≠ T_c,zero ≠ T_c,mag
```

- 材料為 La₃₋ₓSmₓNi₂O₇₋δ；v_Ni 是電中性給出的平均形式價數。
- onset、zero、mag 各指電阻開始偏離、達到零值判準及磁性轉變。

假設：
- 等價取代不自動改變形式價數，但實際氧非化學計量可能改變。
- 不同壓力腔、壓力介質與樣品不能不加註便合成一條 Tc 曲線。

化學壓力、實際外壓和載子濃度是不同控制量；題名的最高溫度須追溯到相應判據。

## 核心理論推導

### 1. 先約束化學自由度

```text
3(3−x)+3x+2v_Ni=2(7−δ)
```

電中性指出 Sm 取代與氧缺陷扮演不同角色，需用成分與氧含量證據限制材料比較。 [1](<https://www.nature.com/articles/s41586-025-09954-4>)

成立條件：形式價數不等於各軌域實際佔據；此式為化學檢核。

### 2. 建立結構同一性

```text
I_hkl ∝ |Σ_j f_j exp[2πi(hx_j+ky_j+lz_j)]|²
```

用繞射精修配合局部 STEM 和 NQR，交叉排查混合層序及局部環境差異。 [1](<https://www.nature.com/articles/s41586-025-09954-4>)

成立條件：反射強度需校正；單一平均精修不排除少量夾雜。

### 3. 使輸運判據可追溯

```text
T_c,onset：偏離正常態；T_c,zero：達儀器零值判準
```

逐樣品記錄轉變寬度與測量底限，區分起始、連通通道與整體轉變。 [1](<https://www.nature.com/articles/s41586-025-09954-4>) [3](<https://zenodo.org/records/17310348>)

成立條件：必須沿用作者的判準與壓力標定，不從平滑圖形另選最有利溫度。

### 4. 加入磁性獨立限制

```text
χ_meas=M/H_app；H_int=H_app−N_d M
```

磁化率及 Meissner 響應提供與電流通道不同的體超導證據，同時檢查壓力腔背景。 [1](<https://www.nature.com/articles/s41586-025-09954-4>)

成立條件：N_d 為退磁因子；未校正前不把原始磁矩直接換成百分之百超導體積。

### 5. 結合低溫結構相圖

```text
T_c = T_c(P,x,δ,結構,壓力介質)
```

比較在超導溫區的實際結構，而非把室溫四方化壓力當成唯一必要條件。 [1](<https://www.nature.com/articles/s41586-025-09954-4>) [3](<https://zenodo.org/records/17310348>)

成立條件：這是受控變數清單，不是已知可分離的擬合函數。

## 證據與結果

La₂SmNi₂O₇ 在 21.6 GPa 報告電阻起始約 92 K、零電阻約 73 K；另在 20.6 GPa 出現約 60 K 的 Meissner 訊號。 [1](<https://www.nature.com/articles/s41586-025-09954-4>)

證據閱讀範圍：abstract
限制：這些溫度與壓力不相同，不可改寫為「92 K 完全抗磁」；磁性體積估算仍需背景及幾何校正。

La₁.₅₇Sm₁.₄₃Ni₂O₇₋δ 的電阻起始達 96 K；結構研究指出單斜及四方結構皆可支援超導。 [1](<https://www.nature.com/articles/s41586-025-09954-4>)

證據閱讀範圍：abstract
限制：96 K 是起始溫度；晶格畸變與 Tc 的相關不能單獨證明配對機制。

## 方法

- 結合成分分析、單晶繞射、NQR 及 STEM 排查非均勻性與層序夾雜。
- 在記錄介質與壓力歷史下比較四探針輸運及直流磁化率。
- 以低溫高壓同步輻射結構測定連接 T–P 相圖，避免只用室溫結構推論。

## 未解問題

- 控制氧缺陷與壓力介質後，Sm 序列的晶格畸變與 Tc 關聯還有多大？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-025-09954-4>)
- 單斜與四方超導區能否用同一軌域或磁漲落模型說明，哪些光譜最有區辨力？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-025-09954-4>)

## 重現研究設計：核對原文晶體品質與多判據 T–P 圖

輸入：Zenodo 17310348 v1 及其後續版本、原文 Source Data、CCDC 2315725／2418256、各壓力介質和樣品對應表。

1. 固定論文與資料版本，先比較 Zenodo v1 與新版的差異。
2. 按作者樣品編號重算輸運起始、零值及轉變寬度，保留儀器底限。
3. 重建磁性背景扣除與幾何假設，將磁性轉變單獨標在相圖。
4. 將低溫高壓精修結果、成分及 STEM／NQR 證據與各條曲線配對，檢查 96 K 敘述的適用範圍。

基線：原文各圖和同一樣品的起始／零值／磁性判準；與母材比較須對齊壓力與介質。

診斷：
- 資料版本、壓力標定、背景扣除及退磁校正。
- 不同判準、不同樣品的相圖差異是否被清楚呈現。

交付：
- 逐樣品多判據相圖及原始數值來源表。
- 結構與超導關聯的替代解釋檢查表。

計算資源：表格、繞射及曲線重分析可在 CPU 工作站進行；原實驗需單晶生長、高壓磁性及同步輻射設施。
範圍：優先重建作者原數據的結構及轉變判據；不把常壓長晶誤寫成常壓超導。
預期用途：預期產出可逐圖對照的數值與差異報告；本導讀尚未下載完整輸入、執行原始工作流程或重現原論文結果。

## 閱讀次序

- [2](<https://www.view.sdu.edu.cn/info/1003/208440.htm>) 先確認山東與高壓合作團隊分工。
- [1](<https://www.nature.com/articles/s41586-025-09954-4>) 區分摘要中的三類轉變溫度和結構證據。
- [3](<https://zenodo.org/records/17310348>) 固定資料版本並對照原始圖表。
- [4](<https://jty.sdu.edu.cn/yjygk/yjyjs.htm>) 核對研究所與全國重點實驗室的母機構關係。

## 參考文獻

[1] Feiyu Li, Zhenfang Xing, Di Peng, Jie Dou, Ning Guo, Liang Ma, Yulin Zhang, Lingzhen Wang, Jun Luo, Jie Yang, Jian Zhang, Tieyan Chang, Yu-Sheng Chen, Weizhao Cai, Jinguang Cheng, Yuzhu Wang, Yuxin Liu, Tao Luo, Naohisa Hirao, Takahiro Matsuoka, Hirokazu Kadobayashi, Zhidan Zeng, Qiang Zheng, Rui Zhou, Qiaoshi Zeng, Xutang Tao, Junjie Zhang. Bulk superconductivity up to 96 K in pressurized nickelate single crystals. 2026. peer-reviewed. https://www.nature.com/articles/s41586-025-09954-4
DOI: 10.1038/s41586-025-09954-4
查核範圍：核對摘要、圖題、資料聲明、完整作者隸屬與貢獻；線上 2025、卷期 2026。合作者全文 PDF 超過工具上限，未聲稱已讀所有方法參數。

[2] 山東大學. Nature发文！张俊杰/陶绪堂团队镍基高温超导研究取得新突破. 2025. official. https://www.view.sdu.edu.cn/info/1003/208440.htm
DOI: 未提供
查核範圍：已讀官方長晶及合作分工報導。

[3] Junjie Zhang. Bulk superconductivity up to 96 K in pressurized nickelate single crystals — dataset v1. 2025. author-deposited. https://zenodo.org/records/17310348
DOI: 10.5281/zenodo.17310348
查核範圍：已開作者資料登錄，核對 v1 日期、作者與新版本提示；未下載並重算資料。

[4] 山東大學. 晶体材料研究院介绍. 頁面未標年份. official. https://jty.sdu.edu.cn/yjygk/yjyjs.htm
DOI: 未提供
查核範圍：已讀官方機構介紹，確認實驗室依托山東大學、1984 基於晶體材料研究所設立及 2024 重組為全國重點實驗室。


---

## #21 Stanford University

限定統計／數學的可信科學篩選研究。

直接補足 AI 研究中常被省略的選後錯誤控制，且有完整原文和原碼。

研究單位：
- [Department of Statistics](https://statistics.stanford.edu/)：統計推論、校準、多重檢定與資料科學。
- [Department of Mathematics](https://mathematics.stanford.edu/)：機率、分析及數學方法；Candès 在原文的共同隸屬。

限制：本輪只完成所列研究單位及一篇代表作的限定盤點；單位可能為母系所及其研究群，不能相加視為獨立機構。未覆蓋全校、全部研究成果、專利或完整合作網路。

下一輪追問：
- 實測藥物案例是否能取得原始資料與相同切分？
- 跨輪次或分布漂移下，應改用哪種可證明的校準設計？

# 從預測到可信篩選：共形 p 值如何控制入選名單的假發現？

Selection by Prediction with Conformal p-values and False Discovery Control

學門：M06, X02, X06
機構：Stanford University
關係：JMLR 原文首頁列 Ying Jin 於 Stanford Department of Statistics，Emmanuel J. Candès 於 Statistics 與 Mathematics。校方人物頁亦列相關論文；隸屬以 2023 原文為準，不以作者後續職位回填。
機構 ni2026-021：JMLR 原文首頁列 Ying Jin 於 Stanford Department of Statistics，Emmanuel J. Candès 於 Statistics 與 Mathematics。校方人物頁亦列相關論文；隸屬以 2023 原文為準，不以作者後續職位回填。 [1](<https://www.jmlr.org/papers/volume24/22-1176/22-1176.pdf>) [2](<https://profiles.stanford.edu/emmanuel-candes?tab=bio>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

當每個候選的真實結果未知、所有 p 值共用校準集時，如何在有限樣本下控制入選名單的 FDR，而不是誤把個別預測覆蓋率當成選後保證？

預測準確或單點區間有效，不保證挑出的研究候選名單可靠。這篇工作把「尚未觀測結果超過門檻」寫成隨機虛無假設，利用共形分數和 BH 篩選控制平均假發現比例，特別處理共用校準資料造成的相依。

## 前沿意義

科學篩選的錯誤定義是入選集合中的不合格比例。虛無集合本身隨資料變動，傳統固定假設檢定的條件 p 值論述不能直接套用，證明須處理排序、相依與隨機假設。

## 先備理論

- 交換性、次序統計及共形推論
- BH 多重檢定、FDR 與 PRDS
- 條件機率、leave-one-out 證明及資料切分

## 形式系統

```text
H_j:Y_j≤c_j；p_j=[Σ_i1{V_i<v̂_j}+U_j(1+Σ_i1{V_i=v̂_j})]/(n+1)；FDR=E[|R∩H₀|/(|R|∨1)]
```

- V_i=V(X_i,Y_i)；v̂_j=V(X_j,c_j)；V 對 y 單調不減。
- U_j 為獨立均勻隨機數；R 是依 p 值產生的入選集合。

假設：
- 預測器訓練與校準／測試資料分離；採原文定理 3 的 iid 及門檻相依條件。
- 一般交換資料須改用定理 6 的條件交換性、無 ties 與確定性 p 值，不能混用兩個定理。

保證針對平均 FDR；不是每次名單都至多有 q 比例錯誤，也不是 P(H_j 真|p_j) 的後驗機率。

## 核心理論推導

### 1. 把科學篩選寫成隨機假設

```text
H₀={j:Y_j≤c_j}
```

假發現是入選卻未超過門檻；先固定實際科學終點，避免用預測標籤取代真實結果。 [1](<https://www.jmlr.org/papers/volume24/22-1176/22-1176.pdf>)

成立條件：門檻可隨資料變，但必須符合所用定理的相依條件。

### 2. 用單調性比較可見與 oracle 分數

```text
Y_j≤c_j ⇒ V(X_j,Y_j)≤v̂_j ⇒ p_j*≤p_j
```

在虛無事件上，可計算 p 值比真正結果的 oracle 排序更保守。 [1](<https://www.jmlr.org/papers/volume24/22-1176/22-1176.pdf>)

成立條件：單調是對 y，而不是要求對 X 或模型預測單調。

### 3. 保留正確的機率敘述

```text
P(p_j≤α 且 j∈H₀)≤α
```

虛無事件和 p 值可能相依，所以不能改寫為一般條件虛無下的均勻性。 [1](<https://www.jmlr.org/papers/volume24/22-1176/22-1176.pdf>)

成立條件：需對校準、測試及隨機化共同平均。

### 4. 以 BH 選集合

```text
k*=max{k:p_(k)≤qk/m}；R={j:p_j≤qk*/m}
```

排序後的截點會隨整個候選池改變；固定單點閾值無法提供同一選後結論。 [1](<https://www.jmlr.org/papers/volume24/22-1176/22-1176.pdf>)

成立條件：沒有合格 k 時 R 為空，分母採 |R|∨1。

### 5. 以相依論證完成 FDR 界

```text
Σ_j E[1{j∈R∩H₀}/(|R|∨1)]≤q
```

原文以修改一座標後的 PRDS 與 leave-one-out 控制共用校準造成的相依；交換版另有證明。 [1](<https://www.jmlr.org/papers/volume24/22-1176/22-1176.pdf>)

成立條件：不可把 p 值彼此獨立當成簡化假設跳過此步。

## 證據與結果

定理 3 在其獨立性與單調分數條件下證明 cfBH 的有限樣本 FDR≤q。 [1](<https://www.jmlr.org/papers/volume24/22-1176/22-1176.pdf>)

證據閱讀範圍：full-text
限制：只說「資料可交換」不足以概括所有門檻選法；訓練洩漏、族群轉移可能破壞條件。

定理 6 給出條件交換且無 ties 的確定性版本，適用於有限母體不放回抽樣等情境。 [1](<https://www.jmlr.org/papers/volume24/22-1176/22-1176.pdf>)

證據閱讀範圍：full-text
限制：確定性 p 值和隨機 ties 處理不同；不能將一個版本的公式搭配另一版本的條件。

## 方法

- 以對結果單調的分數，把未觀測結果的門檻轉成可計算的共形排序。
- 使用 BH 資料相依截點，同時處理共用校準集造成的相依。
- 比較原文模擬設定、分數類型與預測器，量測 FDR 和入選效能。

## 未解問題

- 校準資料來自歷史候選，而新候選化學骨架或族群分布改變時，哪些重新加權條件仍足以控制 FDR？（編輯延伸提案）[1](<https://www.jmlr.org/papers/volume24/22-1176/22-1176.pdf>)
- 多輪篩選會回頭用已入選結果訓練模型，如何避免自適應更新破壞後續校準？（編輯延伸提案）[1](<https://www.jmlr.org/papers/volume24/22-1176/22-1176.pdf>)

## 重現研究設計：重跑作者 cfBH 模擬並檢查有限樣本假發現

輸入：JMLR 連結的 ying531/selcf_paper；原文 Table 2 的八種資料機制；Python numpy、pandas、sklearn。公開 repo 此次查見 simulation／utils，未見完整藥物實測資料。

1. 固定 repo commit 與 sklearn 版本，核對 README 目錄拼法和實際入口。
2. 依原文設定選噪聲、測試量、q、分數及預測器，保留訓練／校準／測試分離。
3. 執行獨立重複並保存每次入選數、假入選數及 FDP，平均得到 FDR。
4. 與原文曲線及未校準篩選比較，另以交換性破壞情境標示方法失效而非混入主結果。

基線：原文 Table 2 機制及相同 q；Monte Carlo 誤差須附上，單次 FDP 超過 q 不代表定理失敗。

診斷：
- 樣本切分、ties、分數單調性與空入選集合。
- 平均 FDP 的 Monte Carlo 誤差及選擇效能，禁止只看預測 MSE。

交付：
- 原設定的 FDR／power 曲線與重複次數。
- 亂數、版本、參數與違反假設的反例紀錄。

計算資源：原作者 Python 模擬可用 CPU；全八設定與多種模型的大量重複可能需批次運算，實際耗時待量測。
範圍：使用原論文模擬機制及原碼，不把自行新增的藥物資料當成作者實驗重現。
預期用途：預期產出可逐圖對照的數值與差異報告；本導讀尚未下載完整輸入、執行原始工作流程或重現原論文結果。

## 閱讀次序

- [2](<https://profiles.stanford.edu/emmanuel-candes?tab=bio>) 核對作者與 Stanford 統計／數學關係。
- [1](<https://www.jmlr.org/papers/volume24/22-1176/22-1176.pdf>) 依式 4、定理 3、Lemma 5、定理 6 讀出不同保證。
- [3](<https://github.com/ying531/selcf_paper>) 核對原模擬入口、參數與公開資料範圍。

## 參考文獻

[1] Ying Jin, Emmanuel J. Candès. Selection by Prediction with Conformal p-values. 2023. peer-reviewed. https://www.jmlr.org/papers/volume24/22-1176/22-1176.pdf
DOI: 未提供
查核範圍：已讀原文首頁隸屬、方法第 2 節、式 4、定理 3／6 與 Lemma 5；未逐行驗證 41 頁所有證明。首頁只列 Published 4/23，未提供日，故 date 留空。

[2] Stanford University. Emmanuel Candes — Stanford Profiles. 頁面未標年份. official. https://profiles.stanford.edu/emmanuel-candes?tab=bio
DOI: 未提供
查核範圍：已核對官方人物頁的數學／統計任職及論文條目；歷史作者隸屬以 P 首頁為準。

[3] Ying Jin, Emmanuel J. Candès. selcf_paper: code for Selection by Prediction with Conformal p-values. 頁面未標年份. author-deposited. https://github.com/ying531/selcf_paper
DOI: 未提供
查核範圍：由 JMLR 正式頁 code 連結到作者 repo；已讀 README 的模擬參數及依賴，未執行或宣稱有完整實測資料。


---

## #22 Swiss Federal Institute of Technology Zurich (ETH Zurich)

限定 SAM 與 ETH AI Center 的 PDE 機器學習代表作。

有明確原始算子、資料增廣數學和公開權重，可建立可證偽的 AI for science 導讀。

研究單位：
- [Seminar for Applied Mathematics（SAM）](https://math.ethz.ch/sam)：數值分析、PDE 與科學計算；本篇作者的主要隸屬。
- [ETH AI Center](https://ai.ethz.ch/)：跨領域 AI 研究中心；Raonić、Mishra 在原文的共同隸屬。

限制：本輪只完成所列研究單位及一篇代表作的限定盤點；單位可能為母系所及其研究群，不能相加視為獨立機構。未覆蓋全校、全部研究成果、專利或完整合作網路。

下一輪追問：
- 能否在相同資料預算下重建新 PDE 的完整誤差分布？
- 預訓練資料品質與守恆偏差如何影響跨方程轉移？

# Poseidon 偏微分方程基礎模型：半群增廣是否真的轉移到新物理？

Poseidon: Semigroup Training and Transfer across PDE Solution Operators

學門：X02, M07, X01, P01
機構：Swiss Federal Institute of Technology Zurich (ETH Zurich)
關係：原文列七位作者於 ETH Zurich Seminar for Applied Mathematics；Bogdan Raonić、Siddhartha Mishra 另列 ETH AI Center。ETH 官方 SAM 報告 2024-38 收錄同作，兩者皆屬 ETH，並非兩家獨立機構。
機構 ni2026-022：原文列七位作者於 ETH Zurich Seminar for Applied Mathematics；Bogdan Raonić、Siddhartha Mishra 另列 ETH AI Center。ETH 官方 SAM 報告 2024-38 收錄同作，兩者皆屬 ETH，並非兩家獨立機構。 [1](<https://papers.nips.cc/paper/2024/file/84e1b1ec17bb11c57234e96433022a9a-Paper-Conference.pdf>) [2](<https://math.ethz.ch/sam/research/reports/.ethz_search.html?year=2024>) [3](<https://arxiv.org/html/2405.19101v2>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

如何區分預訓練帶來的可轉移物理表示、單純增加訓練配對數、模型容量與資料洩漏，並公平評估新 PDE 的樣本效率？

Poseidon 學的是初始條件到解場的算子，以多尺度 transformer 和時間條件化層正規化表示時間演化。其重要設計是利用半群性從同一軌跡產生多個輸入輸出對，再測試少量下游樣本能否適應未預訓練過的方程。

## 前沿意義

基礎模型通常需要巨大多樣資料；本作從少數流體方程出發，挑戰跨方程轉移是否可行。真正的研究問題不是一張漂亮流場圖，而是對未見算子、長時間誤差與計算成本的可重現比較。

## 先備理論

- PDE 適定性、解算子及半群
- 數值離散誤差、時間推進與守恆律
- 神經算子、多尺度 attention 及遷移學習

## 形式系統

```text
S(t+s,a)=S(t,S(s,a))；S_θ(t_j−t_i,u_i)≈u_j；u_i=S(t_i,a)
```

- S 是固定方程與邊界條件的解算子；a 是完整狀態。
- S_θ 為時間條件化的 scOT；all2all 使用同軌跡的多組 i≤j 配對。

假設：
- 半群性需狀態與固定參數足以決定未來；有外部時變強迫時須增廣狀態或限定條件。
- 同軌跡配對高度相關，資料切分應在軌跡層級進行。

配對數增多改善監督訊號，但不等於產生同數量獨立初始條件。

## 核心理論推導

### 1. 從 PDE 定義預測目標

```text
∂ₜu+L(u,∇u,…)=0；u(0)=a；B(u)=0
```

固定算子、邊界和狀態通道，避免把不同物理問題無標識地混成同一映射。 [3](<https://arxiv.org/html/2405.19101v2>)

成立條件：高階時間方程與常數係數／源項可透過狀態增廣表示。

### 2. 半群產生多時間配對

```text
u_j=S(t_j−t_i,u_i)
```

同軌跡任何前後時間可作監督，11 個快照包含 i=j 時共有 66 組。 [3](<https://arxiv.org/html/2405.19101v2>)

成立條件：自治性與固定邊界是條件；identity 配對不能跨訓練測試洩漏。

### 3. 多尺度算子參數化

```text
S_θ=Recover ∘ scOT_t ∘ Embed
```

用局部視窗、跨尺度混合與時間條件化層正規化表示不同尺度的動力學。 [3](<https://arxiv.org/html/2405.19101v2>)

成立條件：網格泛化和物理守恆不是架構名稱自動保證，需實測。

### 4. 跨算子平均訓練

```text
θ*=argmin_θ mean_{λ,ξ,i≤j} ℓ(S_θ(Δt,u_i),u_j)
```

對方程 λ、初態分布 ξ 與時間對平衡損失，保留預訓練資料來源以解釋轉移。 [3](<https://arxiv.org/html/2405.19101v2>) [4](<https://github.com/camlab-ethz/poseidon>)

成立條件：損失範數、正規化及採樣權重必須對照原碼。

### 5. 把新通道與核心分開調適

```text
θ=(θ_core,θ_embed,θ_time)；η_embed,η_time > η_core
```

新物理的輸入輸出嵌入可重新初始化，核心表示沿用，藉消融判斷知識是否可轉移。 [3](<https://arxiv.org/html/2405.19101v2>)

成立條件：哪些層重設依任務是否在預訓練方程中而變，不能統一凍結全部核心。

### 6. 在共同終點評估

```text
e=||u_pred−u_ref||/||u_ref||
```

按原文範數與時間點比較樣本效率，再檢查直接預測和自回歸長時間誤差。 [3](<https://arxiv.org/html/2405.19101v2>) [4](<https://github.com/camlab-ethz/poseidon>)

成立條件：參考解也有離散誤差；全域誤差小不保證局部激波正確。

## 證據與結果

作者以 6 個流體解算子、77,840 條軌跡預訓練；每軌跡 11 個快照形成 66 對，約 511 萬訓練配對。 [3](<https://arxiv.org/html/2405.19101v2>)

證據閱讀範圍：full-text
限制：這些配對並非獨立樣本；數值解的解析度和離散誤差仍是資料品質上限。

15 個下游任務含 9 個預訓練未見的方程／物理過程；原文跨任務摘要報告 Poseidon-L 以中位約 20 樣本達到 FNO 1024 樣本的誤差。 [3](<https://arxiv.org/html/2405.19101v2>)

證據閱讀範圍：full-text
限制：這是特定模型和任務的摘要；Table 1 的效率增益基準在時變 PDE 用 FNO 1024 樣本、定常 PDE 用 4096，應逐任務核對，不能把 20／1024 套用所有列。預訓練成本仍需計入。

## 方法

- 以 shifted-window 多尺度 scOT 及時間條件化 normalization 表示解算子。
- 利用 all2all 配對共同預訓練流體方程，按軌跡分割資料。
- 重設或保留輸入輸出嵌入，分組調整學習率，與 FNO、從頭訓練 scOT 等對照。

## 未解問題

- 在不共享流體形態的剛性反應或複雜幾何中，哪些預訓練表示仍可轉移？（編輯延伸提案）[3](<https://arxiv.org/html/2405.19101v2>)
- 把數值殘差、守恆與可信誤差估計加入評估後，原本的樣本效率排序是否保持？（編輯延伸提案）[3](<https://arxiv.org/html/2405.19101v2>)

## 重現研究設計：以作者權重重建一個下游算子樣本效率曲線

輸入：camlab-ethz/poseidon 原碼、Hugging Face 作者權重與 PDEgym 資料、原文下游切分及訓練超參數。

1. 固定 NeurIPS／arXiv v2、repo commit、模型 checkpoint 及資料雜湊。
2. 選原文一個新 PDE 任務，按軌跡核對訓練驗證測試切分與通道正規化。
3. 以原版 finetuning 設定執行多個樣本量，對照 FNO 與從頭訓練 scOT。
4. 在相同終點及範數重算誤差分布，另報直接與 rollout、守恆及算力成本。

基線：原文相同下游任務和 FNO 設定；不以未計預訓練成本的速度宣稱整體免費加速。

診斷：
- 軌跡洩漏、模型版本、正規化與樣本量。
- 長時間誤差、局部結構、守恆以及各基線的調參預算。

交付：
- 樣本效率曲線及逐任務誤差分布。
- 版本、權重、資料、算力與未能重現項目表。

計算資源：完整預訓練屬 GPU 叢集任務；選定 checkpoint 的小批推論與部分微調需按模型尺寸估算 GPU 記憶體，未保證 CPU 可重建全部結果。
範圍：以原始權重、資料及設定重現指定下游結果；不以新寫有限差分教具取代。
預期用途：預期產出可逐圖對照的數值與差異報告；本導讀尚未下載完整輸入、執行原始工作流程或重現原論文結果。

## 閱讀次序

- [2](<https://math.ethz.ch/sam/research/reports/.ethz_search.html?year=2024>) 確認 ETH SAM 官方報告與作者。
- [1](<https://papers.nips.cc/paper/2024/file/84e1b1ec17bb11c57234e96433022a9a-Paper-Conference.pdf>) 確認 NeurIPS 正式論文。
- [3](<https://arxiv.org/html/2405.19101v2>) 讀半群、all2all、finetuning 及計算資源附錄。
- [4](<https://github.com/camlab-ethz/poseidon>) 對齊作者原碼、權重與 PDEgym 下載。

## 參考文獻

[1] Maximilian Herde, Bogdan Raonić, Tobias Rohner, Roger Käppeli, Roberto Molinaro, Emmanuel de Bézenac, Siddhartha Mishra. Poseidon: Efficient Foundation Models for PDEs. 2024. peer-reviewed. https://papers.nips.cc/paper/2024/file/84e1b1ec17bb11c57234e96433022a9a-Paper-Conference.pdf
DOI: 未提供
查核範圍：已核對 NeurIPS 官方論文入口與題名；具體方法查讀 A 的 2024 v2，未逐頁比較兩檔。

[2] ETH Zurich, Seminar for Applied Mathematics. ETH SAM Research Reports 2024 — Report 2024-38. 2024. official. https://math.ethz.ch/sam/research/reports/.ethz_search.html?year=2024
DOI: 未提供
查核範圍：已讀官方報告名錄，核對七名作者、報告編號及 Poseidon 題名；報告 PDF 超過工具大小限制。

[3] Maximilian Herde, Bogdan Raonić, Tobias Rohner, Roger Käppeli, Roberto Molinaro, Emmanuel de Bézenac, Siddhartha Mishra. Poseidon: Efficient Foundation Models for PDEs. 2024. preprint. https://arxiv.org/html/2405.19101v2
DOI: 10.48550/arXiv.2405.19101
查核範圍：已讀作者隸屬、方法第 2 節與實驗資料／下游任務段落；未執行預訓練或逐一核對全部附錄表格。

[4] CAMLab, ETH Zurich. Poseidon author implementation, pretrained models and PDEgym data links. 頁面未標年份. author-deposited. https://github.com/camlab-ethz/poseidon
DOI: 未提供
查核範圍：已核對原文連結的官方作者 repo、模型與資料入口；未下載全部權重與訓練集。


---

## #23 Wuhan University (WHU)

限定化學感測團隊及土木力學合作，科研公共服務平台只記支持關係。

量測誤差與生物因果高度耦合，適合作為跨理學實驗證據訓練。

研究單位：
- [化學與分子科學學院](https://news.whu.edu.cn/info/1015/485297.htm)：柔性電化學、催化感測與細胞分子讀出。
- [土木建築工程學院](https://news.whu.edu.cn/info/1015/485297.htm)：原文合著的力學／有限元素分析；此處僅盤點與生物感測合作的研究切片。

限制：本輪只完成所列研究單位及一篇代表作的限定盤點；單位可能為母系所及其研究群，不能相加視為獨立機構。未覆蓋全校、全部研究成果、專利或完整合作網路。

下一輪追問：
- Source Data 的電流是否包含原始背景及完整時間窗？
- 有限元素模型能否取得幾何、網格、邊界與材料參數？

# 磁響應奈米網感測：把力學刺激與一氧化氮讀出分開校準

Magneto-Responsive Nanomesh Biosensing of Mechanically Evoked Nitric Oxide

學門：C04, C05, X03, L01
機構：Wuhan University (WHU)
關係：原文十位作者的隸屬均為武漢大學：化學與分子科學學院、土木建築工程學院及科研公共服務平台。金凱琪為第一作者、劉艷玲為通訊作者；校方新聞與原文相符，不涉及 Wuhan University of Technology。
機構 ni2026-023：原文十位作者的隸屬均為武漢大學：化學與分子科學學院、土木建築工程學院及科研公共服務平台。金凱琪為第一作者、劉艷玲為通訊作者；校方新聞與原文相符，不涉及 Wuhan University of Technology。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12405483/>) [2](<https://news.whu.edu.cn/info/1015/485297.htm>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

在電極同時變形與偵測時，如何證明暫態電流主要反映 NO 生成，而非有效面積、導電性或磁場直接造成的變動？

磁場驅動的柔性網膜同時承載細胞、施加形變和量測電流，研究難點是把機械動作造成的電化學假訊號與細胞真正釋放的分子分開。這篇工作結合磁性奈米纖維、導電聚合物與催化層，測試成骨前驅細胞的力學訊號轉導。

## 前沿意義

量測與刺激裝置整合後，兩者的誤差也會耦合。只有獨立的形變校準、無細胞電化學對照及生物路徑擾動同時成立，才有資格把訊號連結到 Piezo1／鈣離子／NOS。

## 先備理論

- 電催化、電流積分與傳質限制
- 磁性軟材料、連續介質力學及有限元素
- 細胞力學訊號轉導與因果對照設計

## 形式系統

```text
ε=(L_arc−L_chord)/L_chord；Q_NO=∫(I_cell−I_background)dt；n_detected=Q_NO/(zF)
```

- ε 是網膜幾何伸長估計；z 為反應電子數，F 為 Faraday 常數。
- n_detected 是電極偵測量，若收集效率未知不能直接稱為全部細胞釋放量。

假設：
- 電流背景包含機械擾動，且校準須在相同變形與介質下進行。
- 電量換算要求指定反應、法拉第效率和收集效率，不能默認皆為一。

把力、電與生物的量測鏈拆開，有助於辨認一個看似漂亮的即時曲線是否可定量。

## 核心理論推導

### 1. 材料結構限定驅動

```text
磁化 M(B) + 應力應變曲線 → 力學模型輸入
```

PU/Fe₃O₄ 網膜提供磁響應與柔性，量測材料參數後才能建立變形模型。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12405483/>)

成立條件：不能只用外加 B 就推定細胞受力，幾何和邊界同樣重要。

### 2. 用幾何與 FEA 交叉定量

```text
ε=(L_arc−L_chord)/L_chord
```

磁場下形狀近似圓弧，並以有限元素比較 100–450 mT 的位移與變形幅度。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12405483/>)

成立條件：圓弧是近似；局部應力場仍需模型和影像支持。

### 3. 先驗證電極自身穩定

```text
I_probe(ε,N_cycle)/I_probe(0)
```

以標準電化學探針測試變形及循環，將催化讀出穩定性和細胞訊號分開。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12405483/>)

成立條件：標準探針穩定不保證所有生物介質都無污染或傳質改變。

### 4. 定量分子訊號並扣背景

```text
I−I₀=kC_NO；Q=∫ΔI dt
```

在校準範圍建立靈敏度，再扣除機械擾動後積分；區分瞬時濃度估計與總偵測量。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12405483/>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/instance/12405483/bin/41467_2025_63623_MOESM9_ESM.xlsx>)

成立條件：線性濃度校準不直接給完整細胞釋放通量。

### 5. 用路徑擾動排除替代解釋

```text
形變 → Ca²⁺變化 → NOS／NO
```

比較無細胞、限制形變、L-NMMA、Yoda1、GsMTx4 和鈣離子條件，檢查每個環節。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12405483/>)

成立條件：藥理工具可能有非特異作用；細胞存活與接觸面積是必要對照。

## 證據與結果

網膜在 0–10% 形變及 200 次 10% 形變後，作者報告電化學探針氧化峰電流變化很小。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12405483/>)

證據閱讀範圍：full-text
限制：是特定測試條件的穩定性；不能外推為任意組織或長期植入都無漂移。

NO 校準範圍為 20 nM–2 μM，偵測極限報告 5 nM（S/N=3）；細胞刺激訊號受 NOS 及機械敏感通道相關處理影響。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12405483/>)

證據閱讀範圍：full-text
限制：體外校準偵測極限不等於體內實用極限；藥理抑制不是 Piezo1 唯一路徑的基因因果證明。

## 方法

- 以弦弧幾何與有限元素交叉校準磁場造成的網膜形變。
- 比較 FeTCP／sorbitol／PEDOT 組合的催化與拉伸穩定性。
- 使用無細胞、固定網膜、NOS 抑制與 Ca²⁺／通道擾動分離來源。

## 未解問題

- 若加入 Piezo1 基因擾動及回補，機械刺激對 NO 的效應能否仍被同一路徑解釋？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12405483/>)
- 組織蛋白吸附、慢性發炎與反覆形變會如何改變電極收集效率和校準斜率？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12405483/>)

## 重現研究設計：重建原文形變校準、NO 校準與細胞電流積分

輸入：PMC 提供的 Source Data XLSX（約 955 KB）、Supplementary Information、原始電流時間序列、FEA 幾何與材料參數。

1. 對照原圖和資料工作表，核對單位、重複數及誤差條定義。
2. 重算弦弧伸長並和作者 FEA／磁場資料比較。
3. 重擬 NO 校準及空白噪聲，核對 5 nM 的 S/N 判準。
4. 使用同一背景、積分窗與對照重算細胞訊號，再檢查收集效率和非特異擾動限制。

基線：原文圖 2 的形變曲線、圖 4 校準及圖 5–6 細胞對照；零細胞與限制形變為必要基線。

診斷：
- 校準線性範圍、空白方差、背景扣除及積分窗。
- 細胞數、存活、電極面積和形變局部不均勻性。

交付：
- 逐圖重算表與形變／濃度／電量單位檢核。
- 藥理對照效應及不能識別的因果環節。

計算資源：原表與曲線可用 CPU 分析；有限元素需相容求解器及完整輸入，原實驗需微製程、電化學與細胞平台。
範圍：先重現論文量測與統計鏈；不宣稱已重新製作感測器、完成細胞或動物實驗。
預期用途：預期產出可逐圖對照的數值與差異報告；本導讀尚未下載完整輸入、執行原始工作流程或重現原論文結果。

## 閱讀次序

- [2](<https://news.whu.edu.cn/info/1015/485297.htm>) 確認武漢大學三個單位和作者角色。
- [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12405483/>) 按材料、形變、電化學穩定和細胞對照順序讀。
- [3](<https://pmc.ncbi.nlm.nih.gov/articles/instance/12405483/bin/41467_2025_63623_MOESM9_ESM.xlsx>) 對齊原圖與工作表；資料可取得不等於分析已執行。

## 參考文獻

[1] Kai-Qi Jin, Tian-Cai Sun, Zi-Xing Zhou, Jing-Du Li, Yi Zhao, Wen-Ting Fan, Jing Yan, Guo-You Huang, Wei-Hua Huang, Yan-Ling Liu. A magneto-responsive nanomesh biosensor for simultaneous mechanical stimulation and electrochemical detection. 2025. peer-reviewed. https://pmc.ncbi.nlm.nih.gov/articles/PMC12405483/
DOI: 10.1038/s41467-025-63623-8
查核範圍：已讀 PMC 原文作者隸屬、材料製備、形變、電化學校準與細胞機制結果段落；未下載全部補充影片或重算資料。

[2] 武漢大學. 黄卫华/刘艳玲团队在柔性电化学生物传感方面取得新进展. 2025. official. https://news.whu.edu.cn/info/1015/485297.htm
DOI: 未提供
查核範圍：已讀官方報導，核對唯一署名大學、第一／通訊作者及土木團隊支持。

[3] Kai-Qi Jin, Yan-Ling Liu. Source Data for magneto-responsive nanomesh biosensor. 2025. author-deposited. https://pmc.ncbi.nlm.nih.gov/articles/instance/12405483/bin/41467_2025_63623_MOESM9_ESM.xlsx
DOI: 未提供
查核範圍：從原文 Source Data 連結核對檔名及約 955 KB 大小；工具直取回報 cache miss，未驗證檔案內容或重新分析。


---

## #24 Southern University of Science and Technology (SUSTech)

限定環境學院及其地球系統研究群；太乙超算僅記校內支援，不宣稱獨立研究成果盤點。

把季節反轉拆成守恆與反事實估計，適合建立氣候因果推論的可檢查方法。

研究單位：
- [環境科學與工程學院](https://osrp.sustech.edu.cn/news/1671.html)：曾振中團隊的陸氣耦合、遙測與地球系統模擬。
- [曾振中研究團隊](https://ese.sustech.edu.cn/wap/content/index/nid/63/id/3017.html?language=2)：學院內研究群；區域氣候模式、水汽來源追蹤及毀林回饋。

限制：本輪只完成所列研究單位及一篇代表作的限定盤點；單位可能為母系所及其研究群，不能相加視為獨立機構。未覆蓋全校、全部研究成果、專利或完整合作網路。

下一輪追問：
- 作者耦合的 WRF 修改及完整 namelist 是否能取得？
- 模式重跑與既有輸出重分析各自可重現哪些圖？

# 亞馬孫毀林與降水：局地與非局地水汽為何在乾濕季逆轉？

Seasonal Reversal of Amazon Deforestation–Precipitation Responses

學門：E03, X04, L04, X01
機構：Southern University of Science and Technology (SUSTech)
關係：原文及南科大科研部報導確認環境科學與工程學院覃穎祚為第一作者、曾振中為通訊作者，王大山為南科大合作者。Alan D. Ziegler、傅伯杰屬其他機構；太乙超算／計算平台是校內計算支援，不另算一家機構。
機構 ni2026-024：原文及南科大科研部報導確認環境科學與工程學院覃穎祚為第一作者、曾振中為通訊作者，王大山為南科大合作者。Alan D. Ziegler、傅伯杰屬其他機構；太乙超算／計算平台是校內計算支援，不另算一家機構。 [1](<https://www.nature.com/articles/s41586-024-08570-y>) [2](<https://osrp.sustech.edu.cn/news/1671.html>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

在相同外部氣候強迫下，如何區分蒸散減少造成的直接乾化與局地升溫誘發的外部水汽補償，並檢驗其季節及空間尺度依賴？

毀林同時改變蒸散發、地表熱量和中尺度環流，局部雨量增加與區域乾燥可以並存。研究使用帶水汽追蹤和次網格植被表示的區域模式，將降水拆成亞馬孫內部與外部水汽來源，並按季節與距離比較。

## 前沿意義

觀測的空間相關與模式的反事實差異回答不同問題。以在線水汽標記追蹤來源，可以把「毀林讓雨量增或減」拆成水量收支、環流重分配和季節背景的可測機制。

## 先備理論

- 陸氣耦合、蒸散及區域氣候動力學
- Eulerian 水汽示蹤與守恆預算
- 遙測資料、空間統計與多重檢定

## 形式系統

```text
P=P_tag+P_untag；r_recycle=P_tag/P；ΔP=P(S2020)−P(S2000)
```

- tag：亞馬孫區域蒸散來源水汽形成的降水；untag：其餘來源。
- S2000、S2020 為不同森林覆蓋情境，氣候強迫配對。

假設：
- 標記水汽與主模式同時演算並遵守相同物理轉換。
- 固定情境差異是指定模式內的反事實；不能直接視為所有未來毀林路徑的線性係數。

局部蒸散來源減少可以被外部水汽暫時補償；局部增加不等於整個流域水資源增加。

## 核心理論推導

### 1. 由遙測建立次網格情境

```text
地表通量 F_grid=Σ_k f_k F_k；Σ_k f_k=1
```

用森林覆蓋比例改變植被分塊，不把部分砍伐網格全數改成同一地表類型。 [1](<https://www.nature.com/articles/s41586-024-08570-y>)

成立條件：地表參數與分塊定義依 CLM-tiling，情境需相同網格。

### 2. 用配對模擬隔離覆蓋效應

```text
ΔX=X(S2020,forcing_y)−X(S2000,forcing_y)
```

相同年份與邊界強迫下相減，降低把不同氣候年誤認為森林效應的風險。 [1](<https://www.nature.com/articles/s41586-024-08570-y>)

成立條件：模式內因果對照仍受參數化與邊界條件制約。

### 3. 在線追蹤水汽來源

```text
∂ₜq_tag+∇·(u q_tag)=來源−匯
```

複製水分預報變數並同步處理輸送與相變，產生來源可分的降水。 [1](<https://www.nature.com/articles/s41586-024-08570-y>) [4](<https://github.com/wrf-model/WRF>)

成立條件：此式是守恆概念式，實作需包含各水物種及微物理過程。

### 4. 分解季節競爭

```text
ΔP=ΔP_tag+ΔP_untag
```

乾季看內部蒸散損失，濕季另看升溫與環流所帶來的外部水汽，對照 600–800 hPa 水汽變化。 [1](<https://www.nature.com/articles/s41586-024-08570-y>)

成立條件：不能僅從相關風向判定來源，需示蹤結果共同支持。

### 5. 按距離與觀測方法查核

```text
ΔP̄(r,season)=area-weighted mean of ΔP
```

在毀林網格與鄰近緩衝區比較，再用移動視窗觀測分析檢查方向和尺度差異。 [1](<https://www.nature.com/articles/s41586-024-08570-y>) [3](<https://doi.org/10.6084/m9.figshare.24911454.v4>)

成立條件：移動視窗偏重局地效應，與模式全量差分不是同一估計量；空間顯著性需校正。

## 證據與結果

作者報告濕季毀林區的非局地水汽補償可使局地降水增加，乾季則由蒸散減少造成的乾化主導。 [1](<https://www.nature.com/articles/s41586-024-08570-y>)

證據閱讀範圍：full-text
限制：已讀機制與方法段落；結果依模式、森林情境、季節與空間尺度，不能解讀為鼓勵毀林。

研究檢查不同氣候年份、森林覆蓋資料與擴大模式區域，並指出尚未包含乾旱反過來促進植被退化的完整回饋。 [1](<https://www.nature.com/articles/s41586-024-08570-y>)

證據閱讀範圍：full-text
限制：這些敏感度檢查不是跨所有模式的一致性證明，未來情境不可只作線性外推。

## 方法

- 將 WRF-ARW 4.3.3、在線水汽追蹤與 CLM-tiling 結合。
- 配對森林覆蓋情境，在乾濕季分解局地／非局地降水與垂直水汽、風場。
- 以距離緩衝區、遙測移動視窗及氣候年份敏感度交叉檢查。

## 未解問題

- 加入乾旱導致植被退化的雙向回饋後，季節反轉與區域乾化會如何改變？（來源提出）[1](<https://www.nature.com/articles/s41586-024-08570-y>)
- 更換區域模式、微物理與陸面方案後，局地／非局地水汽分解的符號是否仍一致？（來源提出）[1](<https://www.nature.com/articles/s41586-024-08570-y>)

## 重現研究設計：重建作者季節與距離尺度的降水分解圖

輸入：作者 figshare 24911454 v4 分析腳本；WRF 4.3.3 與 WVT／CLM-tiling 修改；GLAD 覆蓋、ERA5 強迫、GSOD 及衛星降水；原始模式輸出。

1. 固定作者腳本版本與情境、網格、邊界強迫、spin-up 定義。
2. 先從既有模式輸出重算 P_tag、P_untag 及水汽收支，避免先重跑所有年份。
3. 照原文季節與距離緩衝定義，重建差分、回歸和場顯著性結果。
4. 再以另一森林資料與擴大邊界情境檢查穩健性；完整 WRF 重跑另列成本。

基線：原文 S2000／S2020 成對輸出與相同氣候年；觀測移動視窗僅作不同估計量的比較。

診斷：
- 水汽收支閉合、單位、季節日數及面積權重。
- 邊界水汽、森林資料、空間自相關與多重檢定敏感度。

交付：
- 逐季節局地／非局地降水與距離曲線。
- 原碼版本、模式修改、輸入資料及方法差異表。

計算資源：既有輸出的選區分析可用多核心 CPU；2001–2022 多情境 WRF 重跑需要 HPC 與大量儲存，不能視為筆電小模型。
範圍：目標是原始模式與觀測分析鏈，尚未取得所有模式輸出或重跑；不以簡化水桶模型取代。
預期用途：預期產出可逐圖對照的數值與差異報告；本導讀尚未下載完整輸入、執行原始工作流程或重現原論文結果。

## 閱讀次序

- [2](<https://osrp.sustech.edu.cn/news/1671.html>) 確認環境學院與校內超算支援。
- [1](<https://www.nature.com/articles/s41586-024-08570-y>) 先讀來源示蹤及模式／觀測估計量差異。
- [3](<https://doi.org/10.6084/m9.figshare.24911454.v4>) 核對作者分析版本及實際可取得的輸出。
- [4](<https://github.com/wrf-model/WRF>) 區分上游 WRF 與作者修改，避免誤用最新版。

## 參考文獻

[1] Yingzuo Qin, Dashan Wang, Alan D. Ziegler, Bojie Fu, Zhenzhong Zeng. Impact of Amazonian deforestation on precipitation reverses between seasons. 2025. peer-reviewed. https://www.nature.com/articles/s41586-024-08570-y
DOI: 10.1038/s41586-024-08570-y
查核範圍：已讀期刊／PMC 索引的機制、WRF-WVT 與 CLM-tiling 方法、敏感度、討論及資料程式聲明；期刊直開轉登入、PMC 直開有驗證頁，未聲稱下載完整輸出。

[2] 南方科技大學科研部. Nature：南科大环境学院曾振中团队研究首次揭示亚马孙森林砍伐影响降水新机制. 2025. official. https://osrp.sustech.edu.cn/news/1671.html
DOI: 未提供
查核範圍：已讀官方正文，確認南科大第一單位、作者、環境學院與太乙超算支持。

[3] Yingzuo Qin. Analysis and figure scripts for Amazonian deforestation–precipitation study, version 4. 頁面未標年份. author-deposited. https://doi.org/10.6084/m9.figshare.24911454.v4
DOI: 10.6084/m9.figshare.24911454.v4
查核範圍：由原文 Code availability 核對 DOI 與版本；工具無法開啟 DOI 落地頁，未檢查檔案內容或授權。

[4] WRF development team. WRF official model repository. 頁面未標年份. author-deposited. https://github.com/wrf-model/WRF
DOI: 未提供
查核範圍：已核對官方上游 repo；原文使用 v4.3.3 及作者耦合修改，未確認標準版包含全部 WVT／CLM-tiling 改動。


---

## #25 University of California, Berkeley (UC Berkeley)

限定 EECS／統計交界的 prediction-powered inference 代表作；不回填作者後續轉任機構。

原文、作者程式與小型真實資料齊備，可把可信 AI 主張連到原表逐值比對。

研究單位：
- [Department of Electrical Engineering and Computer Sciences（EECS）](https://eecs.berkeley.edu/)：機器學習、演算法與科學推論；原文所列單位。
- [Department of Statistics](https://statistics.berkeley.edu/)：機率統計與跨領域推論；校方新聞確認 Jordan 的共同任職，非宣稱所有作者皆屬統計系。

限制：本輪只完成所列研究單位及一篇代表作的限定盤點；單位可能為母系所及其研究群，不能相加視為獨立機構。未覆蓋全校、全部研究成果、專利或完整合作網路。

下一輪追問：
- 歷史 Notebook 與現行版本的索引、權重與資料差異有哪些？
- 森林案例未完全吻合時，能否區分亂數變異與實作差異？

# Prediction-powered inference：用少量真實標籤修正大量 AI 預測

Prediction-Powered Inference with Empirical Bias Rectification

學門：M06, X02, X06, X04
機構：University of California, Berkeley (UC Berkeley)
關係：2023 原文作者 Anastasios N. Angelopoulos、Stephen Bates、Clara Fannjiang、Michael I. Jordan、Tijana Zrnic 均署名 UC Berkeley；Science 作者版列 EECS。校方新聞亦確認 Berkeley 團隊及 Jordan 的 EECS／統計共同任職。
機構 ni2026-025：2023 原文作者 Anastasios N. Angelopoulos、Stephen Bates、Clara Fannjiang、Michael I. Jordan、Tijana Zrnic 均署名 UC Berkeley；Science 作者版列 EECS。校方新聞亦確認 Berkeley 團隊及 Jordan 的 EECS／統計共同任職。 [1](<https://www.science.org/doi/10.1126/science.adi6000>) [2](<https://news.berkeley.edu/2023/11/09/how-to-use-ai-for-discovery-without-leading-science-astray/>) [3](<https://arxiv.org/html/2301.09633v4>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

在標籤昂貴而預測大量可得時，如何增加平均值或迴歸係數的推論精度，同時避免把模型預測當成真實觀測而得到過窄且偏移的區間？

AI 預測可以擴大樣本，也會把系統偏差帶進科學結論。PPI 用一批有真實標籤的樣本估計預測誤差，再校正大量未標註樣本的估計，讓不確定度同時包含模型輸出與偏差修正的抽樣波動。

## 前沿意義

模型準確度與科學推論有效性是不同要求。原版方法容許任意固定預測器，但保證依賴抽樣、資料分割和估計量的正則性；其價值是可審核的偏差修正，而非宣稱 AI 不會犯錯。

## 先備理論

- 中央極限定理、漸近推論與 M-estimation
- 半監督推論、控制變量與樣本切分
- 凸損失梯度、sandwich 變異數與區間覆蓋

## 形式系統

```text
θ̂_PP=mean_N f(X̃)−mean_n[f(X)−Y]；SE²=s²_(f−Y)/n+s²_f/N；CI=θ̂_PP±z_(1−α/2)SE
```

- n：有真標籤的校正樣本；N：未標籤樣本；f：預先固定的預測器。
- 此為原版 λ=1 的平均值估計與常態近似區間；不是後續自適應權重 PPI++。

假設：
- 兩批樣本具有相應的同分布、獨立抽樣條件，預測器訓練不洩漏校正標籤。
- 有限二階動差及適用的漸近條件；有限母體或分布移轉須採原文對應延伸，不能沿用獨立兩樣本 SE。

偏差項以真標籤校正；模型差也可維持漸近有效性，但不保證原版區間一定短於純標籤方法。

## 核心理論推導

### 1. 寫出無偏修正恆等式

```text
E[Y]=E[f(X)]−E[f(X)−Y]
```

同一母體下預測均值的偏差由標籤樣本殘差補回，無須假設 f 是正確模型。 [3](<https://arxiv.org/html/2301.09633v4>)

成立條件：兩個期望必須對同一目標分布，不能忽略標籤選取偏差。

### 2. 建立兩樣本估計

```text
θ̂_PP=N⁻¹Σf(X̃_i)−n⁻¹Σ(f(X_i)−Y_i)
```

大量廉價預測降低第一項變異，少量真標籤決定偏差修正精度。 [3](<https://arxiv.org/html/2301.09633v4>) [4](<https://github.com/aangelopoulos/ppi_py>)

成立條件：固定原版 λ=1；加入最佳化權重屬不同方法版本。

### 3. 合併不確定度

```text
Var(θ̂_PP)=Var(f)/N+Var(f−Y)/n
```

獨立樣本時交叉共變為零，再用經驗變異及常態分位數形成區間。 [3](<https://arxiv.org/html/2301.09633v4>)

成立條件：樣本重疊或錯誤索引會產生未計入的共變，須核對資料列對應。

### 4. 推廣到凸估計

```text
E[∇ℓ_θ(X,Y)]=E[∇ℓ_θ(X,f(X))]+E[∇ℓ_θ(X,Y)−∇ℓ_θ(X,f(X))]
```

將 rectifier 放在梯度而非直接替代目標值，反演包含零的集合以得到參數區間。 [3](<https://arxiv.org/html/2301.09633v4>)

成立條件：凸性、梯度與正則性條件須依平均值、分位數或迴歸各自確認。

### 5. 以實際覆蓋和成本評估

```text
coverage=mean(1{θ*∈CI})；width=upper−lower
```

在作者真實資料反覆切分，與純標籤和直接插補比較，避免只看區間變短。 [3](<https://arxiv.org/html/2301.09633v4>) [4](<https://github.com/aangelopoulos/ppi_py>)

成立條件：有限資料的母體真值與實際未知總體不同；Table 2 還需原檢定和重複規則。

## 證據與結果

原文 Algorithm 1 用預測均值減去經驗預測誤差，並把兩部分變異數合併形成區間。 [3](<https://arxiv.org/html/2301.09633v4>)

證據閱讀範圍：full-text
限制：常態近似是漸近保證；小樣本、強偏態或不正確切分可能影響實際覆蓋。

原文以蛋白體、星系、基因表達、森林與人口資料比較；Table 2 的森林案例報告 PPI 21 個標籤、傳統方法 35 個標籤達到指定發現判準。 [3](<https://arxiv.org/html/2301.09633v4>)

證據閱讀範圍：full-text
限制：是作者特定檢定、重複切分及版本結果，並非任意種子都得到同一最小 n；本導讀不把該數字當成本地已重現。

## 方法

- 將預測估計與標籤上的 rectifier 配對，分開估計兩部分不確定度。
- 把平均值推廣為凸損失梯度的零點／信賴集合，另處理迴歸結構。
- 以作者封裝的小型真實資料和固定版本程式，檢查區間寬度、涵蓋及原表發現門檻。

## 未解問題

- 真實標籤若只出現在容易量測的個體，何種取樣或重加權設計能恢復目標總體的推論？（編輯延伸提案）[3](<https://arxiv.org/html/2301.09633v4>)
- 自適應訓練或後續模型更新如何與校正集分離，並維持長期有效的區間？（編輯延伸提案）[3](<https://arxiv.org/html/2301.09633v4>)

## 重現研究設計：對齊 Science 版森林案例及 Table 2 原值

輸入：arXiv 2301.09633v4／Science 版、作者 ppi_py 歷史 commit、forest.npz、小型真值與預測陣列、原 Notebook 的 n 網格和發現判準。

1. 固定 2023 歷史版本而非最新預設，明確設定原版權重 1（歷史參數名可能為 lhat）。
2. 核對資料與亂數切分索引，保證已標註及未標註陣列對應同一置換且互斥。
3. 依原 Notebook 的假設、α、目標拒絕比例及重複次數重算原表；另記所有可追溯的版本差異。
4. 將觀察到的 n、區間寬度及涵蓋與 Table 2 的 21／35 比較；不吻合就保留差異，不改種子追逐成功。

基線：原 Table 2 森林 PPI n=21、classical n=35，並保留連續的拒絕比例曲線；數值容差須事先依重複抽樣定義。

診斷：
- 歷史 lhat／現行 lam 是否固定為 1，是否誤跑 PPI++。
- 隨機切分索引、未標籤集合、重複次數及拒絕門檻的版本差異。

交付：
- 作者程式、公開資料、固定版本與執行命令。
- 原值／重算值對照及未吻合原因，包含 Monte Carlo 不確定度。

計算資源：作者封裝資料適合 CPU 筆電；不需重新訓練森林遙測神經網路。時間與版本應以實際執行紀錄為準。
範圍：此導讀提供原研究的重現目標；專案若另有執行紀錄，是否重現以其逐項原值比對狀態為準，不由本導讀預告成功。
預期用途：原表的部分重算已另存 reports/ppi-reproduction.json：預定種子得到 PPI／classical 26／35，原表為 21／35，狀態 not-reproduced；本篇不將方法函式吻合或傳統基線吻合視為 PPI 原結果已重現。

## 部分原始結果重現

### Berkeley：真實森林資料的 PPI 校正估計與區間重跑，原表尚未完全一致

原始論文：Prediction-powered inference (https://doi.org/10.1126/science.adi6000)
驗收位置：arXiv:2301.09633v4 Table 2 row D、Section 3.4；作者 examples/forest.ipynb 的 power experiment
狀態：not-reproduced
方法：在1596筆公開真實Y/Yhat上，AST載入已閱讀的官方統計函式，以lhat=1計算校正均值與95% CI。先做10種n各100次獨立記錄的抽樣，再以另一固定種子產生100個共同排列、同一排列互斥前後段，照作者brentq流程求80%檢定力門檻。每個PPI區間與論文公式獨立實作核對；另外核對原PDF確定性真值及imputed baseline，後兩項不當作PPI結果通過依據。
範圍：已實際重跑原PPI校正估計與CI方法的真實資料實驗；通過數值公式一致性與資料/基線核對，但未精確重現原表的PPI標籤數，不列為已重現論文。

```json
{
  "target": {
    "locator": "arXiv:2301.09633v4 Table 2 row D、Section 3.4；作者 examples/forest.ipynb 的 power experiment",
    "description": "以原始 λ=1 PPI 校正均值／信賴區間，對 H0: deforestation≤0 取得80%經驗檢定力所需的標籤數；原表 PPI 21、classical 35。",
    "expected": {
      "PPI_sample_size": 21,
      "Classical_sample_size": 35
    },
    "tolerance": {
      "exactIntegerMatch": 0
    },
    "toleranceReason": "目標是特定已刊登整數結果，未以任意容差把新隨機切分的差異包成成功；原抽樣種子未保存，故方法運算正確也不等於原結果精確重現。"
  },
  "observed": {
    "datasetN": 1596,
    "deforestationEvents": 242,
    "finiteDataMean": 0.15162907268170425,
    "predictionMean": 0.15410409631808944,
    "imputed95PercentCI": [
      0.06513944558558496,
      0.0915021584244401
    ],
    "imputedBaselineDefinition": "classical_mean_ci(Yhat > 0.5, alpha=0.05); hard-label mean, not mean(Yhat)",
    "imputedHardLabelMean": 0.07832080200501253,
    "authorVectorFigureDiagnostics": {
      "truth": 0.15162907351924082,
      "imputedCI": [
        0.06513944647299255,
        0.09150215876141338
      ],
      "coordinatePrecisionAbsoluteTolerance": 1e-8,
      "scope": "僅核對作者圖的確定性真值／imputed baseline；不代表 PPI 校正區間已重現。"
    },
    "powerRootSampleSizes": {
      "PPI_lambda1": 26,
      "Classical": 35
    },
    "empiricalPowerAtOriginalPPIN21": 0.76,
    "empiricalPowerAtOriginalClassicalN35": 0.8,
    "maxAuthorFunctionVsOriginalEquationCIErr": 8.326672684688674e-17,
    "resamplingSummary": [
      {
        "method": "PPI_lambda1",
        "n": 50,
        "meanWidth": 0.16738779823721375,
        "empiricalCoverage": 0.94
      },
      {
        "method": "Classical",
        "n": 50,
        "meanWidth": 0.194779021714292,
        "empiricalCoverage": 0.93
      },
      {
        "method": "PPI_lambda1",
        "n": 100,
        "meanWidth": 0.11859169156443543,
        "empiricalCoverage": 0.94
      },
      {
        "method": "Classical",
        "n": 100,
        "meanWidth": 0.1373490345287229,
        "empiricalCoverage": 0.94
      },
      {
        "method": "PPI_lambda1",
        "n": 150,
        "meanWidth": 0.0969930573507235,
        "empiricalCoverage": 0.93
      },
      {
        "method": "Classical",
        "n": 150,
        "meanWidth": 0.11313354601297934,
        "empiricalCoverage": 0.93
      },
      {
        "method": "PPI_lambda1",
        "n": 200,
        "meanWidth": 0.08620121515262821,
        "empiricalCoverage": 0.96
      },
      {
        "method": "Classical",
        "n": 200,
        "meanWidth": 0.09787469737182324,
        "empiricalCoverage": 0.94
      },
      {
        "method": "PPI_lambda1",
        "n": 250,
        "meanWidth": 0.07838174150669902,
        "empiricalCoverage": 0.99
      },
      {
        "method": "Classical",
        "n": 250,
        "meanWidth": 0.08839269386755735,
        "empiricalCoverage": 0.97
      },
      {
        "method": "PPI_lambda1",
        "n": 300,
        "meanWidth": 0.07179565097048173,
        "empiricalCoverage": 0.96
      },
      {
        "method": "Classical",
        "n": 300,
        "meanWidth": 0.0809690128928392,
        "empiricalCoverage": 0.95
      },
      {
        "method": "PPI_lambda1",
        "n": 350,
        "meanWidth": 0.06753888057866543,
        "empiricalCoverage": 0.98
      },
      {
        "method": "Classical",
        "n": 350,
        "meanWidth": 0.07489395319766745,
        "empiricalCoverage": 0.95
      },
      {
        "method": "PPI_lambda1",
        "n": 400,
        "meanWidth": 0.06391762117340899,
        "empiricalCoverage": 0.98
      },
      {
        "method": "Classical",
        "n": 400,
        "meanWidth": 0.06999546188915468,
        "empiricalCoverage": 0.97
      },
      {
        "method": "PPI_lambda1",
        "n": 450,
        "meanWidth": 0.061201067220667114,
        "empiricalCoverage": 0.99
      },
      {
        "method": "Classical",
        "n": 450,
        "meanWidth": 0.06629764478629116,
        "empiricalCoverage": 0.97
      },
      {
        "method": "PPI_lambda1",
        "n": 500,
        "meanWidth": 0.05883892006291375,
        "empiricalCoverage": 1
      },
      {
        "method": "Classical",
        "n": 500,
        "meanWidth": 0.0629627639126539,
        "empiricalCoverage": 0.98
      }
    ],
    "parameters": {
      "alpha": 0.05,
      "trials": 100,
      "lambda": 1,
      "powerSeed": 20261123,
      "intervalSeed": 20261124,
      "unlabeledSelection": "same permutation complement",
      "brentqXtol": 1
    }
  },
  "checks": {
    "source_hashes_verified": true,
    "real_author_labels_and_predictions_not_synthetic": true,
    "labeled_and_unlabeled_are_disjoint": true,
    "original_lambda1_equations_match_author_function": true,
    "finite_data_mean_matches_author_vector_figure": true,
    "imputed_baseline_matches_author_vector_figure": true,
    "ppi_sample_size_matches_original_table2": false,
    "classical_sample_size_matches_original_table2": true,
    "original_random_split_state_available": false
  },
  "unresolvedComparisons": [
    {
      "expected": {
        "PPI_n": 21
      },
      "observed": {
        "PPI_n": 26
      },
      "status": "not-reproduced",
      "reason": "沒有原抽樣RNG state，公開Notebook本身保存22/32而非論文21/35；此快照又已採PPI++預設且舊未標註索引未套rand_idx。本次依原論文固定λ=1與互斥split，不能據此判定論文理論錯誤，也不能宣稱重現原表。"
    }
  ]
}
```

程式來源（author-implementation）：https://github.com/aangelopoulos/ppi_py
固定版本：18e80dc1a46474deb4076c0fcbe65f85733fd0f1
授權：MIT
2023-11-04 官方快照，執行未修改 ppi_mean_pointestimate/ppi_mean_ci/classical_mean_ci 函式。明確 lhat=1 固定原始 PPI，不使用預設 PPI++。使用論文互斥抽樣設計修正該快照 Notebook 的未標註索引問題；不是原Notebook逐格無修改重播。

本機執行程式：
- reproductions/ppi/scripts/reproduce_ppi_forest.py：94ea00f1a2e4abf32fc1f2bd344f9cb48fedadfd222064fd4b0522df3b2126b7
- reproductions/ppi/vendor/science/ppi_py/ppi.py：05878ad9e02cf00b984f2216908cf5dfb4d1599ed4b1e6378f33475a9dc3ab89
- reproductions/ppi/vendor/science/ppi_py/baselines.py：87b97d4c452a11592ff22b9de35b11e1d9953065c64df2a8ce9363942bf6f163

- 資料：https://drive.google.com/uc?export=download&id=1Vqi1wSmVnWh_2lLQuDwrhkGcipvoWBc0
  檔案：reproductions/ppi/data/forest.npz
  SHA-256：9708f3be14850a55d03f88dad235c87b4a3b6c6e8cb81173cc580de8f7386ade
- 資料：https://raw.githubusercontent.com/aangelopoulos/ppi_py/18e80dc1a46474deb4076c0fcbe65f85733fd0f1/examples/plots/forest.pdf
  檔案：reproductions/ppi/vendor/science/examples/plots/forest.pdf
  SHA-256：02957401da8fb5206506f4448459b36bbb04c36da508769cc881e0591e2e8d4f

重跑：
```sh
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 reproductions/ppi/scripts/reproduce_ppi_forest.py
```

執行：2026-11-23T00:42:56.935993+00:00

實際環境：
```json
{
  "python": "3.9.12",
  "system": "Darwin",
  "machine": "x86_64",
  "numpy": "1.26.1",
  "scipy": "1.11.3",
  "statsmodels": "0.13.2",
  "matplotlib": "3.5.1",
  "pypdf": "6.21.4",
  "device": "CPU",
  "networkDuringExecution": false
}
```

限制：新固定種子不是原作者種子。100次經驗檢定力有Monte Carlo誤差，brentq作用於離散非單調函數不保證全域最小n。未重訓森林模型、未重新蒐集衛星/實地標籤；覆蓋率是對此有限資料平均的再抽樣診斷，不能當作新母體覆蓋保證。
產物：reproductions/ppi/results/intervals.csv, reproductions/ppi/results/width-coverage-summary.csv, reproductions/ppi/results/power-curve.csv, reproductions/ppi/results/ppi-forest-attempt.png

## 閱讀次序

- [2](<https://news.berkeley.edu/2023/11/09/how-to-use-ai-for-discovery-without-leading-science-astray/>) 理解 Berkeley 團隊希望避免的科學偏差。
- [1](<https://www.science.org/doi/10.1126/science.adi6000>) 核對正式 Science 篇名、日期與 DOI。
- [3](<https://arxiv.org/html/2301.09633v4>) 讀 Algorithm 1、凸估計推導、Fig. 1／Table 2 及實驗細節。
- [4](<https://github.com/aangelopoulos/ppi_py>) 固定原版程式與資料，區別後續 PPI++ 預設。

## 參考文獻

[1] Anastasios N. Angelopoulos, Stephen Bates, Clara Fannjiang, Michael I. Jordan, Tijana Zrnic. Prediction-powered inference. 2023. peer-reviewed. https://www.science.org/doi/10.1126/science.adi6000
DOI: 10.1126/science.adi6000
查核範圍：已核對 Science／PubMed 出版資訊及原文作者版首頁隸屬；方法以 A 的 2023-11-09 v4 查讀，未宣稱 Science 網頁完整可讀。

[2] Kara Manke. How to use AI for discovery — without leading science astray. 2023. official. https://news.berkeley.edu/2023/11/09/how-to-use-ai-for-discovery-without-leading-science-astray/
DOI: 未提供
查核範圍：已讀 Berkeley 官方新聞與 Jordan EECS／統計共同任職。

[3] Anastasios N. Angelopoulos, Stephen Bates, Clara Fannjiang, Michael I. Jordan, Tijana Zrnic. Prediction-Powered Inference. 2023. preprint. https://arxiv.org/html/2301.09633v4
DOI: 10.48550/arXiv.2301.09633
查核範圍：已讀 v4 Algorithm 1、均值／凸估計架構及 Table 2；未把較早 v2 的圖號與案例直接混用。

[4] Anastasios N. Angelopoulos, PPI contributors. ppi_py: prediction-powered inference author code and datasets. 頁面未標年份. author-deposited. https://github.com/aangelopoulos/ppi_py
DOI: 未提供
查核範圍：由原文 v4 code 連結核對作者 repo、資料載入與 notebook 入口；目前版本含後續方法，重現需固定歷史 commit 及原版權重。
