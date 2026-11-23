# G01 歐洲三校研究導讀稽核

查核日期：2026-11-23。範圍為 G01-004、005、006；原始結果均尚未重現。

## 機構與論文

- **G01-004，IP Paris／LOA**：原文第一頁列 Sébastien Corde 的 SLAC 與 LOA（ENSTA、CNRS、École Polytechnique、Institut Polytechnique de Paris）雙隸屬。IP Paris 研究入口與 LOA UPX 官方名單交叉核對；僅描述合作，不稱巴黎主導，不新增排名。期刊日期 2025-11-28；Zenodo v1 日期 2025-10-03。
- **G01-005，TUM ni2026-083**：TUM 作者網站期刊 PDF 第一頁核對 Sander、Milbradt、Wille、Mendl 隸屬；官方人員頁確認 Sander。已讀算法與誤差、sampling MPS、千站點基準及資料聲明。千站點 χ=4、N=100、Δt=0.5、約 7.5 小時為作者指定基準，不能外推。
- **G01-006，LMU ni2026-105**：原文以 Schlömer、Grusdt、Bloch 的明列 LMU 隸屬映射；Bourgund／Hilker 的 MPQ、MCQST 關係沒有改寫成 LMU 教員。期刊 PDF 顯示 2025-01-01 線上發表，卷期為 2025-01-02；官方新聞為 2025-01-17，三者不混。

## 方法證據邊界

004 的能譜是量測、發射度由輸運擬合、峰值電流由模型反演；不把三者列成同等直接觀測。高能 shot 與最佳發射度 shot 不必相同。圖 2b 以 10 GeV 為驅動束最大能量損失，transformer ratio 與總能量效率分開。PIC 曾調整注入宏粒子電荷，不宣稱全程無調參。

005 的算符分裂局部 O(Δt³) 與固定總時間全域誤差分開；N⁻¹ᐟ² 不消除 TDVP 投影偏差。導讀的 p_m 為一階說明式，實際 TJM 按耗散層範數處理。保存的 main commit 是查核快照，不宣稱等同論文程式版本。

006 的 string 式標明未正規化核心、三點式標明一般 cumulant，沒有冒稱直接等於作者已正規化圖值。超交換的二階式要求遠離 U≈Δ 共振。2023 理論的低溫條紋相與 2025 實驗個別短條紋分開；未聲稱觀測超導或熱力學長程序。

## 已保存外部來源

- `sources/global-frontier/G01-004/`：Zenodo API metadata.license.id 為 cc-by-4.0；保存圖 2b HDF5（7,232 bytes）、MATLAB 腳本（3,027 bytes）、README（330 bytes）。已閱讀腳本欄位及飽和旗標處理。OSIRIS／QPAD 另需 consortium 授權，沒有保存其程式。
- `sources/global-frontier/G01-005/`：MIT 專案 commit `d08b984431880085e7c8ef9afa03c2b1748276af`，保存 `analog_tjm.py`（18,526 bytes）與 `LICENSE`（1,096 bytes）。完整論文數值資料依原文須向作者合理請求。
- `sources/global-frontier/G01-006/`：期刊 CC-BY-4.0 隨文 Source Data Fig.4（14,409 bytes）；主文授權包括未另標排除的材料，下載檔與來源頁未見獨立排除聲明。已查 ZIP/XML，三工作表為 Fig 4a、Fig 4a inset、Fig 4b；未執行數值分析。完整快照與分析程式仍須申請。

三份 manifest 均保存原 URL、授權、SHA-256 及說明。`source-notes.md` 為自寫查閱筆記，不計為外部下載。沒有保存論文全文。

## 有限驗證

JSON 可解析；每篇六步推導、四來源、兩結果、兩問題。所有內部 sourceIds 可解析，TUM／LMU 名稱與既有名冊吻合；IP Paris IDs 空陣列保留榜外補充定位。六個外部檔案 SHA-256 全數重新計算吻合。本輪沒有執行任何作者分析程式，也沒有報告重現成功。
