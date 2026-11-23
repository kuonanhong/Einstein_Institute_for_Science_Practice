# 全球前沿精選：G01

2024–2026 代表成果；博士研究導讀與公開材料。新增選題尚未執行原始結果重現。

# Evo 基因體模型：長序列似然何時能支持功能推論？

Evo: genomic likelihood, context and out-of-distribution functional inference

學門：X02, L02, L03
機構：Stanford University
關係：2024 原文 Brian L. Hie 列 Stanford Chemical Engineering／Stanford Data Science 與 Arc，Eric Nguyen 等列 Stanford Bioengineering；Patrick D. Hsu 列 Arc 與 UC Berkeley。此題以 Stanford 為主要入口，Arc 是獨立合作機構，並非 Stanford 院內單位。
機構 ni2026-021：2024 原文 Brian L. Hie 列 Stanford Chemical Engineering／Stanford Data Science 與 Arc，Eric Nguyen 等列 Stanford Bioengineering；Patrick D. Hsu 列 Arc 與 UC Berkeley。此題以 Stanford 為主要入口，Arc 是獨立合作機構，並非 Stanford 院內單位。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [2](<https://engineering.stanford.edu/news/welcome-evo-generative-ai-genome>)
機構 ni2026-025：2024 原文共同通訊作者 Patrick D. Hsu 署名 UC Berkeley Department of Bioengineering 及 Arc Institute；是實際作者隸屬，不是推薦機構。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [3](<https://arcinstitute.org/news/evo-science>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

固定測試物種與基因家族後，變異前後的條件對數似然差是否仍能預測功能，以及增加側翼序列是否提升跨資料集可遷移性？

Evo 把 DNA 當作單核苷酸序列，將蛋白編碼區、調控區與基因組脈絡放入同一自回歸分布。本導讀聚焦原版 Evo 1 的功能評分：模型學到的序列常見性何時與實驗適存度一致，長上下文提供的增益又如何與物種相似性、資料重疊及序列長度分離。生成序列具有合理組織，與已驗證整個基因體可存活，是不同命題。

## 前沿意義

原版研究跨 DNA、RNA 與蛋白編碼序列共用一個模型，挑戰單一任務訓練的邊界。博士級問題在於可識別的評估：高似然可能來自背景組成、同源性或資料頻率，而非因果功能；需要把分布估計、條件脈絡與實驗標籤分開驗證。

## 先備理論

- 自回歸似然、交叉熵與訊息論
- 深度序列模型、長卷積與注意力
- 基因體同源性、變異效應與實驗適存度
- 分層驗證與排序統計

## 形式系統

```text
log pθ(x₁:L)=Σₜ log pθ(xₜ|x<ₜ)；Δℓ=ℓ(xmut,c)−ℓ(xwt,c)
```

- c 是固定側翼脈絡；wt 與 mut 比較須採同一計分區間、方向及 token 定義。
- ℓ 可為總和或每 token 平均；兩者在長度改變時不是同一估計量。

假設：
- 模型權重與 tokenizer 版本固定，評分時使用因果遮罩。
- 序列似然差是模型分數，未假設它等於實驗選擇係數或疾病風險。

將功能問題轉成可檢驗的排序關聯；高相關並不單獨辨認調控機制。

## 核心理論推導

### 1. 從核苷酸建立因果分解

```text
pθ(x)=Πₜpθ(xₜ|x<ₜ)；LCE=−Edata Σₜlog pθ(xₜ|x<ₜ)
```

以觀測序列最大似然學習共現規律；模型不直接接受每個生物功能的監督標籤。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [4](<https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56>)

成立條件：訓練序列清理、去重、方向與界線 token 按原文；不能將一個隨機切片視為獨立物種。

### 2. 保留長脈絡的運算結構

```text
h′=Hyena(h) 或 Attention(h)；context=8,192→131,072 tokens
```

StripedHyena 交替使用長卷積與注意力，讓單核苷酸解析度的長序列訓練可行；此處只給結構，不虛構核函數或所有層數。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [4](<https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56>)

成立條件：長度數字描述兩階段原版 checkpoint；當前 repo 的 Evo 1.5／Evo 2 不可替代此版本。

### 3. 對齊下一 token 的機率

```text
logπₜ,k=zₜ,k−logΣⱼexp(zₜ,j)；ℓ=Σₜlogπₜ,xₜ₊₁
```

作者 scoring.py 先去掉最後一個預測，再去掉輸入 BOS，避免把當前 token 當作自身預測；padding 不進有效長度。 [4](<https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56>)

成立條件：BOS／EOS 使用作者 tokenizer 的 eod_id；logits 與 token 必須有一致的 batch、位置及詞彙軸。

### 4. 把突變轉成配對分數

```text
Δℓ=log pθ(xmut,c)−log pθ(xwt,c)
```

同一脈絡的配對差可減少共同背景影響；它仍包含局部突變改變後續條件機率的效應，而非單一位點的獨立能量。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [4](<https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56>)

成立條件：單點替換須等長；插入／刪除需預先決定總和或長度正規化，不能混比較。

### 5. 用外部實驗評估排序

```text
ρS=corr(rank score,rank measured fitness)；AUROC=P(sessential>snonessential)+½P(tie)
```

原文分別用連續適存度相關與必需基因分類評估；若以負 Δℓ 作 essential 分數，須在計算前固定方向。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>)

成立條件：資料以研究／物種分層；ties 用一致規則，相關不等於已校準因果效應。

### 6. 把脈絡消融與物種外推拆開

```text
Δmetric=metric(flanking context)−metric(gene only)
```

對同一測試基因比較固定脈絡長度，另在相似性受控分組中估計增益，避免把更長輸入和更容易的測試集同時改變。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [3](<https://arcinstitute.org/news/evo-science>)

成立條件：這是依原文脈絡消融整理的分析設計；家族隔離重抽樣是本導讀的延伸驗證，尚未執行。

## 證據與結果

原版 Evo 使用約 70 億參數，在原核／噬菌體序列上訓練，提供 8k 與 131k 脈絡模型；作者公開 scoring 程式與 checkpoint 入口。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [4](<https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56>) [2](<https://engineering.stanford.edu/news/welcome-evo-generative-ai-genome>)

證據閱讀範圍：full-text
限制：本輪只保存 2024 commit 的程式小檔，未下載模型權重或執行原論文 benchmark。

原文必需基因分析中，66k 脈絡分數在 58 組資料的 49 組與必需性顯著相關；gene-only 到 8k 有明顯改善，而 8k 到 66k 的平均改善較有限。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>)

證據閱讀範圍：full-text
限制：此為論文 Fig. 5 與對應段落；多重比較採作者校正，不能擴張成所有物種或所有長序列任務都改善。

作者展示跨分子功能評分及帶合理基因組組織的長序列生成。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [3](<https://arcinstitute.org/news/evo-science>)

證據閱讀範圍：full-text
限制：合理序列結構不是整個生成基因體的存活實驗；此導讀不把後續 Evo 版本的結果歸給 2024 Evo 1。

## 方法

- 核對固定 checkpoint、tokenizer、BOS 及 padding 的計分對齊。
- 依物種／基因家族分層估計功能分數與外部標籤關聯。
- 重做原文脈絡消融，並將新增洩漏診斷與原結果對照分開。

## 未解問題

- 在嚴格排除近緣物種和同源基因後，長脈絡增益保留多少？（編輯延伸提案）[1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [3](<https://arcinstitute.org/news/evo-science>)
- 背景 GC、基因長度與局部組織是否能解釋似然分數的一部分，哪些反事實配對能區分它們？（編輯延伸提案）[1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [4](<https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56>)

## 重現研究設計：固定原版 scoring 後重建一個公開功能評分切片

輸入：已保存 Apache-2.0 的 2024 scoring.py、README 與 LICENSE；後續仍需對應原版模型、作者 benchmark 標籤及合法取得的測試序列。

1. 固定 15bb34bf85cf84539b9cf60097a7cdc2646eec56 程式與原版 checkpoint revision，核對 README 所述 projection 修正。
2. 先用無生物序列的小型 logits 檢查 BOS 位移、log-softmax 及 padding 排除；此為函式診斷。
3. 從原文已公開評分任務選一個資料切片，核對同源性與標籤定義。
4. 在相同測試集上比較 gene-only 與原文脈絡長度。
5. 重算原文指標與研究層級信賴區間，另報新增隔離分割。

基線：原論文相同任務與相同版本的序列似然評分；簡單組成／同源性基線另行記錄。

診斷：
- BOS 位移、長度與分數方向。
- 測試重疊、同源性、脈絡截斷及跨研究穩定性。

交付：
- 原設定的逐樣本分數、指標與版本清單。
- 未重現項目及獨立延伸測試的差異表。

計算資源：完整 Evo 推論需相容 GPU 與記憶體；本次只執行 CPU logits 小函式檢查，不等於模型推論。
範圍：已取得作者程式，未執行原論文生物功能指標；無生成生物序列或實驗操作。
預期用途：後續才可逐圖報告原始結果差異；目前狀態維持研究導讀。

## 本機來源材料

材料清單：sources/global-frontier/G01-001/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://engineering.stanford.edu/news/welcome-evo-generative-ai-genome>) 辨明研究團隊與機構。
- [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) 讀似然、必需性任務及脈絡消融。
- [4](<https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56>) 核對 token 對齊與原版修正。

## 參考文獻

[1] Eric Nguyen, Michael Poli, Matthew G. Durrant, Patrick D. Hsu, Brian L. Hie. Sequence modeling and design from molecular to genome scale with Evo. 2024. peer-reviewed. https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf
DOI: 10.1126/science.ado9336
查核範圍：透過學術實驗室所載作者稿，讀作者隸屬、Fig. 5、似然評分及方法相關段落；作者名單節錄。未在本專案保存論文全文。

[2] Stanford University School of Engineering. Welcome Evo, generative AI for the genome. 2024. official. https://engineering.stanford.edu/news/welcome-evo-generative-ai-genome
DOI: 未提供
查核範圍：閱讀 Stanford 官方研究報導，核對 Hie 的 Stanford 任職及 Arc／Berkeley 合作。

[3] Arc Institute. Evo: Creating Generative AI for Genomes. 2024. official. https://arcinstitute.org/news/evo-science
DOI: 未提供
查核範圍：閱讀共同研究機構官方說明，核對 Hie／Hsu 的 Stanford／Berkeley 雙重隸屬；不把 Arc 併入任一大學。

[4] Team Evo. Evo original scoring implementation and release documentation. 2024. author-repository. https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56
DOI: 未提供
查核範圍：讀固定 2024-11-15 commit 的 scoring.py、README 與完整 Apache-2.0 授權；已保存三檔並建立 SHA256。

[5] Eric Nguyen, Michael Poli. Learning from DNA: a grand challenge in biology. 2024. official. https://hazyresearch.stanford.edu/blog/2024-03-14-evo
DOI: 未提供
查核範圍：作者於 Stanford Hazy Research 的研究說明；用於架構與研究脈絡，不以早期預印本說明覆蓋期刊結果。


---

# COF-999 直接空氣捕碳：從胺位點熱力學到可用循環容量

COF-999: adsorption thermodynamics, working capacity and direct air capture

學門：C05, C03, C04
機構：University of California, Berkeley (UC Berkeley)
關係：2024 原文及更正列 Zihui Zhou、Tianqiong Ma、Omar M. Yaghi 等於 UC Berkeley Chemistry／Kavli／Bakar；Joachim Sauer 屬 Humboldt、Laura Gagliardi 屬 Chicago。此為 Berkeley 主導材料實驗與跨機構計算合作，未把共同研究者歸為 Berkeley。
機構 ni2026-025：2024 原文及更正列 Zihui Zhou、Tianqiong Ma、Omar M. Yaghi 等於 UC Berkeley Chemistry／Kavli／Bakar；Joachim Sauer 屬 Humboldt、Laura Gagliardi 屬 Chicago。此為 Berkeley 主導材料實驗與跨機構計算合作，未把共同研究者歸為 Berkeley。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

水分提高吸附容量的機制，如何與孔道可及性、反應物種及傳質限制分離，且在計入水脫附熱後是否仍提升系統效益？

COF-999 以穩定骨架中的聚胺位點吸附低分壓二氧化碳，研究同時處理孔道、濕度和再生。導讀從物料衡算與吸附構型能量出發，檢查室內容量如何轉換成開放空氣下的循環工作容量；材料性能不能直接等同設備能耗或淨碳移除量。

## 前沿意義

低濃度氣體分離要求位點同時兼具親和力、可逆性及可及性。以有序骨架固定聚胺提供可控制的材料平台，但真正放大仍受氧化、污染、流阻、熱管理及多次循環限制，必須把每個尺度的證據接起來。

## 先備理論

- 吸附熱力學、化學勢與反應平衡
- 多孔材料表徵、固態 NMR 與繞射
- 固定床突破曲線與非穩態物料衡算
- 週期邊界 DFT 與能量參考態

## 形式系統

```text
q=(1/ms)∫(Ḟin yin−Ḟout yout)dt−qblank；qwork=qads−qregen
```

- Ḟ 為總莫耳流率，y 是 CO₂ 莫耳分率，ms 為乾燥吸附劑質量。
- q 單位 mol/g；要轉 mmol/g 必須乘 1000。qblank 為同單位的空白／死體積修正。

假設：
- 進出口流率及濕／乾基準一致，積分包含突破尾端。
- 工作容量需用實際吸附和再生條件，不能以最大平衡容量替代。

容量、速率、循環保持率與熱耗是不同可量測量，需各自對照原始條件。

## 核心理論推導

### 1. 把 ppm 轉成化學驅動

```text
pCO₂=yCO₂P；μCO₂=μ°+RT ln(pCO₂/p°)
```

400 ppm 對應莫耳分率 4×10⁻⁴；極低分壓使弱物理吸附不足，驅動設計較強而可逆的胺化學作用。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>)

成立條件：稀薄近理想氣體；ln 的比值無量綱，P 與標準壓力使用相同單位。

### 2. 分清反應候選與實證

```text
2RNH₂+CO₂ ⇌ RNHCOO⁻+RNH₃⁺
```

胺位點可形成不同吸附物種；濕度可能改變質子轉移及局部氫鍵，需以光譜與構型計算共同限制，而非由容量增加唯一判定。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [3](<https://zenodo.org/records/13382234>)

成立條件：此反應是乾態銨基氨基甲酸鹽候選的化學計量示意；不聲稱所有位點或濕態僅有此物種。

### 3. 建立一致的 DFT 能量參考

```text
ΔE=Eads−Eempty,same-conf−nCO₂ECO₂−nH₂OEH₂O
```

作者以相近聚胺構形的空骨架作參考，扣除氣體電子能量；比較構型時須保留分子數與基準一致。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [3](<https://zenodo.org/records/13382234>)

成立條件：ΔE 是電子吸附能，不等於有限溫壓自由能、反應障壁或整廠再生熱。

### 4. 用突破曲線核對動態容量

```text
q=(1/ms)∫(Ḟin yin−Ḟout yout)dt−qblank
```

流入與流出差的積分給床內淨吸附莫耳數；空白校正排除管線儲氣，水分造成流率變動時不可固定出口流量。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>)

成立條件：積分起迄、流量校準、床質量及濕度均記錄；此為原實驗的物料衡算整理，尚未重算原曲線。

### 5. 把吸附量換成週期工作量

```text
qwork=q(Tads,pads,RHads)−q(Treg,preg,RHreg)
```

60 °C 是研究所示再生條件的一部分；只有再生後殘留量也可控，吸附容量才形成可重複捕獲。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>)

成立條件：需固定吹掃流、時間及 CO₂ 分壓；100 次循環不能直接外推多年壽命。

### 6. 建立系統量綱與碳收支

```text
Ecycle=Qsensible+Qdesorb,CO₂+Qdesorb,H₂O+Waux；enet=Ecycle/(ms qwork)
```

熱耗須按每 mol 或每 kg 捕獲 CO₂ 正規化；新增水容量可能同時增加再生負擔。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>)

成立條件：此步是本導讀的工程延伸帳務，不是原文已量得的完整裝置能耗；淨移除還要扣能源與材料生命週期排放。

## 證據與結果

原文報告 400 ppm CO₂ 下乾燥容量 0.96 mmol/g、50% 相對濕度容量 2.05 mmol/g。 [1](<https://www.nature.com/articles/s41586-024-08080-x>)

證據閱讀範圍：abstract
限制：是指定測試條件與材料基準的容量，不是每小時通量，也不能當作所有天候的工作容量。

研究報告超過 100 次開放空氣吸附—脫附循環後保留性能，並展示 60 °C 再生。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>)

證據閱讀範圍：abstract
限制：未由此證明商業設備的總熱耗、污染物耐受或多年耐久；原圖和補充資料需採更正後版本。

2024-12-04 作者更正替換補充 SEM 圖及修正補充圖軸單位；此前主圖 3c 軸刻度亦已修正。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [4](<https://www.nature.com/articles/s41586-024-08464-z>)

證據閱讀範圍：full-text
限制：更正必須列入版本控制；不能用舊圖刻度數位化後宣稱原結果不符。

## 方法

- 交叉閱讀固態光譜、吸附等溫線與原始構型，分離物種假說。
- 按流量、濕度、床質量與死體積重建動態物料衡算。
- 將吸附容量、再生殘留量及循環衰退分開分析，保留更正紀錄。

## 未解問題

- 若控制骨架孔結構與胺負載，濕度效應可否由物種比例和傳質模型同時解釋？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-024-08080-x>) [3](<https://zenodo.org/records/13382234>)
- 在真實污染與水分循環下，容量保持率和再生熱之間的最佳操作點是否移動？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-024-08080-x>) [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>)

## 重現研究設計：從作者 DFT 構型與更正後圖表建立材料證據鏈

輸入：Zenodo 13382234 v1 的 DFT_optimized_structures.zip（CC BY 4.0，已下載）；實驗 Source Data 與更正後補充資料仍須逐檔核實。

1. 固定論文、更正及 Zenodo 版本，核對全部構型名稱、分子數與單位。
2. 讀作者結構檔，分開空骨架、乾態與含水吸附模型。
3. 按相同電子結構方法和參考構型才可重算 ΔE；不能只從座標得出能量。
4. 取得合法的原始突破表格後，依進出口物料衡算及空白校正重算容量。
5. 將乾濕條件、再生殘留量與循環序號分開對照原圖。

基線：作者對應構型的電子吸附能及相同條件實驗容量；不能跨不同氣體基準混算。

診斷：
- 檔案單位、構型計量、能量基準與更正版圖軸。
- 流量積分、死體積、濕乾基準及工作容量。

交付：
- 構型—光譜—吸附條件的逐項來源表。
- 原圖重算差異與尚缺輸入清單。

計算資源：結構檔檢查可 CPU；週期 DFT 重算需要相同程式、泛函、色散及收斂設定，本輪未執行。
範圍：已取得作者計算結構資料，尚未重現 DFT 能量、合成實驗或捕碳循環。
預期用途：完成資料與設定對齊後才可報告指定數值是否重現；下載本身不算原始結果通過。

## 本機來源材料

材料清單：sources/global-frontier/G01-002/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>) 辨明材料工作與機構分工。
- [1](<https://www.nature.com/articles/s41586-024-08080-x>) 先分離容量、濕度及再生條件。
- [4](<https://www.nature.com/articles/s41586-024-08464-z>) 套用更正後影像與單位。
- [3](<https://zenodo.org/records/13382234>) 核對計算構型及再散布授權。

## 參考文獻

[1] Zihui Zhou, Tianqiong Ma, Heyang Zhang, Saumil Chheda, Joachim Sauer, Omar M. Yaghi. Carbon dioxide capture from open air using covalent organic frameworks. 2024. peer-reviewed. https://www.nature.com/articles/s41586-024-08080-x
DOI: 10.1038/s41586-024-08080-x
查核範圍：期刊直開受限；已由期刊可檢索內文核對摘要、作者隸屬、資料聲明、DFT 參考能與更正紀錄，未聲稱讀完全部補充資訊；作者節錄。

[2] Robert Sanders, University of California, Berkeley. Capturing carbon from the air just got easier. 2024. official. https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier
DOI: 未提供
查核範圍：閱讀 UC 官方轉載的 Berkeley 原始研究報導，核對 Zhou／Yaghi 研究團隊與材料操作限制。

[3] Zihui Zhou, Tianqiong Ma, Saumil Chheda, Joachim Sauer, Omar M. Yaghi. Computational results for the publication Carbon dioxide capture from open air using covalent organic frameworks. 2024. author-repository. https://zenodo.org/records/13382234
DOI: 10.5281/zenodo.13382234
查核範圍：核對作者存放的 v1、檔案大小、CC BY 4.0 API metadata 與 MD5；下載優化結構壓縮檔，作者名單節錄。

[4] Zihui Zhou, Tianqiong Ma, Omar M. Yaghi. Author Correction: Carbon dioxide capture from open air using covalent organic frameworks. 2024. peer-reviewed. https://www.nature.com/articles/s41586-024-08464-z
DOI: 10.1038/s41586-024-08464-z
查核範圍：閱讀期刊更正全文：補充 SEM 影像及軸單位，並核對 Berkeley／Chicago／Humboldt 歷史署名；名單節錄。


---

# 原子集合圖態：從鄰接矩陣到可驗證的空間糾纏

Atomic-ensemble graph states: adjacency eigenmodes, nullifiers and steering

學門：P03, P05, X06
機構：Stanford University
關係：2024 期刊原文四名作者均列 Stanford Department of Physics；Philipp Kunkel 與 Monika Schleier-Smith 另列 SLAC。此處按期刊版本署名，未以早期預印本把所有作者均回填為 SLAC。
機構 ni2026-021：2024 期刊原文四名作者均列 Stanford Department of Physics；Philipp Kunkel 與 Monika Schleier-Smith 另列 SLAC。此處按期刊版本署名，未以早期預印本把所有作者均回填為 SLAC。 [1](<https://www.nature.com/articles/s41567-024-02407-1>) [2](<https://sites.google.com/stanford.edu/sslab/research/publications>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

有限壓縮、原子數與耦合不均時，如何把目標圖的理想 nullifier 條件轉成不被讀出校正誤導的實驗糾纏見證？

本研究的節點是原子集合的連續變量模態，邊描述其量子關聯。腔內光子介導全域作用搭配局部自旋旋轉，使同一裝置能改變被壓縮的集體模態。導讀從鄰接矩陣的譜分解推到 nullifier 共變異數，再分別檢驗非完全可分性與 EPR steering；這些不是已執行通用量子計算的宣稱。

## 前沿意義

全域交互作用通常產生對稱集體態，本工作利用局部控制重新編程多模態關聯。可擴展的關鍵不只增加原子數，而是模態選擇性、雜訊傳播及見證的可辨識性；大圖的有限壓縮成本仍不能由四模態示範直接推斷。

## 先備理論

- 集體自旋與連續變量近似
- Gaussian 共變異數矩陣與辛變換
- 量子糾纏見證及 EPR steering
- 光腔介導交互作用與讀出校正

## 形式系統

```text
n=p−Ax；Cov(n)=(−A,I) Γ (−A,I)ᵀ；[xᵢ,pⱼ]≈2iδᵢⱼ
```

- 原文 x=Fˣ/√(CN)、p=Qʸᶻ/√(CN)；C 由交換子期望定義為對比度，理想初始投影雜訊基準為 Var(x)=Var(p)=1。
- A 是實對稱鄰接矩陣，Γ 為依 (x₁…xM,p₁…pM) 排序的對稱共變異數矩陣。

假設：
- 正則對易近似限於原文的弱激發集體自旋區域；顯著 depletion 時要回到自旋交換子。
- 讀出雜訊校正及原子數正規化需獨立校準。

理想圖態令所有 nullifier 方差趨零；實驗只達有限方差，須與適用的可分態界比較。

## 核心理論推導

### 1. 固定集體正交量的歸一化

```text
Var(xᵢ)Var(pᵢ)≥1；Γab=⟨{Δra,Δrb}⟩/2
```

先按量得對比度 C 與原子數 N 正規化集體自旋，讓不確定性乘積下界為 1；若改採 [q,p]=i，所有門檻要一致轉換。 [1](<https://www.nature.com/articles/s41567-024-02407-1>) [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>)

成立條件：弱激發近似與相同原子數正規化；不能混用光學慣例的真空方差 1/2。

### 2. 以譜分解選定可壓縮模態

```text
A=OᵀΛO；x̃=Ox；p̃=Op
```

以正交矩陣的列作模態向量，保留正則交換關係；目標 n 在模態基底化成 p̃−Λx̃。 [1](<https://www.nature.com/articles/s41567-024-02407-1>) [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>)

成立條件：O 為實正交矩陣；明確選列向量慣例以避免原文 V 記號方向混淆。

### 3. 由特徵值決定壓縮方向

```text
qφ=x̃ cosφ−p̃ sinφ=−sinφ(p̃−cotφ x̃)；λ=cotφ；φ=arccotλ
```

原文讀出正交量直接以 φ 定義；其與 nullifier 成比例時，反壓縮軸沿 p̃=λx̃。單位權重四邊形的 λ=(2,0,0,−2)，對應約 27°、90°、90°、153°。 [1](<https://www.nature.com/articles/s41567-024-02407-1>)

成立條件：φ 採原文 qφ 的 spinor-phase／正交量慣例，不另加倍或減半；λ=0 時 φ=90°，arccot 分支取 (0,π)。

### 4. 把模態壓縮帶回觀測協方差

```text
Γn=BΓBᵀ，B=(−A,I)
```

此線性傳播保留節點間相關；忽略非對角協方差會把實際 nullifier 噪聲錯估。 [1](<https://www.nature.com/articles/s41567-024-02407-1>) [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>)

成立條件：Γ 必須來自相容的正交量與校準，對稱化後檢查半正定及不確定性條件。

### 5. 推導方形圖的非完全可分界

```text
vᵢ=Var(nᵢ)/3；V=Σᵢvᵢ/4≥2√2/3
```

對乘積態，節點間協方差消失；每個節點貢獻 Var(pᵢ)+2Var(xᵢ)≥2√2，再以方差對混合的凹性延伸到完全可分態。 [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>)

成立條件：A 是單位權重四邊形、每點度數 2；V 低於此界排除完全可分，不自動等於真正四方糾纏或容錯門檻。

### 6. 把雙向 steering 與圖態見證分開

```text
g*=ΓRR⁻¹ΓRL；Vinfer=ΓLL−ΓLRΓRR⁻¹ΓRL；Vx,infer Vp,infer<1
```

最佳線性推論是 Schur complement；左右兩方向各自估計，乘積低於局部不確定界才支持相應方向的 steering。 [1](<https://www.nature.com/articles/s41567-024-02407-1>) [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>)

成立條件：ΓRR 可逆且矩陣維度對應同一被推論正交量；有限樣本權重與讀出光子噪聲須連同誤差傳播。

## 證據與結果

原文以腔內全域作用及局部旋轉，呈現可調兩子系統關聯與雙向 EPR steering。 [1](<https://www.nature.com/articles/s41567-024-02407-1>)

證據閱讀範圍：full-text
限制：steering 依條件方差、歸一化與讀出校準判定；此處沒有重新分析原始 shot 或聲稱完成獨立見證。

作者製備四模態方形圖態，使用 nullifier 方差及集體模態測量表徵目標關聯。 [1](<https://www.nature.com/articles/s41567-024-02407-1>) [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>)

證據閱讀範圍：full-text
限制：四個模態是原子集合而非四個單原子 qubit；有限壓縮圖態示範不是已完成通用或容錯計算。

作者公開約 357 kB 的實驗資料存檔，記錄版本為 2023-03-02 的預印本伴隨資料，並由期刊連回資料來源。 [3](<https://zenodo.org/records/7693696>)

證據閱讀範圍：full-text
限制：存檔早於 2024 正式版本，後續重現必須逐圖核對版本，不能假定所有圖表與期刊終版逐一相同。

## 方法

- 追蹤光子介導擠壓與局部旋轉對各集體模態的作用。
- 利用完整協方差重建 nullifier 方差，分開可分態界與雙向 steering。
- 核對原子數、耦合不均及 photon shot noise 的校準如何進入不確定度。

## 未解問題

- 非均勻耦合與原子數漂移下，最佳模態基底是否需要連同量測一起更新，何時失去可辨識性？（編輯延伸提案）[1](<https://www.nature.com/articles/s41567-024-02407-1>) [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>)
- 增加節點與圖度數後，有限壓縮、讀出雜訊和光散射如何共同限制可證明的糾纏與量測增益？（編輯延伸提案）[1](<https://www.nature.com/articles/s41567-024-02407-1>)

## 重現研究設計：從作者資料重建圖態 nullifier 與 steering 證據

輸入：Zenodo 7693696 v1.0.0 的 engineering_graph_states_data.zip（CC BY 4.0，已下載）、2024 期刊圖表與補充校準；先辨識存檔是否只有處理後資料。

1. 固定 2023 資料與 2024 論文版本，建立圖名和資料檔對照。
2. 讀資料格式及 README，辨識 shot、處理後方差和已扣除的偵測噪聲，避免重複扣除。
3. 依原文正交量歸一化重建協方差與線性 nullifier。
4. 計算方形圖的平均正規化方差及可分態界，並傳播共變異數誤差。
5. 另對左右推論各自估計最佳權重和 steering 乘積，逐項對照原文數值。

基線：初始投影雜訊基準、完全可分態 V≥2√2/3 及局部推論乘積下界 1；三者不得混同。

診斷：
- 版本對照、矩陣順序、對易歸一化與校準是否重複扣除。
- 協方差半正定、推論權重過擬合與有限樣本信賴區間。

交付：
- 逐模態／逐 nullifier 的數值和原圖差異表。
- 雙向 steering 及噪聲校準敏感度報告。

計算資源：已處理資料再分析可 CPU；實驗重現需要原子腔 QED、局部旋轉與讀出設備。
範圍：本輪保存作者資料並核對理論條件，未執行原始實驗資料的圖表重算。
預期用途：待完成版本映射及誤差傳播後，再報告指定原圖或見證是否重現；目前維持未重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-003/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://www.nature.com/articles/s41567-024-02407-1>) 確認期刊終版裝置、署名和觀測。
- [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>) 逐步核對 nullifier 可分態界推導。
- [3](<https://zenodo.org/records/7693696>) 核對資料版本與公開授權。

## 參考文獻

[1] Eric S. Cooper, Philipp Kunkel, Avikar Periwal, Monika Schleier-Smith. Graph states of atomic ensembles engineered by photon-mediated entanglement. 2024. peer-reviewed. https://www.nature.com/articles/s41567-024-02407-1
DOI: 10.1038/s41567-024-02407-1
查核範圍：讀期刊可檢索全文的正交量、steering、graph generation、作者隸屬及 CC BY 4.0 聲明；期刊直開偶有登入阻擋。

[2] Schleier-Smith Lab, Stanford University. Schleier-Smith Lab: Publications. 頁面未標年份. official. https://sites.google.com/stanford.edu/sslab/research/publications
DOI: 未提供
查核範圍：閱讀 Stanford 網域實驗室出版清單，核對四名作者、2024 Nature Physics 作品及作者稿連結。

[3] Eric S. Cooper, Philipp Kunkel, Avikar Periwal, Monika Schleier-Smith. Engineering Graph States of Atomic Ensembles by Photon-Mediated Entanglement: data. 2023. author-repository. https://zenodo.org/records/7693696
DOI: 10.5281/zenodo.7693696
查核範圍：核對版本 1.0.0、日期、作者、CC BY 4.0 API metadata 與 MD5；保存壓縮資料，不把 2023 存檔日期改寫為 2024。

[4] Eric S. Cooper, Philipp Kunkel, Avikar Periwal, Monika Schleier-Smith. Engineering Graph States of Atomic Ensembles by Photon-Mediated Entanglement. 2022. preprint. https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf
DOI: 10.48550/arXiv.2212.11961
查核範圍：讀 Stanford 作者稿的 nullifier 見證推導與不確定性歸一化；2022 為 arXiv 首次提交年份，PDF 本地版本未另標日，不冒稱等同全部期刊終版。


---

# IP Paris／LOA 合作：電漿尾波如何同時提高電子束能量與亮度

Plasma wakefields as energy and brightness transformers

學門：P02
機構：Institut Polytechnique de Paris
關係：2025 年論文作者 Sébastien Corde 同列 SLAC 與 Laboratoire d’Optique Appliquée（ENSTA、CNRS、École Polytechnique、Institut Polytechnique de Paris）。IP Paris 官方研究入口及 LOA UPX 名單核對其 École polytechnique 教授關係。實驗在 SLAC FACET-II、由 UCLA／SLAC 等跨機構合作，並非巴黎單獨主導；本網站以榜外補充收錄，沒有補造 Nature Index 名次。

狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

在驅動束逐發抖動及電流輪廓不可直接量測時，能量轉換比與亮度增益有多少可由資料識別，多少依賴電漿模型？

電漿加速器能產生極強電場，但實際光源需要能量、電流、發射度與穩定性一起達標。本題追查密度下降注入、驅動束耗能、束流負載及能譜反演如何串成證據鏈，特別區分直接量測的能譜、輸運擬合的發射度與模型推估的峰值電流。

## 前沿意義

難題已從單純取得高梯度，移到受控注入和六維相空間品質。能量比大於二並不表示整機效率大於一，個別高品質 shot 亦不代表連續運轉可用率。

## 先備理論

- 相對論 Vlasov–Maxwell 與 PIC
- 非線性 blowout 尾波與束流負載
- Courant–Snyder 輸運與發射度
- 帶物理約束的非線性反問題

## 形式系統

```text
ΔW=−e∫E_z ds；R_E=ΔW_w/|ΔW_d|；B_n=2I/(ε_nx ε_ny)
```

- w、d 分別為被加速束及驅動束；e>0。
- I 為峰值電流；ε_n 為歸一化橫向發射度。

假設：
- 亮度採本文慣例，兩方向發射度及電流須屬同一束。
- 能量比是每粒子能量變化之比，不能替代總電荷加權能量效率。

必須把光譜、束斑與電流重建的誤差傳到亮度，才可判定品質增益。

## 核心理論推導

### 1. 密度下降改變尾波相速度

```text
ω_p²=n_e e²/(m_e ε₀)，λ_p=2πc/ω_p
```

下降密度拉長局部尾波，使部分電漿電子有機會追上相位而被捕獲；單有低密度不保證注入。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

成立條件：局部冷電漿尺度估算；真實捕獲由三維動力學決定，不能用此尺度式算出注入電荷。

### 2. 把長程輸運與短程注入分開求解

```text
QPAD → 驅動束 6D 相空間 → OSIRIS 注入 → QPAD 加速
```

短注入區用較完整粒子動力學，長距離採準靜態近似；交接介面必須保存相空間及電荷設定。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

成立條件：準靜態適用於緩變尾波；作者為匹配量測有重標定注入束宏粒子電荷，不是無調參預測。

### 3. 累積場並納入動態束流負載

```text
ΔW(ξ)=−e Σ_k ∫_{段k} E_z(ξ,s;I,θ_k)ds
```

以十段多鞘層模型處理演化；電流改變尾波場，不能先固定場再任意增加電荷。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

成立條件：θ_k 由不含注入束的 QPAD 擬合；分段模型只在作者驗證的加速區間使用。

### 4. 以色散輸運估計發射度

```text
σ_x²(E)=(ε_n/γ)[M₁₁²β₀−2M₁₁M₁₂α₀+M₁₂²(1+α₀²)/β₀]
```

不同能量切片的聚焦提供單次束斑擬合，減少逐發抖動污染；殘差可暴露模型失配。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

成立條件：線性輸運矩陣已校準；採用可共同描述各能量切片的 Twiss 參數，解析度需納入。

### 5. 由能譜反演電流輪廓

```text
min_{I(ξ)≥0} ||S_model[I]−S_obs||²，∫I dξ/c=Q
```

固定電荷守恆仍可能有多解；應以多個起始輪廓和擾動譜測試解的穩定性。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

成立條件：此式是導讀用最佳化記號；作者用隨機梯度下降，並以 PIC 模擬真值驗證反演。

### 6. 將能量比與亮度分開驗收

```text
R_E,lower=ΔW_w/(10 GeV)；δlog B_n=δlog I−δlog ε_nx−δlog ε_ny
```

公開圖 2b 的分母用驅動束最大可損失能量，形成保守比值；亮度則另需相空間品質。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>) [3](<https://zenodo.org/records/17260117>)

成立條件：10 GeV 為該實驗驅動能量；相機飽和電荷是下限，圖中箭頭不能當對稱誤差棒。

## 證據與結果

原文展示超過 20 GeV 的注入束；一個 26 GeV 範例報告 0.7% 有效 r.m.s. 能散。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

證據閱讀範圍：full-text
限制：不同最佳量測可能來自不同 shot；有效 r.m.s. 由 FWHM/2.355 定義，不等同任意非高斯分布的真正二階矩。

作者由束斑輸運及電流反演得到顯著亮度提升，並報告transformer ratio（加速／減速能量比）大於二的事件。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

證據閱讀範圍：full-text
限制：電流是模型推估；驅動束部分電子損失逾九成能量，不等於裝置總效率九成。

## 方法

- PIC 跨尺度相空間交接
- 單次能量相依輸運擬合
- 能譜約束電流反演與不確定性傳播

## 未解問題

- 預游離電漿與驅動／注入束輪廓整形能否增加電荷，同時維持能散及亮度？（來源提出）[1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)
- 若允許不同氣體密度及電流尖峰模型，反演亮度的可信區間會擴大多少？（編輯延伸提案）[1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

## 重現研究設計：先重建圖 2b，再測試電流反演的可識別性

輸入：Zenodo v1 公開資料與 MATLAB/Python 腳本；本地已有圖 2b HDF5、原始繪圖程式及 README。OSIRIS／QPAD 須向 consortium 簽授權，並非可任意散布的完整模擬套件。

1. 核對本地 manifest 雜湊及欄位單位。
2. 以原作者腳本載入 charge、transformer_ratio 和飽和旗標。
3. 保留飽和箭頭，對照圖 2b 兩支分布及既有擬合線。
4. 區分讀取作者 fit 曲線與重新估計參數，分別記錄。
5. 取得模擬許可後，檢查注入區與準靜態區交接的電荷及能量。
6. 用模擬真值和多起始電流輪廓檢驗反演退化。

基線：作者圖 2b 原始資料曲線；PIC 真值是另一層驗證

診斷：
- 飽和事件數
- 電荷單位一致性
- 能譜殘差
- 電流輪廓多解敏感度

交付：
- 資料與版本清單
- 原圖對照及誤差表
- 未能重建環節與原因

計算資源：圖 2b 用一般 CPU 與 MATLAB；完整 PIC 需要經授權程式及 HPC，未估算未驗證的時數。
範圍：公開小檔支援繪圖級對照，不包含完整加速器運轉與原始波形分析。
預期用途：本輪僅查核來源、保存授權檔案並制定方案，尚未執行原始分析；下載成功不等於科學結果已重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-004/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>) 先讀原始方法、結果與限制。
- [2](<https://researchportal.ip-paris.fr/en/organisations/laboratoire-doptique-appliqu%C3%A9e/>) 核對作者機構關係。
- [3](<https://zenodo.org/records/17260117>) 查資料／文件可取得範圍與版本。
- [4](<https://loa.ensta-paris.fr/fr/recherche/groupe-de-recherche-upx/>) 核對研究群實際方向。

## 參考文獻

[1] Chaojie Zhang, Douglas Storey, Alexander Knetsch, Sébastien Corde, Chan Joshi. Plasma-wakefield accelerator simultaneously boosts electron beam energy and brightness. 2025. peer-reviewed. https://www.nature.com/articles/s41467-025-65742-8.pdf
DOI: 10.1038/s41467-025-65742-8
查核範圍：已讀全文的能量、發射度、反演、PIC、資料與程式段；作者名單節錄，PDF 第一頁核對 Corde 雙隸屬。

[2] Institut Polytechnique de Paris. Laboratoire d’optique appliquée — Institut Polytechnique de Paris. 2026. official. https://researchportal.ip-paris.fr/en/organisations/laboratoire-doptique-appliqu%C3%A9e/
DOI: 未提供
查核範圍：已讀合作單位 CNRS、École Polytechnique、ENSTA 及 Corde 名單；無發布日期，year 為查核年。

[3] Chaojie Zhang, Douglas Storey, Sébastien Corde. Source Data for: Plasma-Wakefield Accelerator Simultaneously Boosts Electron Beam Energy and Brightness. 2025. open-data. https://zenodo.org/records/17260117
DOI: 10.5281/zenodo.17260117
查核範圍：核對 v1、檔案清單及 API 中 CC-BY-4.0；已下載並閱讀圖 2b 原始腳本和欄位，未執行。

[4] Laboratoire d’Optique Appliquée. UPX — Laboratoire d’Optique Appliquée. 2026. official. https://loa.ensta-paris.fr/fr/recherche/groupe-de-recherche-upx/
DOI: 未提供
查核範圍：核對研究方向與 Sebastien Corde, Prof. (Ecole Polytechnique)；無發布日期，year 為查核年。


---

# TUM：以 tensor jump method 模擬耗散量子多體系統

Tensor jump method for large-scale open quantum dynamics

學門：X01
機構：Technical University of Munich (TUM)
關係：2025 年原文將 Aaron Sander、Richard M. Milbradt、Robert Wille、Christian B. Mendl 列為 Technical University of Munich；TUM Chair for Design Automation 官方頁另核對 Sander 身分。這是與 WIAS、柏林自由大學等合作，不將其他作者機構歸入 TUM。
機構 ni2026-083：2025 年原文將 Aaron Sander、Richard M. Milbradt、Robert Wille、Christian B. Mendl 列為 Technical University of Munich；TUM Chair for Design Automation 官方頁另核對 Sander 身分。這是與 WIAS、柏林自由大學等合作，不將其他作者機構歸入 TUM。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>) [2](<https://www.cda.cit.tum.de/team/sander/>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

對固定局域可觀測量，如何同時選擇軌跡數 N、步長 Δt 與 bond dimension χ，使耗散動力學的總誤差有可檢驗的預算？

密度矩陣隨自旋數指數增長，隨機軌跡雖減少一次方維度，仍可能無法處理多體糾纏。此題結合矩陣乘積態、動態 TDVP、耗散收縮及 sampling MPS，研究如何把蒙地卡羅誤差與時間離散、投影誤差分開控制，而非只以能跑多少自旋評估演算法。

## 前沿意義

方法將隨機量子跳躍與張量網路整合；最關鍵限制是糾纏和投影偏差不會因增加軌跡數自動消失。千自旋展示是指定模型基準，並非所有開放量子系統都可有效模擬。

## 先備理論

- GKSL／Lindblad 半群
- 量子軌跡與 Monte Carlo wave function
- MPS 正規形與 TDVP 切空間投影
- 算符分裂誤差及統計收斂

## 形式系統

```text
ρ̇=−i[H₀,ρ]+Σ_m γ_m(L_mρL_m†−½{L_m†L_m,ρ})
```

- ℏ=1；γ_m≥0；N 是獨立軌跡數。
- χ 是 MPS bond 上限，不是物理自旋維度。

假設：
- Markov、完全正且保跡的 Lindblad 模型；作者高效收縮採局域噪聲。

先指定物理生成元，再選其軌跡表示；有限 χ 近似不能重新定義成精確動力學。

## 核心理論推導

### 1. 分開有效 Hamiltonian 的兩部分

```text
H_eff=H₀−(i/2)Σ_m γ_m L_m†L_m ≡ H₀+H_D
```

非跳躍演化損失的範數給出跳躍機率；將非 Hermitian 衰減與 unitary 演化分離。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

成立條件：各 γ 非負；態先正規化；單步跳躍近似需以步長收斂檢查。

### 2. 對非跳躍層採對稱分裂

```text
exp(−iH_eff Δt)=D(Δt/2)U(Δt)D(Δt/2)+O(Δt³)
```

局部三階缺陷在有限時間累積，不能宣稱整體誤差三階；跳躍與投影另行計帳。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

成立條件：算符及其交換子在指定有限系統可控；U=exp(−iH₀Δt)，D=exp(−iH_DΔt)。

### 3. 以動態 TDVP 控制 MPS 流形

```text
∂ₜ|ψ(A)⟩=−iP_T(A)H₀|ψ(A)⟩
```

二站點更新容許 bond 增長，到 χ 上限後轉一站點；避免把耗散直接塞進 Hermitian TDVP。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

成立條件：有限 χ 切空間投影仍有偏差；守恆性不保證所有局域可觀測量精確。

### 4. 局域跳躍及重新正規化

```text
p_m≈Δt γ_m⟨L_m†L_m⟩；|ψ⟩↦L_m|ψ⟩/||L_mψ||
```

以耗散後範數損失決定是否跳躍，再依通道相對權重抽樣。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

成立條件：此 p_m 是一階說明式；實際 TJM 按耗散收縮層計算範數，不可混用成另一演算法。

### 5. sampling MPS 保留半步層

```text
F_init=J D(Δt/2)，F_mid=J D(Δt)U(Δt)，F_final=J D(Δt/2)U(Δt)
```

內部 sampling 態與可量測軌跡態有別；輸出時在副本施加最後半步，避免破壞後續算符次序。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

成立條件：乘積由右向左作用；每個 J 依該層範數重新抽樣；時間索引須依原文初始化慣例。

### 6. 統計誤差與系統偏差分離

```text
⟨O⟩_N=N⁻¹Σ_a⟨ψ_a|O|ψ_a⟩；SE=√(Var(O_a)/N)
```

先固定 Δt、χ 掃描 N，再固定統計精度掃描離散設定；N⁻¹ᐟ² 只描述抽樣部分。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>) [3](<https://github.com/munich-quantum-toolkit/yaqs>)

成立條件：獨立有限方差軌跡；不可把有限維矩陣範數等價解讀為所有觀測及精度下常數都與系統大小無關。

## 證據與結果

原文以小型 Ising 鏈比較直接 Lindblad 求解，並分析時間步長與軌跡數帶來的誤差。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

證據閱讀範圍：full-text
限制：小系統對照不足以驗證任意大系統；需另掃描 bond 截斷與糾纏。

作者展示 1,000 自旋 XXX 鏈：χ=4、100 條噪聲軌跡、Δt=0.5 的基準約需 7.5 小時。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

證據閱讀範圍：full-text
限制：這是作者指定硬體與參數的運行結果，本輪未重跑；不能外推成一般高糾纏模型的計算成本。

## 方法

- 分裂耗散與動態 TDVP
- 獨立軌跡並行與局域可觀測量收縮
- 三軸收斂掃描：N、Δt、χ

## 未解問題

- 強糾纏淬火下，是否可用局域誤差指標自動增大 χ，避免只看軌跡誤差而誤判收斂？（編輯延伸提案）[1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)
- 加入相關多站點耗散後，收縮成本、跳躍抽樣與步長誤差會如何改變？（編輯延伸提案）[1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

## 重現研究設計：從小鏈 Lindblad 基準驗證 TJM 誤差分解

輸入：MQT YAQS 為 MIT 開源；本地保存一個固定 commit 的 analog_tjm.py 及 LICENSE。論文數值資料需向通訊作者合理請求，現行 main 不保證等同論文版本。

1. 先固定論文相容版本、依賴及亂數種子策略。
2. 建立小型橫場 Ising 鏈及原文局域衰減、去相干設定。
3. 用直接密度矩陣演化產生獨立基準。
4. 固定 χ、Δt，以多個 N 檢查誤差斜率及信賴區間。
5. 增大 χ 並減半步長，檢查偏差是否低於抽樣誤差。
6. 最後才擴到大鏈；輸出時間、記憶體、截斷資訊及局域磁化。

基線：同一生成元的直接 Lindblad 小系統解

診斷：
- trace／正規化
- 磁化差
- N⁻¹ᐟ² 斜率
- χ 與步長敏感度

交付：
- 資料與版本清單
- 原圖對照及誤差表
- 未能重建環節與原因

計算資源：小鏈可用一般多核心 CPU；千站點與作者硬體時數僅作參考，不保證本機耗時。
範圍：本輪保存程式供稽核，未安裝或執行 YAQS；大系統只能作收斂與局域交叉檢查。
預期用途：本輪僅查核來源、保存授權檔案並制定方案，尚未執行原始分析；下載成功不等於科學結果已重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-005/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>) 先讀原始方法、結果與限制。
- [2](<https://www.cda.cit.tum.de/team/sander/>) 核對作者機構關係。
- [3](<https://github.com/munich-quantum-toolkit/yaqs>) 核對原始程式及授權。
- [4](<https://mqt.readthedocs.io/projects/yaqs/en/latest/>) 查資料／文件可取得範圍與版本。

## 參考文獻

[1] Aaron Sander, Maximilian Fröhlich, Martin Eigel, Jens Eisert, Patrick Gelß, Michael Hintermüller, Richard M. Milbradt, Robert Wille, Christian B. Mendl. Large-scale stochastic simulation of open quantum systems. 2025. peer-reviewed. https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf
DOI: 10.1038/s41467-025-66846-x
查核範圍：已讀 TUM 作者網站所存期刊全文：作者隸屬、算符分裂、sampling MPS、算法、千站點及資料聲明。

[2] Technical University of Munich. Aaron Sander — Chair for Design Automation. 2026. official. https://www.cda.cit.tum.de/team/sander/
DOI: 未提供
查核範圍：核對 TUM School of Computation, Information and Technology 與研究人員頁；無發布日期，year 為查核年。

[3] Chair for Design Automation, TUM. MQT YAQS source repository. 2026. open-source. https://github.com/munich-quantum-toolkit/yaqs
DOI: 未提供
查核範圍：已查 MIT LICENSE，保存 commit d08b984431880085e7c8ef9afa03c2b1748276af 的 analog_tjm.py；不是已執行的論文快照。

[4] Munich Quantum Toolkit. MQT YAQS documentation. 2026. open-source. https://mqt.readthedocs.io/projects/yaqs/en/latest/
DOI: 未提供
查核範圍：已查官方文件入口、analog simulation 及參數導航；latest 會變更，year 為查核年。


---

# LMU：混合維度 Hubbard 模型中的個別條紋與隱藏自旋序

Individual stripes and hidden spin order in a mixed-dimensional Fermi–Hubbard system

學門：P07
機構：Ludwig Maximilians University of Munich (LMU)
關係：2025 年原文將 Henning Schlömer、Fabian Grusdt 列於 LMU Arnold Sommerfeld Center／物理學院，Immanuel Bloch 亦有 LMU 物理學院隸屬。實驗與 MPQ、MCQST 合作；通訊作者 Bourgund、Hilker 的原文隸屬為 MPQ／MCQST，不把兩者直接稱為 LMU 教員。LMU 官方新聞確認合作關係。
機構 ni2026-105：2025 年原文將 Henning Schlömer、Fabian Grusdt 列於 LMU Arnold Sommerfeld Center／物理學院，Immanuel Bloch 亦有 LMU 物理學院隸屬。實驗與 MPQ、MCQST 合作；通訊作者 Bourgund、Hilker 的原文隸屬為 MPQ／MCQST，不把兩者直接稱為 LMU 教員。LMU 官方新聞確認合作關係。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>) [2](<https://www.lmu.de/en/about-lmu/structure/central-university-administration/media-relations-and-communications/press-room/press-release/quantum-simulation-first-signs-of-stripe-formation-56b8e31c.html>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

當空穴只能主要沿 x 運動、自旋仍沿兩方向交換時，哪些統計量能區分獨立空穴對、有限長條紋及真正長程電荷有序？

在摻洞的反鐵磁系統，單張照片出現對齊空穴可能只是偶然。此題從超晶格造成的混合維度出發，將有效交換耦合、連通空穴相關、條紋長度統計與自旋 string correlator 串聯，研究如何建立超越兩粒子聚集的證據，同時避免把局部結構誤判成熱力學條紋相。

## 前沿意義

混合維度提高可觀測的磁性吸引尺度，讓量子氣體顯微鏡接近原先難以觸及的摻雜關聯區；但實驗溫度、系統尺寸及殘餘橫向運動仍限制相的判定。

## 先備理論

- 強耦合 Hubbard 與 Schrieffer–Wolff 變換
- 有限溫度 MPS purification
- 高階連通關聯及重抽樣
- 反鐵磁畴壁與 squeezed-space 表示

## 形式系統

```text
H=−Σ⟨ij⟩σ t_ij P(c†ᵢσcⱼσ+h.c.)P +Σ⟨ij⟩J_ij(Sᵢ·Sⱼ−nᵢnⱼ/4)
```

- P 排除雙佔據；t_x 非零，最近鄰 t_y 受抑制。
- J_x、J_y 為自旋交換，nᵢʰ 為空穴佔據。

假設：
- U 及 |U±Δ| 大於裸穿隧，使強耦合展開受控。
- 保留殘餘次近鄰穿隧作系統誤差，不能將其設為實驗上精確零。

限制電荷運動與保留自旋交換是兩件不同的事；共同促成條紋方向的有效吸引。

## 核心理論推導

### 1. 虛躍遷保留橫向交換

```text
J_y=2(t′_y)²[(U−Δ)⁻¹+(U+Δ)⁻¹]
```

兩個中間雙佔據態有不同能量代價；偏置抑制共振穿隧仍保留超交換。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)

成立條件：|U±Δ|≫t′_y；接近 Δ=U 的共振區此二階式失效。

### 2. 有限系統連通空穴相關

```text
g_hh(d)−1=平均_i[⟨nᵢʰnᵢ₊dʰ⟩/(⟨nᵢʰ⟩⟨nᵢ₊dʰ⟩)−1−δ₀]
```

扣除有限粒子數與摻雜分箱造成的全域偏置，否則隨機模型也可能顯示假反相關。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)

成立條件：各格點平均空穴數非零；δ₀ 須依同一系統尺寸與粒子數分布估計。

### 3. 高階關聯排除只含兩粒子對的解釋

```text
κ₃(A,B,C)=⟨ABC⟩−⟨AB⟩⟨C⟩−⟨AC⟩⟨B⟩−⟨BC⟩⟨A⟩+2⟨A⟩⟨B⟩⟨C⟩
```

以空穴佔據建連通三點量，檢查垂直延伸結構是否超出兩點項所能解釋。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)

成立條件：此為一般 cumulant 展開；和原圖比較還需使用作者的空間平均及正規化，不能直接拿此式數值替代。

### 4. 用自旋 string 消除空穴引起的奇偶翻轉

```text
C_string,raw(i,d)=⟨Sᶻᵢ [∏_{j=1}^{d−1}(−1)^(nʰᵢ₊j)] Sᶻᵢ₊d⟩
```

若洞兩側呈反相畴壁，補償奇偶符號會恢復隱藏自旋相關。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)

成立條件：此處列未正規化核心；原圖另扣一點均值並除標準差。局部正相關不能單獨證明長程序。

### 5. 將快照轉成可反駁的條紋統計

```text
δζ(ℓ)=ζ_mixD(長度≥ℓ)−ζ_random(長度≥ℓ)
```

使用相鄰鏈空穴橫向距離至多一格的操作定義，並固定同一摻雜與幾何的隨機基準。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>) [3](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-024-08270-7/MediaObjects/41586_2024_8270_MOESM4_ESM.xlsx>)

成立條件：每條連通路徑的重複計數規則須與作者一致；演算法閾值是定義的一部分。

### 6. 分開實驗有限結構與理論有序相

```text
ρ_β=Tr_aux |Ψ_β⟩⟨Ψ_β|，|Ψ_β⟩∝exp(−βH/2)|Ψ₀⟩
```

purification 與鏈別粒子守恆可比較溫度和有限寬度；2023 理論的結構因子峰分裂不能直接移植為 2025 實驗已測得。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>) [4](<https://par.nsf.gov/servlets/purl/10429890>)

成立條件：理論需檢查 bond、長寬與邊界；實驗交換各向異性及殘餘穿隧不同。

## 證據與結果

實驗的空穴關聯及條紋長度分布呈現超出隨機排列的延伸結構，支持個別波動條紋。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)

證據閱讀範圍：full-text
限制：公開圖 4 是處理後統計；本輪未取得全部實驗快照，無法獨立重跑選樣與 bootstrap。

跨洞自旋相關及 string correlator 的符號變化與反鐵磁畴壁相容。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)

證據閱讀範圍：full-text
限制：相關長度有限；未在此實驗證明長程條紋相或超導。2023 理論相圖不能當作本實驗量測結果。

## 方法

- 超晶格混合維度量子模擬
- 空穴高階關聯與隨機快照基準
- 有限溫度 MPS 及自旋 string 診斷

## 未解問題

- 個別條紋間交互作用是否產生長程排序；升溫時空穴是否出現真正解束縛轉變？（來源提出）[1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)
- 改變條紋連通閾值、空穴偵測錯誤率及摻雜分箱後，超額長度分布是否仍穩健？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)

## 重現研究設計：重建圖 4 統計，再檢驗條紋操作定義的穩健性

輸入：公開 CC-BY-4.0 Source Data Fig. 4 已下載；含 Fig 4a、Fig 4a inset、Fig 4b 三工作表。完整快照及分析程式依原文須向通訊作者合理請求，未見可直接下載的完整程式倉庫。

1. 核對 xlsx 雜湊、三工作表名稱及欄位。
2. 重繪 mixD、2d、random 及 theory 的長度分布，保留每個點。
3. 檢查 inset 的差值與主圖相減是否相符，釐清正規化。
4. 申請逐張快照、遮罩與作者分析版本後才重算連通路徑。
5. 按原文以快照為單位 bootstrap，保持同一摻雜分箱。
6. 改變偵測錯誤率與連通閾值，並和有限溫度小梯子 MPS 比較。

基線：作者圖 4 及相同幾何／粒子數條件的隨機空穴分布

診斷：
- 分布正規化
- 主圖／差值一致性
- 抽樣區間
- 閾值及有限尺寸敏感度

交付：
- 資料與版本清單
- 原圖對照及誤差表
- 未能重建環節與原因

計算資源：繪圖與快照統計可用 CPU；低溫寬梯子 MPS 可能需大量記憶體，取決於 bond 收斂。
範圍：公開表格可做圖表級對照；不能由表格倒推出原始 11,675 次實驗快照。
預期用途：本輪僅查核來源、保存授權檔案並制定方案，尚未執行原始分析；下載成功不等於科學結果已重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-006/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>) 先讀原始方法、結果與限制。
- [2](<https://www.lmu.de/en/about-lmu/structure/central-university-administration/media-relations-and-communications/press-room/press-release/quantum-simulation-first-signs-of-stripe-formation-56b8e31c.html>) 核對作者機構關係。
- [3](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-024-08270-7/MediaObjects/41586_2024_8270_MOESM4_ESM.xlsx>) 查資料／文件可取得範圍與版本。
- [4](<https://par.nsf.gov/servlets/purl/10429890>) 比較理論設定與實驗條件。

## 參考文獻

[1] Dominik Bourgund, Thomas Chalopin, Petar Bojović, Henning Schlömer, Si Wang, Titus Franz, Sarah Hirthe, Annabelle Bohrdt, Fabian Grusdt, Immanuel Bloch, Timon A. Hilker. Formation of individual stripes in a mixed-dimensional cold-atom Fermi–Hubbard system. 2025. peer-reviewed. https://www.nature.com/articles/s41586-024-08270-7.pdf
DOI: 10.1038/s41586-024-08270-7
查核範圍：已讀期刊全文的隸屬、式 1–6、實驗參數、Methods、有效模型與資料聲明；日期按 PDF 的 Published online。

[2] LMU Munich. Quantum simulation: First signs of stripe formation. 2025. official. https://www.lmu.de/en/about-lmu/structure/central-university-administration/media-relations-and-communications/press-room/press-release/quantum-simulation-first-signs-of-stripe-formation-56b8e31c.html
DOI: 未提供
查核範圍：已讀 LMU 官方新聞核對 MPQ、MCQST、LMU 合作；科學細節以原文為準。

[3] Dominik Bourgund, Timon A. Hilker. Source Data Fig. 4 — Formation of individual stripes. 2025. open-data. https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-024-08270-7/MediaObjects/41586_2024_8270_MOESM4_ESM.xlsx
DOI: 未提供
查核範圍：期刊原頁 Source Data Fig. 4 連結；已下載 14,409 bytes 並讀 ZIP/XML 欄位及三工作表，未執行統計。

[4] Henning Schlömer, Annabelle Bohrdt, Lode Pollet, Ulrich Schollwöck, Fabian Grusdt. Robust stripes in the mixed-dimensional t−J model. 2023. peer-reviewed. https://par.nsf.gov/servlets/purl/10429890
DOI: 10.1103/PhysRevResearch.5.L022027
查核範圍：已讀作者公開全文的 Hamiltonian、守恆 purification、有限寬度結構因子及限制；為理論背景，並非同一實驗資料。


---

# Cas9 與核小體的競爭：把可接近性、切割及產物滯留分開

Cas9–Nucleosome Recognition: Accessibility, Cleavage and Post-cleavage Retention

學門：C06, L02, X03, X06
機構：The University of Tokyo (UTokyo)
關係：原文列濡木理團隊於東京大學理學系生物科學，胡桃坂仁志團隊於同校定量生命科學研究所及理學系；兩位為通訊作者。水稻試驗由 NARO 等合作者參與，並非東京大學單獨完成。
機構 ni2026-016：原文列濡木理團隊於東京大學理學系生物科學，胡桃坂仁志團隊於同校定量生命科學研究所及理學系；兩位為通訊作者。水稻試驗由 NARO 等合作者參與，並非東京大學單獨完成。 [1](<https://www.nature.com/articles/s41467-024-54768-z>) [2](<https://www.iqb.u-tokyo.ac.jp/kurumizakalab/news.html>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

Cas9 對核小體進出端與 linker DNA 的結合，何時促進切割、何時只是穩定切割後產物？靜態結構與突變實驗如何排除兩種解釋？

真核 DNA 並非裸露底物。這篇研究以多色原位電泳區分核小體、Cas9 與 DNA，配合切割後複合體的冷凍電顯結構，檢驗「結合越穩，編輯越好」是否成立。重點是辨識可接近性、反應完成與產物滯留三種不同觀察量。

## 前沿意義

結構呈現的是被分離出的狀態，不能直接當作反應的時間順序。本作把 DNA 解纏、非特異接觸及細胞內效應連起來，同時揭露體外增益無法直接外推至染色質中的限制。

## 先備理論

- 單粒子冷凍電顯、FSC 與局部解析度
- 蛋白質－DNA 結合平衡與酵素動力學
- 核小體超螺旋位置、DNA breathing 與多色電泳定量

## 形式系統

```text
f_bound=I_complex/(I_free+I_complex)；f_cut=I_products/(I_substrate+I_products)
```

- I 為扣除背景並校正標記／片段差異後的相應訊號；兩個比例是不同觀察量。
- 此式整理原文電泳定量邏輯，並非已擬合的反應速率模型。

假設：
- 通道串色、飽和與片段標記差異已檢查；不能跨螢光通道直接相比絕對強度。
- 冷凍電顯選到的 DNA-attached 複合體為切割後狀態，不代表全部溶液構形。

複合體增加可能來自較快結合、較慢解離或產物累積，必須與切割訊號和對照共同解讀。

## 核心理論推導

### 1. 在共同底物分母上估計結合與切割

```text
q_j=(I_j−B_j)/η_j；b=Σ_bound q_j/Σ_all q_j；c=Σ_cut q_j/Σ_all q_j
```

編輯重分析定義：I_j 為帶積分、B_j 為同尺寸局部背景、η_j 為預先校準的訊號響應；以 DNA 標記通道建立共同底物分母，再用其他通道辨識複合體。逐位置得到可比較的 b、c。 [1](<https://www.nature.com/articles/s41467-024-54768-z>)

成立條件：每初始 DNA 底物的標記數與回收需一致，重疊／飽和帶須排除或建模；跨通道總強度不能直接相加。原文以 ImageJ 定量，未聲稱原作者使用此校正模型。

### 2. 從分類而非單一平均建立結構

```text
p(image)=Σ_c p(c) p(image|projection(ρ_c))
```

原文觀察 Cas9 與核小體相對位置波動，再分析 DNA-attached 類別；混合構形平均會模糊接觸面。 [1](<https://www.nature.com/articles/s41467-024-54768-z>) [4](<https://www.ebi.ac.uk/emdb/EMD-39431>)

成立條件：此為單粒子分類的概念似然；原文使用 cryoSPARC，不聲稱重寫其最佳化器。

### 3. 辨識反應狀態與解析度邊界

```text
FSC(k)=ΣF₁F₂*/√(Σ|F₁|²Σ|F₂|²)
```

HNH／REC2 無序及切口附近 DNA 密度缺失支持切割後狀態；半圖與模型驗證用來約束解讀。 [1](<https://www.nature.com/articles/s41467-024-54768-z>) [3](<https://www.rcsb.org/structure/8YNY>) [4](<https://www.ebi.ac.uk/emdb/EMD-39431>)

成立條件：正文方法寫 4.56 Å，PDB／EMDB 登錄為 4.52 Å；保留兩者，未釐清差異前不挑一個冒稱一致。

### 4. 以聯合狀態界指出終點分率的不可識別性

```text
b=p_B,pre+p_B,post；c=p_F,post+p_B,post；max(0,b+c−1)≤p_B,post≤min(b,c)
```

編輯推理：將同一底物群分成結合／游離與切割前／後四狀態。只有結合邊際 b 與切割邊際 c，通常不能唯一決定切割後仍結合的比例；因此 PI edge 使結合下降而切割不變，與產物滯留變動相容，但不單獨證明該機制。 [1](<https://www.nature.com/articles/s41467-024-54768-z>)

成立條件：界限要求 b、c 對同一底物母群與相容條件；不同時間或分母的實驗不能直接代入。四狀態為編輯識別性分析，非原文已擬合的速率模型；需狀態專一量測才能縮小界限。

### 5. 用可計算效應差連接體外與細胞讀出

```text
δ_s=mean(f_mut,s)−mean(f_WT,s)；Ψ=δ_vivo−δ_vitro；SE_paired(δ_s)=sd(f_mut,s−f_WT,s)/√n_s
```

編輯重分析：各系統先估變體相對野生型的比例差，再比較 Ψ；有原始批次／標的配對才使用配對差標準誤，並按批次重抽樣檢查不確定度。這使「細胞內增益較小」成為能對數值與樣本層級查核的陳述。 [1](<https://www.nature.com/articles/s41467-024-54768-z>)

成立條件：沒有原始配對記錄時改用兩組均值差及相應誤差，不能人造配對。體外切割與細胞編輯是不同端點，Ψ 僅是描述性交互對比，不能直接證明同一速率或染色質機制；此分析未執行。

## 證據與結果

原文顯示 linker／進出端可被接近，緊纏核心的區域受到阻擋；結構中約 15 bp DNA 從組蛋白核心剝離。 [1](<https://www.nature.com/articles/s41467-024-54768-z>)

證據閱讀範圍：full-text
限制：結構不能區分先自發解纏再捕捉，或 Cas9 主動誘導解纏；使用的是特定重組核小體。

PI edge 突變降低複合體形成卻未顯著改變相應切割；另一組 core-DNA 接觸突變在體外提高切割，水稻細胞中的增益較有限。 [1](<https://www.nature.com/articles/s41467-024-54768-z>)

證據閱讀範圍：full-text
限制：不能把所有 PI 接觸視為同一作用；此文不足以證明通用的細胞內編輯增強。

## 方法

- 以 Cas9、histone H4、DNA 的不同標記及多個核小體位置拆分結合與切割。
- 冷凍電顯分類 DNA-attached 構形，檢查缺失密度、模型對接與半圖一致性。
- 將去尾組蛋白、PI edge 與 core-DNA 接觸突變分組，再比較裸 DNA、核小體及細胞內結果。

## 未解問題

- 如何分辨 Cas9 捕捉自發解纏和 Cas9 誘導解纏的先後順序？（來源提出）[1](<https://www.nature.com/articles/s41467-024-54768-z>)
- 以時間解析或單分子資料聯合擬合結合、切割與解離速率，能否預測體外增益何時在細胞內消失？（編輯延伸提案）[1](<https://www.nature.com/articles/s41467-024-54768-z>)

## 重現研究設計：重算原結構接觸與結合／切割差異

輸入：PDB 8YNY、EMD-39431 主圖與半圖、原文 Source Data、樣品／突變對照表；原始顯微影像是否另存須再確認。

1. 核對 8YNY／EMD-39431 版本、座標鏈及公開日期；保留正文與登錄解析度差異。
2. 對原圖與半圖計算 FSC／局部品質，檢查模型接觸是否位於低解析區。
3. 依原圖不同通道、底物和變體重算帶強度及結合／切割比例，不把兩比例合併。
4. 對照每個獨立樣本和細胞內位點的效應分布；列出統計方法、誤差棒和失配來源。

基線：原文 Fig. 1–4、野生型與裸 DNA；結構對照以登錄模型及半圖為準。

診斷：
- 通道串色、背景、飽和與片段標記。
- 結構局部解析度及體外／細胞內方向是否一致。

交付：
- 逐變體效應及原圖數值對照表。
- 接觸／密度可信區域與解析度差異紀錄。

計算資源：座標分析可用 CPU；密度圖與半圖重分析需足夠 RAM，從原始微影像重建通常需 GPU 與更大儲存。
範圍：已歸檔 CC0 座標；沒有重新製備樣品、重建粒子影像或執行細胞實驗。
預期用途：預期產出與原圖／原表對照的數值、版本和差異報告；目前只完成來源閱讀及指定小檔歸檔，未執行原始研究重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-007/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.iqb.u-tokyo.ac.jp/kurumizakalab/news.html>) 確認東京兩個研究群與原文關係。
- [1](<https://www.nature.com/articles/s41467-024-54768-z>) 依結合、結構、不同接觸突變和細胞內結果讀。
- [3](<https://www.rcsb.org/structure/8YNY>) 檢查座標與驗證資訊。
- [4](<https://www.ebi.ac.uk/emdb/EMD-39431>) 查半圖、密度圖及登錄解析度。

## 參考文獻

[1] Reina Nagamura, Tomoya Kujirai, Junko Kato, Yutaro Shuto, Tsukasa Kusakizako, Hisato Hirano, Masaki Endo, Seiichi Toki, Hiroaki Saika, Hitoshi Kurumizaka, Osamu Nureki. Structural insights into how Cas9 targets nucleosomes. 2024. peer-reviewed. https://www.nature.com/articles/s41467-024-54768-z
DOI: 10.1038/s41467-024-54768-z
查核範圍：讀取公開 HTML 的結果、方法、討論、作者隸屬與資料聲明；未逐一閱讀全部補充檔。正文僅暫存 /tmp，未歸檔全文。

[2] 東京大學胡桃坂研究室. Kurumizaka Laboratory — News. 頁面未標年份. official. https://www.iqb.u-tokyo.ac.jp/kurumizakalab/news.html
DOI: 未提供
查核範圍：官方網頁確認 2025-01-06 論文發布條目；期刊正式日期仍為 2024-12-30。

[3] Reina Nagamura, Tomoya Kujirai, Tsukasa Kusakizako, Hisato Hirano, Hitoshi Kurumizaka, Osamu Nureki. 8YNY: Structure of Cas9-sgRNA ribonucleoprotein bound to nucleosome. 2025. official. https://www.rcsb.org/structure/8YNY
DOI: 10.2210/pdb8YNY/pdb
查核範圍：直接讀登錄與 4.52 Å／發布日期，已下載原始 cif.gz；未完成結構數值驗證。

[4] Reina Nagamura, Tomoya Kujirai, Hitoshi Kurumizaka, Osamu Nureki. EMD-39431: Structure of Cas9-sgRNA ribonucleoprotein bound to nucleosome. 2025. official. https://www.ebi.ac.uk/emdb/EMD-39431
DOI: 未提供
查核範圍：直接讀登錄，確認主圖、兩半圖、元資料與驗證報告連結；未下載大圖。


---

# 孔內沉澱作為記憶狀態：電壓如何把固態奈米孔變成離子元件？

Voltage-Controlled Precipitation and Stateful Transport in Solid-State Nanopores

學門：C03, C05, P02, X06
機構：The University of Osaka (UOsaka)
關係：原文第一單位為 Osaka University 的 Institute of Scientific and Industrial Research，筒井真楠與川合知二為通訊作者；東京大學與義大利團隊合著。名冊 Osaka 與現行 The University of Osaka 為同一母機構，不因英譯變更重複計數。
機構 ni2026-094：原文第一單位為 Osaka University 的 Institute of Scientific and Industrial Research，筒井真楠與川合知二為通訊作者；東京大學與義大利團隊合著。名冊 Osaka 與現行 The University of Osaka 為同一母機構，不因英譯變更重複計數。 [1](<https://www.nature.com/articles/s41467-025-56052-0>) [2](<https://resou.osaka-u.ac.jp/ja/research/2025/20250205_2>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

在高離子強度、孔徑遠大於屏蔽長度時，如何證明極端整流來自孔內沉澱，而不是離子遷移率、濃差電位或焦耳熱？

這篇研究把傳統固定幾何孔道改成會沉澱與溶解的化學系統。強整流並非只由帶電壁面選擇離子造成；研究透過不同鹽、無磷酸鹽、電壓掃描速度及局部溫度對照，建立孔內反應的證據鏈。

## 前沿意義

電流讀值同時改變孔道的化學狀態，量測本身成為系統歷史的一部分。需要把靜態傳輸、反應時間及初始化分開，才能判斷記憶效應是否可重複。

## 先備理論

- 電解質輸運、Debye／Dukhin 長度與 access resistance
- 沉澱溶解平衡與非平衡反應動力學
- 遲滯、狀態變數與低電流雜訊計量

## 形式系統

```text
R_pore≈ρ[4L/(πd²)+1/d]；r_rec=|I(+1 V)/I(−1 V)|
```

- 第一式為均勻電解液下圓柱孔加兩側 access resistance 的基準。
- ρ 為電阻率、L 為膜厚、d 為有效孔徑；反應孔的 d 隨歷史改變。

假設：
- Maxwell–Hall 基準適用於無顯著表面導電、近似圓孔及均勻導電率。
- 沉澱後不能用單一電流值唯一反推孔徑，因局部成分及幾何也改變。

先用無反應控制建立傳輸基線，再以獨立化學證據解釋額外非線性。

## 核心理論推導

### 1. 從可解析的歐姆孔建立基準

```text
G₀=1/{ρ[4L/(πd²)+1/d]}
```

以均勻 NaCl 控制檢查幾何與電導尺度，再比較不同鹽的遷移率效應。 [1](<https://www.nature.com/articles/s41467-025-56052-0>)

成立條件：此式不拿來擬合沉澱後不規則窄縫。

### 2. 用反應組分對照識別機制

```text
M²⁺+phosphate ⇌ metal-phosphate(s)
```

無磷酸鹽控制消除強阻塞，且混合液沉澱有光譜證據；因此單純鹽濃度或遷移率不足以解釋。 [1](<https://www.nature.com/articles/s41467-025-56052-0>)

成立條件：式子僅表示化學類別；不同 pH、金屬與磷酸根質子化不應套一個固定化學計量。

### 3. 用時間尺度拆分反應與掃描

```text
τ_scan≈ΔV/r_scan；τ_reaction/τ_scan 決定可達狀態
```

較慢掃描讓大孔也能累積沉澱，說明整流不是與時間無關的材料常數。 [1](<https://www.nature.com/articles/s41467-025-56052-0>)

成立條件：τ_reaction 是導讀的時間尺度記號，原文未給通用單一速率常數。

### 4. 以熱量和電位控制排除替代原因

```text
P_Joule=IV；ΔT=(V_thermo−V₀)/S_cal
```

局部熱電偶經外部加熱校準；在電流受抑時仍見暫態升溫，與化學放熱共同解讀。另以大孔估電極氧化還原位移。 [1](<https://www.nature.com/articles/s41467-025-56052-0>)

成立條件：熱電偶空間解析、掃描慢速與熱傳都限制反應焓定量；不可直接令反應熱等於 I V。

### 5. 以刪失界限及誤差傳遞檢查整流與記憶

```text
G_read=I_read/V_read；r=x/y；若 x≥x_L 且 0≤y≤L，則 r≥x_L/L；Var(r)/r²≈Var(x)/x²+Var(y)/y²−2Cov(x,y)/(xy)
```

固定初始化與讀取電壓比較循環。另提出編輯量測審查：x=|I(+1 V)|、y=|I(−1 V)|；若反向電流只能確定低於底限 L，報整流下界而非用零／任意小數造精確倍數。遠離底限時才用一階誤差傳遞，保留同次掃描的共變。 [1](<https://www.nature.com/articles/s41467-025-56052-0>) [3](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-56052-0/MediaObjects/41467_2025_56052_MOESM6_ESM.xlsx>)

成立條件：x_L 與 L 須來自校準並具有共同涵蓋意義；刪失時通常無有限上界。近零分母不適用一階常態近似。這是新增的不確定度／刪失審查方法，未宣稱原文已做，也未宣稱原文所有反向讀值皆被刪失。

## 證據與結果

300 nm 孔的 MnCl₂／含磷酸鹽 NaCl 配置，在指定掃描條件下報告整流比超過 40,000。 [1](<https://www.nature.com/articles/s41467-025-56052-0>)

證據閱讀範圍：full-text
限制：比值依孔徑、掃描速度與電流底限；三次掃描的誤差不是不同晶片的大量重複。

經預先電壓循環初始化後，300 nm 孔呈夾縮遲滯與電壓脈衝調節導電，讀出功率可低於奈瓦。 [1](<https://www.nature.com/articles/s41467-025-56052-0>)

證據閱讀範圍：full-text
限制：低功率不是完整系統能耗；原文指出未訓練的孔通常無法穩定由脈衝控制，長期陣列耐久仍待測。

## 方法

- 以同鹽／不同鹽及去除磷酸鹽的控制，分離普通離子遷移與沉澱反應。
- 配合 XPS／Raman 的化學訊號及 Au/Pt 奈米熱電偶，交叉檢查孔內反應。
- 按孔徑、掃速、預訓練和讀取電壓分析整流與脈衝歷史，保留電極氧化還原電位修正。

## 未解問題

- 在多孔陣列中，反應物耗盡與孔間耦合如何限制可獨立寫入的元件密度？（編輯延伸提案）[1](<https://www.nature.com/articles/s41467-025-56052-0>)
- 把儀器、寫入脈衝與初始化能耗納入後，記憶保留與能耗的最佳折衷在哪裡？（編輯延伸提案）[1](<https://www.nature.com/articles/s41467-025-56052-0>)

## 重現研究設計：重算整流比、掃速依賴與脈衝循環

輸入：原文 Source Data XLSX、Supplementary Data 1、原圖對應條件；完整原始時間軌跡依資料聲明需聯絡作者。Visual Basic 儀器程式未見公開 repo。

1. 逐工作表配對孔徑、鹽種、pH、掃速與電壓極性，先重算均勻鹽控制。
2. 在 ±1 V 與一致取樣方式計算整流比，將接近儀器底限的分母列為限制。
3. 重建掃速與初始化的不同歷史，禁止把不同孔或掃描重複當成同一獨立樣本。
4. 以 +0.1 V 讀值重算脈衝循環增減及能耗，另比較無磷酸鹽與熱電偶控制。

基線：Fig. 2 與 Fig. 5 的原圖／原條件；普通歐姆孔及未初始化狀態為必要控制。

診斷：
- 電流底限、電極位移、基線及取樣頻率。
- 同孔循環與跨孔重複分開、寫讀能耗與資料缺漏。

交付：
- 逐孔 I–V、整流比與循環曲線對照。
- 完整原始資料和儀器程式的缺口清單。

計算資源：已整理曲線可用 CPU；器件重做需奈米加工、低雜訊電流及熱電偶校準設施。
範圍：本輪只查原文與官方資料入口，未下載受限授權資料或重做元件。
預期用途：預期產出與原圖／原表對照的數值、版本和差異報告；目前只完成來源閱讀及指定小檔歸檔，未執行原始研究重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-008/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/ja/research/2025/20250205_2>) 核對大阪產業科學研究所與合作分工。
- [1](<https://www.nature.com/articles/s41467-025-56052-0>) 依替代機制排除、反應、熱量與脈衝控制閱讀。
- [3](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-56052-0/MediaObjects/41467_2025_56052_MOESM6_ESM.xlsx>) 核對原圖可重算的數據範圍。
- [4](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-56052-0/MediaObjects/41467_2025_56052_MOESM3_ESM.xlsx>) 查看補充資料入口，區別公開圖表與需索取的原始資料。

## 參考文獻

[1] Makusu Tsutsui, Wei-Lun Hsu, Chien Hsu, Denis Garoli, Shukun Weng, Hirofumi Daiguji, Tomoji Kawai. Transmembrane voltage-gated nanopores controlled by electrically tunable in-pore chemistry. 2025. peer-reviewed. https://www.nature.com/articles/s41467-025-56052-0
DOI: 10.1038/s41467-025-56052-0
查核範圍：已讀公開 HTML 的主要結果、方法、作者隸屬、資料聲明及 CC-BY-NC-ND-4.0；全文只暫存 /tmp，未分享。

[2] 大阪大學. 次世代のDNAシークエンサーに向けた革新的新技術. 2025. official. https://resou.osaka-u.ac.jp/ja/research/2025/20250205_2
DOI: 未提供
查核範圍：已讀官方報導及產業科學研究所／國際合作者關係；沒有將單分子檢出誇稱成完整定序。

[3] Makusu Tsutsui, Tomoji Kawai. Source Data for voltage-gated nanopores. 2025. official. https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-56052-0/MediaObjects/41467_2025_56052_MOESM6_ESM.xlsx
DOI: 未提供
查核範圍：從原文 HTML 核對 Source Data 連結；未下載、未檢查工作表或另行確認資料再散布授權。

[4] Makusu Tsutsui, Tomoji Kawai. Supplementary Data 1 for voltage-gated nanopores. 2025. official. https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-56052-0/MediaObjects/41467_2025_56052_MOESM3_ESM.xlsx
DOI: 未提供
查核範圍：由原文補充資料列表核對檔案來源，未將連結存在視為已重現或已讀檔。


---

# 全球湖面季節性：遙測融合如何改變長期趨勢的解讀？

Global Lake Seasonality: Multisensor Fusion and Scale-aware Attribution

學門：X04, E03, M06, X02
機構：Tsinghua University
關係：原文與清華水利系官方新聞確認李洛祺、龍笛、王一鳴屬北京清華大學水利系及相關水科學實驗室；龍笛為通訊作者。R. Iestyn Woolway 屬 Bangor University，為合作單位而非清華分支。
機構 ni2026-008：原文與清華水利系官方新聞確認李洛祺、龍笛、王一鳴屬北京清華大學水利系及相關水科學實驗室；龍笛為通訊作者。R. Iestyn Woolway 屬 Bangor University，為合作單位而非清華分支。 [1](<https://www.nature.com/articles/s41586-025-09046-3>) [2](<https://www.civil.tsinghua.edu.cn/he/info/1043/2239.htm>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

融合模型補出的高頻湖面變化，如何在標籤依賴、結冰遮罩及時間尺度選擇下仍能支持「季節性主導」的可檢查統計命題？

單一衛星常在時間頻率和空間細節間取捨，雲與冰又使觀測缺漏並非隨機。本作融合 MODIS 與 Landsat 衍生的 GSW，將月尺度湖面序列與季節、年際及長期變化相接。導讀保留作者資料欄位的實際定義，不把季節指標誤稱為方差解釋率。

## 前沿意義

科學結論依賴觀測模型與變異量定義。數百萬湖泊的連續性改善帶來新統計能力，也要求區分地表面積、儲水量和人為調控的因果機制。

## 先備理論

- 多源遙測、光譜水體分類與空間抽樣
- 季節－趨勢分解、序列自相關及比例檢定
- U-Net、空間注意力與訓練／驗證資料依賴

## 形式系統

```text
D_s = mean_y[sd_month(A_y)] / {mean_y[sd_month(A_y)] + sd_y[mean_month(A_y)]}
```

- A_y 是某湖在年份 y 的月面積；依作者 frozen flags 遮罩。
- 分子為 README 的 mean_seasonal_amplitude，第二項為 annual_means_std。

假設：
- 每年的有效月份與缺漏處理需對齊作者程式；季節不完整的年份可能偏移標準差。
- D_s 為標準差尺度相加後的比例，不是 Var(season)/Var(total)，也不是物理因果貢獻。

D_s>0.5 表示作者定義的年內尺度大於年平均的跨年尺度；不代表湖泊不受長期氣候變化影響。

## 核心理論推導

### 1. 先把觀測與歷史先驗分開

```text
x_t=(MODIS_t[6 bands],GSW_occurrence,GSW_recurrence)
```

U-Net 融合高頻光譜與高解析歷史水體資訊；歷史先驗不能被誤讀為當月直接觀測。 [1](<https://www.nature.com/articles/s41586-025-09046-3>)

成立條件：架構與輸入由公開延伸圖核對；未取得全部訓練超參數。

### 2. 從像素判定轉成湖面估計

```text
A_l(t)=Σ_{p∈polygon_l} a_p · 1{water_p(t)}
```

固定湖泊邊界、合併重疊規則和像素面積，再與 GSW 有效像素比較 precision／recall。 [1](<https://www.nature.com/articles/s41586-025-09046-3>) [4](<https://zenodo.org/records/15536395/files/README.md?download=1>)

成立條件：投影與像素面積、同月不同日期、共享標籤使誤差不是獨立白雜訊。

### 3. 遮罩後分開年內與跨年尺度

```text
s̄=mean_y(sd_month A_y)；s_a=sd_y(mean_month A_y)
```

作者資料旗標要求排除凍結月份，避免把結冰誤當乾涸；分別計算年內和年平均的跨年變化。 [4](<https://zenodo.org/records/15536395/files/README.md?download=1>)

成立條件：有效月份不足的處理需用原碼確認；不可自行補零。

### 4. 用作者定義判斷季節主導

```text
D_s=s̄/(s̄+s_a)；dominant ⇔ D_s>0.5
```

分別依湖數與面積彙整，不將比例當成正交方差分解；分母為零時需明列規則。 [4](<https://zenodo.org/records/15536395/files/README.md?download=1>) [1](<https://www.nature.com/articles/s41586-025-09046-3>)

成立條件：標準差相加的指標不具有變異數可加性的意義。

### 5. 將極端偏離與長期變化置於同量綱

```text
E_low=d_min/(|d_min|+23|b_STL|+s̄)
```

README 用低水極端相對年平均的負偏離 d_min，與 23 年趨勢量及平均季節尺度比較，保留負號表乾化。 [4](<https://zenodo.org/records/15536395/files/README.md?download=1>)

成立條件：單位均為面積；極端旗標門檻仍須原正文／程式確認，不能以任意分位數替代。

### 6. 比較頻率而非只比事件數

```text
Δf=n₂/N₂−n₁/N₁
```

比較 2001–2011 與 2013–2023 的有效觀測頻率；README 記載 proportions z-test，序列相依是額外敏感度問題。 [4](<https://zenodo.org/records/15536395/files/README.md?download=1>)

成立條件：相鄰月份不一定獨立，編輯建議再做區塊重抽樣；未稱原文已採用。

## 證據與結果

原文報告 2001–2023 年約 140 萬湖泊月序列，對 GSW 的流域中位使用者／生產者精度為 93%／96%。 [1](<https://www.nature.com/articles/s41586-025-09046-3>)

證據閱讀範圍：abstract
限制：GSW 同時參與模型資料建構，這不是完全獨立真值；雲、冰與月內時點差異仍影響精度。

原文報告季節主導湖泊約占全球湖面積 66%、湖數約六成；作者 README 明定其季節指標由兩個標準差尺度的比值形成。 [1](<https://www.nature.com/articles/s41586-025-09046-3>) [4](<https://zenodo.org/records/15536395/files/README.md?download=1>)

證據閱讀範圍：abstract
限制：面積加權與湖數統計不同；公開 README 能核對指標，但訂閱正文全部方法與 Code Ocean 腳本尚未取得。

## 方法

- 依原文 Extended Data Fig. 9 以六個 MODIS 波段和 GSW occurrence／recurrence 建立八通道輸入。
- 按流域訓練含空間注意力的 U-Net，再建立固定湖泊 ID 的月面積和結冰標記。
- 按作者 README 重算年內／跨年尺度、STL 趨勢欄位及兩時段極端頻率，檢查時間抽樣影響。

## 未解問題

- 使用真正獨立的 Sentinel／現地測量，季節主導比例會如何變動，尤其是先驗中罕見的新水域？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-025-09046-3>) [4](<https://zenodo.org/records/15536395/files/README.md?download=1>)
- 不同結冰月份、極端門檻和時間自相關處理，是否改變小湖與受調控水庫的結論？（編輯延伸提案）[4](<https://zenodo.org/records/15536395/files/README.md?download=1>)

## 重現研究設計：以作者月序列重算季節主導與極端指標

輸入：Zenodo 15536395 v7 的 README、5.5 GB 月序列表與 22.9 GB 分析表；原文引用的版本 DOI 14568609；Code Ocean 2429222；LakeATLAS ID 與 frozen flags。

1. 先固定版本並比較原文引用 DOI 與 v7 差異，只用 README 不足以執行重算。
2. 以可串流方式挑一個流域，再按原規則處理重疊湖泊與結冰月份。
3. 重算 s̄、s_a、D_s，檢查原分析欄位與單位／比例百分數編碼。
4. 重算低水極端相對量與兩時段頻率；核對原極端門檻後才擴大全球彙整。
5. 把不同有效月份與區塊重抽樣列為新增敏感度分析，與原值重現分開。

基線：原文 Fig. 2／Fig. 5 與作者 all_analysis 欄位；同一湖泊、版本、遮罩和統計權重。

診斷：
- 零分母、結冰／缺測、ID 合併、比例與百分數。
- 精度驗證共享 GSW 標籤、時間相依及面積加權。

交付：
- 流域逐湖原值／重算值對照與差異。
- 版本／遮罩／估計量定義及敏感度報告。

計算資源：分塊 CSV 重分析可用 CPU 與數十 GB 磁碟；完整遙測融合訓練需要 GEE、HPC 及更大量影像，非筆電直接重跑。
範圍：已歸檔 CC-BY-4.0 README，未下載兩個大型 CSV；訂閱全文及 Code Ocean 未完整取得，不能宣稱方法鏈已全部重現。
預期用途：預期產出與原圖／原表對照的數值、版本和差異報告；目前只完成來源閱讀及指定小檔歸檔，未執行原始研究重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-009/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.civil.tsinghua.edu.cn/he/info/1043/2239.htm>) 確認清華水利系作者與合作方。
- [1](<https://www.nature.com/articles/s41586-025-09046-3>) 讀摘要、延伸圖與資料版本聲明。
- [3](<https://zenodo.org/records/15536395>) 固定可追溯版本及下載大小。
- [4](<https://zenodo.org/records/15536395/files/README.md?download=1>) 核對每個統計量的實際欄位公式。
- [5](<https://codeocean.com/capsule/2429222/tree>) 後續取得腳本後確認遮罩與極端門檻。

## 參考文獻

[1] Luoqi Li, Di Long, Yiming Wang, R. Iestyn Woolway. Global dominance of seasonality in shaping lake-surface-extent dynamics. 2025. peer-reviewed. https://www.nature.com/articles/s41586-025-09046-3
DOI: 10.1038/s41586-025-09046-3
查核範圍：已讀摘要、Extended Data Fig. 1–10、作者隸屬與資料程式聲明；HTML 明示訂閱正文，未讀完整正文方法，不標全文結果。

[2] 清華大學水利水電工程系. 水利系龙笛教授团队揭示全球百万湖泊水域面积的多尺度动态与季节性主导机制. 2025. official. https://www.civil.tsinghua.edu.cn/he/info/1043/2239.htm
DOI: 未提供
查核範圍：直接閱讀官方全文與第一／通訊作者、Bangor 合作關係。

[3] Luoqi Li, Di Long, Yiming Wang, R. Iestyn Woolway. Global dominance of seasonality in shaping lake-surface-extent dynamics — dataset v7. 2025. official. https://zenodo.org/records/15536395
DOI: 10.5281/zenodo.15536395
查核範圍：已讀 v7 登錄，HTML 授權為 CC-BY-4.0；技術建立日期 2025-05-28，頁面 publication date 為 2025-01-07，不混稱同一天。未下載大型 CSV。

[4] Luoqi Li, Di Long, Yiming Wang, R. Iestyn Woolway. README: monthly lake surface extent and analysis column definitions. 2025. official. https://zenodo.org/records/15536395/files/README.md?download=1
DOI: 未提供
查核範圍：已下載未修改的 15,155 bytes README、讀取公式與 frozen flags 說明，SHA-256 和 CC-BY-4.0 記入 manifest。

[5] Luoqi Li, Di Long. Author analysis capsule for global lake surface extent. 頁面未標年份. official. https://codeocean.com/capsule/2429222/tree
DOI: 未提供
查核範圍：由原文 Code availability 核對入口；直接工具存取 403，未讀腳本、未確認其獨立授權。


---

# SMRTnet：不輸入 RNA 三級結構時，分子互作預測還能辨識什麼？

SMRTnet: Multimodal RNA–Small-Molecule Prediction without Tertiary-Structure Inputs

學門：X02, C06, L02, M06
機構：Peking University (PKU)
關係：本篇為北京清華大學張強鋒與北京大學汪陽明團隊合作；汪陽明是共同通訊作者，原文列北大未來技術學院分子醫學研究所、基因功能與調控實驗室及 BEACON。多位第一作者屬清華，不將北大合著寫成北大單獨主導。
機構 ni2026-006：本篇為北京清華大學張強鋒與北京大學汪陽明團隊合作；汪陽明是共同通訊作者，原文列北大未來技術學院分子醫學研究所、基因功能與調控實驗室及 BEACON。多位第一作者屬清華，不將北大合著寫成北大單獨主導。 [1](<https://www.nature.com/articles/s41587-025-02942-z>) [2](<https://www.life.tsinghua.edu.cn/info/1131/7335.htm>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

以 31 nt 局部視窗與隨機負配對訓練的分類器，如何在未見小分子、未知 RNA 構形及實際篩選基率下保持可用排序，而不把分數誤當結合常數？

SMRTnet 以 RNA 序列及二級結構、分子 SMILES 和圖結構整合互作訊號。它省去推論時的 RNA 三維輸入，但訓練標籤仍來自 PDB 複合體；必須區分資料來源、分類分數、物理親和力及細胞內功能。

## 前沿意義

研究把序列語言模型和局部結構資訊接到互作與實驗驗證，但真正難點是冷啟動泛化、負樣本定義及跨尺度證據；高 auROC 不保證新的 RNA／化學空間皆有效。

## 先備理論

- RNA 二級結構與構形族群、配體結合熱力學
- Transformer、圖注意力與跨模態表示
- 類別不平衡、冷啟動切分及分類校準

## 形式系統

```text
p=σ(FC(MDF(h_Rseq,h_Rstruct,h_Mseq,h_Mgraph)))；score_final=medianₖ pₖ
```

- RNA 分支使用 RNASwan-seq 與 CNN–ResNet；分子分支使用 MoLFormer 與 GAT。
- MDF 結合 co-attention／self-attention；k 為五折模型，輸出是互作分類分數。

假設：
- 輸入二級結構及 canonical SMILES 合法；31 nt 視窗無法表示所有長程三級接觸。
- 隨機配對負例只排除已知互作，不代表每一對都被實驗證實不結合。

不需三級結構作推論輸入，不等於不使用結構資料訓練；sigmoid 分數不是 Kd 或自由能。

## 核心理論推導

### 1. 把結構資料轉成有邊界的標籤

```text
dataset={(RNA_fragment₃₁,secondary,ligand,y)}
```

先由 PDB 提取接觸正例，再生成排除已知互作的負配對，標記究竟是已觀測互作還是未觀測配對。 [1](<https://www.nature.com/articles/s41587-025-02942-z>) [3](<https://github.com/Yuhan-Fei/SMRTnet>)

成立條件：資料標籤不是所有溶液條件下的普遍結合真值。

### 2. 各模態保留不同歸納偏好

```text
h_R=(LM_R(x),CNN_Res(x,bracket))；h_M=(LM_M(SMILES),GAT(graph))
```

序列分支提供上下文，結構分支提供配對／原子鄰接；七種消融用來檢查增益來自何處。 [1](<https://www.nature.com/articles/s41587-025-02942-z>) [3](<https://github.com/Yuhan-Fei/SMRTnet>)

成立條件：模型多一個分支不自動證明學到因果物理，須對齊容量與訓練。

### 3. 跨注意力整合再產生分數

```text
Attention(Q,K,V)=softmax(QKᵀ/√d)V；p=σ(logit)
```

原文 MDF 逐步整合 RNA－分子互作表示，再以分類解碼；此式表述標準注意力核心，不代替所有 MDF 層。 [1](<https://www.nature.com/articles/s41587-025-02942-z>) [3](<https://github.com/Yuhan-Fei/SMRTnet>)

成立條件：attention 熱點屬模型歸因，不能獨立當作原子接觸測量。

### 4. 把泛化主張限制在切分單位

```text
ligands_train ∩ ligands_test = ∅；p_final=median(p₁,…,p₅)
```

依原文小分子切分與五折集成重建評估；另外區分 RNA 家族及分子骨架相似性。 [1](<https://www.nature.com/articles/s41587-025-02942-z>)

成立條件：後兩種更嚴格切分屬編輯提出的壓力測試，不能誤稱原文均已完成。

### 5. 以適合篩選的閾值評估

```text
F₀.₅=1.25·precision·recall/(0.25·precision+recall)
```

原文以 F0.5 選分類閾值；在稀少命中情境需同報 precision-recall 與候選選取規則。 [1](<https://www.nature.com/articles/s41587-025-02942-z>)

成立條件：F0.5 偏重 precision，但分數基率改變會影響 PPV，不能把測試比例直接當篩選比例。

### 6. 讓構形與實驗驗證檢查解釋

```text
prediction → MST binding → site perturbation → cellular readout
```

以 loop／序列變體及結合實測檢驗模型位點，再將細胞讀值置於更下游的獨立證據層級。 [1](<https://www.nature.com/articles/s41587-025-02942-z>)

成立條件：二級結構預測與實驗構形未必一致；相關排序不等於所有機制已確認。

## 證據與結果

作者由 1,061 個 PDB 複合體建構 8,672 組 RNA 片段－分子正例，採 ligand-based split；五折不同正負比例的 auROC 約 0.830–0.844。 [1](<https://www.nature.com/articles/s41587-025-02942-z>)

證據閱讀範圍：full-text
限制：未見 ligand 不等於未見化學骨架或 RNA 家族；隨機負例及同源局部片段可使外推較容易。

對十個 RNA 標的、7,350 分子庫的預測後實驗驗證得到 40 個 nM 至 μM 親和力命中；MYC IRES 案例另做結合與細胞表型檢查。 [1](<https://www.nature.com/articles/s41587-025-02942-z>)

證據閱讀範圍：full-text
限制：命中數只對所測清單成立；蛋白下降／細胞表型並非已證明唯一 RNA on-target 機制，更不是臨床療效。

## 方法

- 以 RNA 語言與二級結構分支、分子語言與圖分支進行互補特徵學習及模態消融。
- 依小分子隔離訓練／驗證／測試，改變負樣本比例與種子，採五折中位數集成。
- 以原文基準、位點／loop 突變及 MST 實測階段檢查排序、局部解釋與結合證據。

## 未解問題

- 以 RNA 家族與小分子骨架同時隔離測試時，哪些模態仍提供增益，是否需要重新校準？（編輯延伸提案）[1](<https://www.nature.com/articles/s41587-025-02942-z>) [3](<https://github.com/Yuhan-Fei/SMRTnet>)
- 若同一 RNA 的多個構形及離子條件改變，可否以構形加權預測替代單一二級結構，並用結合實測分辨？（編輯延伸提案）[1](<https://www.nature.com/articles/s41587-025-02942-z>)

## 重現研究設計：固定原碼與資料切分重算互作分類及消融

輸入：作者 SMRTnet repo、data 目錄、原文 Supplementary Tables 1–6、Zenodo 14715564 權重及 14986116 原始 PDB 資料；固定各模型與 tokenization 版本。

1. 核對已保存 commit 3bb10428207cafcefa860defdd8e72cd5ea47988 與期刊使用版本的差異；保存資料 hash 及授權。
2. 先執行作者小基準推論，確認 31 nt 視窗、二級結構和分子圖預處理一致。
3. 依原 ligand split／五折與負例比例重算 auROC、PR、F0.5 閾值及集成分數，禁止在測試集調閾值。
4. 重跑原模態消融後，再將骨架／RNA 家族隔離測試明列為新增分析。
5. 將候選名單與 MST 結果逐筆配對；計算重現不替代新實驗。

基線：原文 Fig. 2、原負例比例和七種消融；比較方法應用同一可用輸入與測試清單。

診斷：
- 同源／化學骨架洩漏、負例定義、token 與視窗聚合。
- 基率改變、集成／單模型差異、校準及測試集閾值洩漏。

交付：
- 逐項原值／重算值與資料切分版本表。
- 消融、冷啟動壓力測試及實驗對照清單。

計算資源：少量推論需依作者依賴及權重配置 RAM／GPU；完整 RNA 語言預訓練使用大規模序列與 GPU，不由小型 model.py 歸檔完成。
範圍：已保存 MIT model.py 與 LICENSE，未下載全部權重／資料或執行模型；第三方資料授權不由程式 MIT 自動涵蓋。
預期用途：預期產出與原圖／原表對照的數值、版本和差異報告；目前只完成來源閱讀及指定小檔歸檔，未執行原始研究重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-010/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.life.tsinghua.edu.cn/info/1131/7335.htm>) 確認清華／北大共同通訊與第一作者關係。
- [1](<https://www.nature.com/articles/s41587-025-02942-z>) 先讀標籤、切分、模態消融，再讀結合與細胞證據。
- [3](<https://github.com/Yuhan-Fei/SMRTnet>) 核對模型與輸入規則，不執行不明依賴。
- [4](<https://github.com/Yuhan-Fei/SMRTnet/tree/main/data>) 區別處理後資料、原始 PDB 與權重的存放位置。

## 參考文獻

[1] Yuhan Fei, Pengfei Wang, Jiasheng Zhang, Xinyue Shan, Zilin Cai, Jianbo Ma, Yangming Wang, Qiangfeng Cliff Zhang. Predicting small molecule–RNA interactions without RNA tertiary structures. 2026. peer-reviewed. https://www.nature.com/articles/s41587-025-02942-z
DOI: 10.1038/s41587-025-02942-z
查核範圍：已讀公開 HTML 結果、架構／資料切分方法、作者隸屬及資料程式聲明。2026-01-07 更新是致謝增補；未逐項重算全部附錄。

[2] 清華大學生命科學學院. 生命学院张强锋和合作者开发SMRTnet：一种不依赖RNA三维结构的靶向RNA小分子药物发现的人工智能方法. 2026. official. https://www.life.tsinghua.edu.cn/info/1131/7335.htm
DOI: 未提供
查核範圍：官方共同研究報導，明列北大未來技術學院汪陽明為共同通訊；並非北大網站，北大歷史隸屬另核對原文。

[3] Yuhan Fei, Pengfei Wang, Jiasheng Zhang. SMRTnet author code and model implementation. 頁面未標年份. official. https://github.com/Yuhan-Fei/SMRTnet
DOI: 未提供
查核範圍：直接讀 README 與 MIT LICENSE，下載固定 commit 的 model.py／LICENSE；未執行程式，現行 commit 不冒稱就是發表快照。

[4] SMRTnet authors. SMRTnet processed interaction datasets. 頁面未標年份. official. https://github.com/Yuhan-Fei/SMRTnet/tree/main/data
DOI: 未提供
查核範圍：原文及作者 repo 核對處理後資料入口；原始資料另指向 Zenodo 14986116，權重指向 14715564。此次未下載全部資料，也未將 code license 視為第三方資料的統一授權。
