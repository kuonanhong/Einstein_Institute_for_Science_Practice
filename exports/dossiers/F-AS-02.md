# 近紅外聚合物光催化：帶隙、載子壽命與產氫效率的取捨

NIR polymer photocatalysis: bandgap, carrier kinetics and fair efficiency comparisons

學門：C03, C04, C05, X06
機構：Academia Sinica｜中央研究院
關係：2024論文由清華大學Ho-Hsiu Chou（周鶴修）為通訊作者；中研院原分所Kuei-Hsien Chen與化學所Chen-Hsiung Hung等合著，另有臺大及國際團隊。2025比較讀物由KAUST等主導，不列作中研院成果。

狀態：研究導讀，尚未重現
查核：2026-11-22

## 研究問題

改變連接基後提升的產氫量，主要由吸光、激子分離、長程輸運還是界面電荷轉移造成？在吸收光子數、粒徑及助催化劑負載一致時，排序是否維持？

縮小共軛聚合物帶隙能擴展近紅外吸收，卻常加速載子復合。本題研究2024年以π連接基調控聚合物點的電荷分離策略，並與2025年雙纜聚合物機制比較，練習把光譜、理論計算與產氫數據串成可被質疑的證據鏈。

## 前沿意義

材料設計正從單純延伸吸收波段，走向控制電子耦合與載子動力學。難題是瞬態吸收的長壽命成分未必都能參與反應，質量正規化速率也可能受光遮蔽或懸浮狀態影響；機制論證必須跨多種量測一致。

## 先備理論

- 激子、電荷轉移態及Marcus電子轉移理論
- 飛秒瞬態吸收與全域動力學擬合
- DFT／TD-DFT及電子耦合
- 光子通量、量子產率與反應速率不確定度

## 形式系統

```text
AQY = 2N(H₂)/N(incident photons) ×100%；dN_CT/dt = k_sep N_ex − (k_rec+k_use)N_CT
```

- N_ex：激發態數量；N_CT：可轉移電荷族群
- k_sep、k_rec、k_use：分離、復合與有效利用速率
- AQY使用入射光子；吸收光子的內量子產率是另一指標

假設：
- 動力學式是本導讀的最小機制模型，不能只靠單波長衰減曲線唯一辨認所有速率。
- 單色光近似與有效照射面積必須清楚；寬頻實驗應積分光譜光子通量。
- 每個H₂需兩個電子；產氫半反應使用犧牲劑，不等於整體水分解。

應同時校正吸收、散射與反應條件，並報告參數可識別性。較長壽命、較高AQY與較高總產量回答的是不同問題。

## 證據與結果

2024研究以ITIC／BTIC系列及不同π連接基比較，PITIC-ThF在指定條件下報告可見光279 μmol/h、近紅外20.5 μmol/h，700 nm AQY為4.76%。 [1](<https://tpsbl.nsrrc.org.tw/userdata/upload/13A/pub/13.pdf>)

證據閱讀範圍：full-text
限制：不同波段光源及照度不同，不能直接以兩個速率相除當光譜效率；也不能將μmol/h誤寫成每克速率。

實驗使用抗壞血酸犧牲劑及Pt助催化條件；作者以瞬態吸收、電子耦合計算等討論ThF促進電荷分離。 [1](<https://tpsbl.nsrrc.org.tw/userdata/upload/13A/pub/13.pdf>) [2](<https://www.chem.sinica.edu.tw/result_list.php>)

證據閱讀範圍：full-text
限制：不是完全不含金屬的反應系統，也未證明無犧牲劑的整體水分解。

2025比較讀物提出雙纜聚合物兼顧近紅外吸收與長壽命自由載子的另一條設計路徑。 [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12588297/>)

證據閱讀範圍：abstract
限制：不同研究的光源、介質與負載需先對齊，不能直接以報告速率建立優劣排行榜。

## 方法

- 以系列分子結構及電子耦合計算提出機制，再以多波長瞬態吸收交叉核對。
- 同時比較粒徑、吸收光譜、助催化劑及表面活性劑條件，排除形態與界面的混淆。
- 將產氫校準、照射面積與光子通量的不確定度傳入AQY，區分裝置產量與材料內在效率。

## 未解問題

- 在同等吸收光子與Pt負載下，ThF連接基與雙纜側鏈設計的機制差異能否被唯一辨認？（編輯延伸提案）[1](<https://tpsbl.nsrrc.org.tw/userdata/upload/13A/pub/13.pdf>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12588297/>)
- 如何從犧牲劑產氫推進到整體水分解並維持穩定性？（來源提出）[1](<https://tpsbl.nsrrc.org.tw/userdata/upload/13A/pub/13.pdf>)

## 重現研究設計：原始圖表的效率單位與載子動力學再分析

輸入：2024論文及其Source Data／補充資訊；取得後記錄版本。另整理2025比較論文的條件表，不混併原始資料。

1. 建立每組樣品的材料量、光源、濾光、照射面積、介質及助催化劑欄位。
2. 將總產量、質量速率與AQY分開計算，重建量綱並傳播校準誤差。
3. 若取得瞬態吸收原始數據，以共同儀器響應函數比較少參數與多參數模型。
4. 檢查殘差、參數區間及替代模型，避免為每個指數項指定唯一物種。
5. 對光子通量與吸收比例作敏感度分析，報告材料排名是否改變。

基線：同系列Ph／Th連接基與不同界面條件；跨論文比較先列不可比條件。

診斷：
- μmol/h與μmol g⁻¹ h⁻¹不混用
- 入射／吸收光子區別
- 儀器響應與時間零點
- 參數共線性
- 犧牲劑及Pt條件標記

交付：
- 條件與單位對照表
- 重算AQY及誤差傳播
- 動力學模型比較與機制證據矩陣

計算資源：表格與光譜再擬合可用一般電腦；完整DFT需研究軟體與工作站，未列為此次已執行項目。
範圍：公開數據再分析；不宣稱已合成材料、測得產氫或完成整體水分解。
預期用途：預計分辨可重算的效率與依模型推論的機制；若原始數據不可取得，停在圖表層級並標示限制。

## 閱讀次序

- [2](<https://www.chem.sinica.edu.tw/result_list.php>) 核對中研院合著線索；書目數字以原始論文為準。
- [1](<https://tpsbl.nsrrc.org.tw/userdata/upload/13A/pub/13.pdf>) 精讀圖3、瞬態吸收、方法與犧牲劑限制。
- [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12588297/>) 比較2025另一路徑，提出公平機制對照而非跨條件排名。

## 參考文獻

[1] Mohamed Hammad Elsayed, Mohamed Abdellah, Ahmed Zaki Alhakemy, Chen-Hsiung Hung, Kuei-Hsien Chen, Ho-Hsiu Chou, et al.. Overcoming small-bandgap charge recombination in visible and NIR-light-driven hydrogen evolution by engineering the polymer photocatalyst structure. 2024. peer-reviewed. https://tpsbl.nsrrc.org.tw/userdata/upload/13A/pub/13.pdf
DOI: 10.1038/s41467-024-45085-6
查核範圍：NSRRC官方站所存原論文全文：讀摘要、圖3、方法、計算與資料聲明。

[2] Institute of Chemistry, Academia Sinica. Institute of Chemistry, Academia Sinica — Research Results. 2024. official. https://www.chem.sinica.edu.tw/result_list.php
DOI: 未提供
查核範圍：核對Hung合著及論文DOI；清單誤列文章號4032，原刊為15:707，採原刊。

[3] Yunzhi Wang, Partha Maity, Yinglu Jia, Huabin Zhang, et al.. Intrinsically charge-generating polymers with long-lived free carriers for efficient photon-to-hydrogen conversion. 2025. peer-reviewed. https://pmc.ncbi.nlm.nih.gov/articles/PMC12588297/
DOI: 10.1126/sciadv.aea4191
查核範圍：核對摘要、書目及作者機構；KAUST等合作研究，非中研院成果。頁面直接存取偶遇驗證。
