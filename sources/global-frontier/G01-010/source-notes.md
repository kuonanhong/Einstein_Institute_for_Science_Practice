# G01-010 自寫來源筆記

查驗日：2026-11-23。以下為本專案研究筆記，非論文全文或翻譯。

本篇為北京清華大學張強鋒與北京大學汪陽明團隊合作；汪陽明是共同通訊作者，原文列北大未來技術學院分子醫學研究所、基因功能與調控實驗室及 BEACON。多位第一作者屬清華，不將北大合著寫成北大單獨主導。

## 閱讀與存取紀錄

- [Predicting small molecule–RNA interactions without RNA tertiary structures](https://www.nature.com/articles/s41587-025-02942-z)：已讀公開 HTML 結果、架構／資料切分方法、作者隸屬及資料程式聲明。2026-01-07 更新是致謝增補；未逐項重算全部附錄。
- [生命学院张强锋和合作者开发SMRTnet：一种不依赖RNA三维结构的靶向RNA小分子药物发现的人工智能方法](https://www.life.tsinghua.edu.cn/info/1131/7335.htm)：官方共同研究報導，明列北大未來技術學院汪陽明為共同通訊；並非北大網站，北大歷史隸屬另核對原文。
- [SMRTnet author code and model implementation](https://github.com/Yuhan-Fei/SMRTnet)：直接讀 README 與 MIT LICENSE，下載固定 commit 的 model.py／LICENSE；未執行程式，現行 commit 不冒稱就是發表快照。
- [SMRTnet processed interaction datasets](https://github.com/Yuhan-Fei/SMRTnet/tree/main/data)：原文及作者 repo 核對處理後資料入口；原始資料另指向 Zenodo 14986116，權重指向 14715564。此次未下載全部資料，也未將 code license 視為第三方資料的統一授權。

## 已保存材料

- `model.py`：MIT；SHA-256 `fe3a07c107e40ae511bce4b6863416dd3a408572100a02997333b36ee2fac028`。SMRTnet 作者模型定義，固定 commit，未修改未執行。
- `LICENSE`：MIT；SHA-256 `86a81ab83ebe9dc73f4b657a13c2d330880461b3943d06f288bf0dc8ff3e3cce`。原程式授權與作者署名，與 model.py 同 commit。

## 待完成的驗證

已保存 MIT model.py 與 LICENSE，未下載全部權重／資料或執行模型；第三方資料授權不由程式 MIT 自動涵蓋。

預期產出與原圖／原表對照的數值、版本和差異報告；目前只完成來源閱讀及指定小檔歸檔，未執行原始研究重現。
