# 愛因斯坦理科實踐學院 · 全球前沿研究與 GitHub 發布版

Einstein Science Academy — Frontiers of Science · **4.11.0 / 2026-12-06**

以原始論文、核心推導、未解問題及可執行實作建立理學知識體系。網站、研究資料、實作紀錄與匯出文件由同一批來源建置。

## 小郭論文影音導讀

[觀看全部 53 部影片](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/videos) · [小郭知識卡](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards) · [製作與核對方法](docs/lecture-production.md)

第十輯每篇一部，共約 3 小時 22 分鐘。影片使用中文合成旁白和繁體中文字幕，配合原始論文的問題、公式、成立條件與核算結果逐步講解。可直接跳到推導或自我測驗，另有逐字稿和字幕可下載。知識卡 ZIP 收錄文字與影片連結，完整離線網站另含 MP4。

可從[衛星甲烷盲測](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-018)、[三維量子糾錯碼](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-043)或[冰川流速重擬](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-052)開始。

## 第十輯 · 53 篇博士級論文導讀

[線上閱讀與七組跨論文討論](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/global/G10) · [閱讀清單](exports/global-G10-papers.csv) · [逐篇來源與引用位置](exports/global-G10-sources.csv) · [全輯 Markdown](exports/global-G10.md) · [小郭知識卡](exports/xiaoguo-knowledge-cards.zip)

本輯新增 53 篇不同主論文，涵蓋指定九校、蘇黎世聯邦理工與劍橋。依收錄版本計，2026 年有 34 篇、2025 年有 16 篇、2024 年有 3 篇。共整理 270 步推導、258 筆逐篇來源紀錄、106 個未解或延伸問題，以及 53 張自測卡。全站累計 261 份研究檔案，含 184 篇全球前沿導讀與 138 張網頁知識卡。

### 從三篇可以動手檢查的研究開始

1. [史丹佛參與的甲烷衛星盲測](exports/dossiers/G10-018.md)把成功辨識、漏報、雲遮與缺測分開。先寫出分母，再問衛星能在多少次排放時提供可用判讀。
2. [慕尼黑工業大學參與的奈米管研究](exports/dossiers/G10-007.md)提供 11 列相干時間。改變納入的擬合條件，檢查斜率和延長倍率各自回答什麼問題。
3. [蘇黎世聯邦理工參與的冰川研究](exports/dossiers/G10-052.md)附[獨立重擬程式](sources/global-frontier/G10-052/refit.R)。圖 1 的數量和面積占比吻合，圖 4a 的兩項流速係數仍有差距。公開資料缺少原篩選需要的兩個像素計數欄位。

每篇附可執行的局部核算或教學算例。來源紀錄包含同一研究的不同版本、機構署名、延伸論文與資料程式，依用途分列。各篇已查讀和已執行的範圍見[方法說明](docs/global-frontier-methodology.md)。

## 第九輯 · 55 篇博士級論文導讀

本輯新增 55 篇主論文、278 步推導、235 筆逐篇來源紀錄、110 個未解或延伸問題與 55 張自測卡。45 篇主論文發表於 2024–2026 年。每篇附一支已執行的 Python 程式，核算範圍列在各篇「數值核對」中。全站累計 208 份研究檔案，含 131 篇全球前沿導讀與 85 張知識卡。

[線上選讀第九輯](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/global/G09) · [55 篇閱讀清單](exports/global-G09-papers.csv) · [235 筆來源與引用位置](exports/global-G09-sources.csv) · [本輯完整導讀](exports/global-G09.md) · [下載全站知識卡](exports/xiaoguo-knowledge-cards.zip)

史丹佛、加州大學柏克萊分校、東京、大阪、北京清華各 6 篇。巴黎理工、慕尼黑工業大學、慕尼黑大學及北京大學各 5 篇。另收錄牛津、劍橋、約翰霍普金斯、亞利桑那大學與加州理工參與的五篇國際合作研究。可在網頁依主機構、作者、關鍵字或 DOI 選讀。

### 三組可接續閱讀的問題

- **觀測如何修正舊結論？** 先從[北京大學的三條候選譜線](exports/dossiers/G09-046.md)反推紅移，再用[牛津與 JADES 的多線結果](exports/dossiers/G09-050.md)預測同一條碳線應落在哪個波長。
- **距離標定如何影響宇宙膨脹率？** 比較 [Planck 聲學角尺度](exports/dossiers/G09-051.md)與[韋伯的造父變星測光](exports/dossiers/G09-052.md)，列出兩條推論各自需要的獨立校準量。
- **時間序列中的鄰近如何定義？** 依次比較 [Autoformer 的延遲](exports/dossiers/G09-042.md)、[TimesNet 的週期折疊](exports/dossiers/G09-043.md)及 [iTransformer 的變量注意力](exports/dossiers/G09-044.md)，檢查週期漂移和測站數改變時的限制。

## 小郭知識卡與全球前沿第八輯

四篇研究分別追問一顆行星被遮住時少了多少光、海底測站在花蓮地震後上升多少、哪一種鈉固態電解質有完整長循環資料，以及四種五維球排列有什麼可證明的差異。四張研究卡共收錄 25 步推導、23 筆逐篇來源紀錄、8 個未解或延伸問題，每篇都附可重跑的程式。八輯累計 76 篇全球前沿導讀，全站共有 153 篇研究檔案與 30 張小郭研究卡。[閱讀第八輯](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/global/G08) · [小郭研究卡](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards) · [逐篇來源](exports/global-G08-sources.csv) · [下載研究卡](exports/xiaoguo-knowledge-cards.zip)

## 小郭知識卡與全球前沿第七輯

本輯新增七篇博士級導讀與七張小郭研究卡，附 42 步推導、32 筆逐篇來源記錄及 14 個未解或延伸問題。日內瓦大學的巴納德星篇用 149 筆恆星速度量測核對行星週期。蘇黎世大學參與的 GlaMBIE 研究對照兩個十二年間的冰川損失。蘇黎世聯邦理工學院篇從 1,048,576 輪雙端量子量測重建貝爾統計量。其餘四篇追到 CMS 的截面比、牛津團隊的峽灣駐波、洛桑聯邦理工學院的光學壓縮與加州大學聖地牙哥分校的書圖 Ramsey 數。七輯合計 72 篇全球前沿導讀，全站共有 149 篇研究檔案、26 張小郭研究卡。[閱讀第七輯](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/global/G07) · [小郭研究知識卡](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards) · [逐篇來源 CSV](exports/global-G07-sources.csv) · [下載全部研究卡](exports/xiaoguo-knowledge-cards.zip)

## 小郭知識卡與全球前沿第六輯

本輯新增七篇研究、七張知識卡，整理 41 步推導、33 筆逐篇來源與 14 個研究問題。可以從「看到亮環，能知道多少暗物質？」或「為什麼名目 5% 的檢定會得到 5.83% 的錯誤發現率？」讀起，逐步追到研究論文與實際核算的程式。全球前沿六輯合計 65 篇，全站共 142 篇研究檔案，學院研究卡累計 19 張。[閱讀第六輯](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/global/G06) · [小郭研究知識卡](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards) · [逐篇來源 CSV](exports/global-G06-sources.csv) · [下載全部研究卡](exports/xiaoguo-knowledge-cards.zip)

## 小郭知識卡與全球前沿第五輯

新增九家機構的九篇研究，共 51 步推導、41 筆逐篇來源紀錄、18 個研究問題，以及十二張逐題知識卡。其中三張另從華威大學、馬普核物理研究所與 Gaia 的既有導讀整理。卡片有短答、推理、適用條件、自測、數值核對及原始來源，可在學院閱讀，亦可用小郭知識庫的 Markdown 格式下載。五輯合計 58 篇全球前沿導讀，全站 135 篇研究檔案。[閱讀小郭知識卡](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards) · [閱讀第五輯](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/global/G05) · [下載歷輯研究卡](exports/xiaoguo-knowledge-cards.zip) · [逐篇來源 CSV](exports/global-G05-sources.csv)

## 全球前沿第四輯

第四輯新增 14 篇博士級導讀、80 步推導、60 筆逐篇來源記錄與 28 個研究問題。其中 12 篇附已執行的數值核對程式。四輯累計 49 篇全球前沿導讀，第四輯發佈時全站共有 126 篇研究檔案。從華威大學的高維接吻數下界出發，可對讀巴黎理工的最佳運輸映射；在觀測篇，讀者可以從 ESA 公開的 599 筆有效 CCD 位置重估 Gaia BH3 的軌道，再對照黑洞合併訊號對事件視界面積的限制。[閱讀第四輯](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/global/G04) · [第四輯全文](exports/global-G04.md) · [逐篇來源 CSV](exports/global-G04-sources.csv)

## 全球前沿第三輯

第三輯新增 13 篇、72 步推導、57 筆逐篇來源記錄及 26 個研究問題。8 篇附已執行的數值核對程式。收錄九所指定大學、NIST、CERN、紐約大學 Courant 研究所／英屬哥倫比亞大學及 NOAA 參與的研究。每篇附逐步推導、適用條件、未解或延伸問題與原始來源。三輯合計 35 篇全球前沿導讀，第三輯發佈時全站共 112 篇。[閱讀第三輯](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/global/G03) · [下載全文](exports/global-G03.md) · [逐篇來源 CSV](exports/global-G03-sources.csv)

## 全球前沿第二輯

第二輯新增 12 篇博士級導讀，含 65 步推導、57 筆逐篇來源紀錄與 24 個未解或延伸問題。九所指定大學各選一篇，另收勞倫斯柏克萊國家實驗室、CERN 與阿貢國家實驗室參與的合作研究。每篇列出作者隸屬、分步推導、適用假設、結果限制與可檢驗的開放問題。[線上閱讀第二輯](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/global/G02)

- [下載第二輯全文](exports/global-G02.md) 或查閱 [逐篇來源 CSV](exports/global-G02-sources.csv)。每列保留 DOI 或原始網址、查閱範圍、核對日期，以及引用該來源的推導或結果編號。同一論文的不同查閱版本可以分列。
- 有實際數值核對的篇目附 Python 程式、重跑方式與比較結果。KATRIN 案例核對作者資料的事件總數與七組有效觀測時間，緲子磁矩案例核對頻率比與常數換算。

## 已完成的第 1–25 名研究

- **第 1–25 名逐家首輪盤點**：每家至少兩個官方研究單位入口、一篇博士級代表論文、至少四步核心推導、至少兩個未解／延伸問題及具體重現方案。
- **原始結果重現**：已執行三篇公開資料分析，Harvard 與 SEVtras 的指定子結果通過；Berkeley PPI 的原表尚未完全一致，保留實際方法與差異。依作者公開資料重算指定論文圖表／數值，保留目標、容許誤差、實際觀測、程式版本、資料 SHA-256 與授權。詳見 `exports/original-reproductions.json`、`reproductions/README.md`。
- 網頁新增「第 1–25 名逐家研究」與「原始結果重現」。研究目錄可分開篩選 25 份新專題、40 份學門專題與 12 份延伸導讀。
- 25 家是選定研究群的首輪盤點，並非全機構所有成果均已整理。原始結果驗收只涵蓋報告指定範圍。

## 持續保留的內容

- **40 份學門專屬研究檔案**：數學 8、物理 8、化學 6、地球與行星 6、生命科學 6、交叉理學 6。每門至少一份指定原始論文、四步核心推導、兩個未解／延伸問題、重現研究設計。
- 主要專題共 **219 個推導步驟、80 個未解／延伸問題**；全站文獻依 DOI／網址去重並保留來源版本與查閱紀錄。
- **40 個已執行 Python 縮小模型基準**：160 項檢查通過，固定種子同環境執行兩次一致；保留參數、數值、檢查、時間、版本與程式 SHA-256。
- **500 家機構的證據帳冊與 20 批研究路線**：以 Nature Index 2026 自然科學榜（資料年 2025）為固定名冊，實際證據連結與首輪機構盤點分開統計，見機構帳冊。
- **12 份延伸研究導讀**：保留 IAS、MIT、Harvard、中央研究院的原版專題與網址。
- 文獻索引、個別／完整 Markdown、JSON、CSV、LINE 草稿與可獨立下載的實作套件。
- 搜尋、學群／機構篩選、分步推導、實作結果、個人研究筆記與備份。

**每學門完成的是一個前沿切入點，並非該學門全部研究的綜述。縮小模型通過驗收不等於原始論文完整重現；500 家機構的全面研究群盤點尚未完成。** 專題連結與全機構完成分別統計。個人筆記不會自行改寫證據狀態。

## 開啟網站與實作

下載專案或解壓縮發布套件後，開啟 `index.html`。網站不依賴 CDN、外部字型或額外安裝套件；原始文獻連結需網路。也可使用本機伺服器：

```sh
npm run dev
```

開啟 http://127.0.0.1:8765 。個人筆記沿用舊版本機儲存 key；更換網址、瀏覽器或裝置前請匯出備份。

Python 標準函式庫即可重跑縮小模型：

```sh
python3 practices/run_all.py
python3 practices/run_all.py --discipline M01
```

詳見 [實作與可重現性](docs/reproducibility.md)。網站展示已存檔結果，不在瀏覽器執行 Python。

## 維護

網站建置需要 Node.js 20 以上；縮小模型需要 Python 3.9 以上。原始結果重算的實測環境與直接依賴鎖定另見 `reproductions/requirements-tested.txt`：

```sh
npm run reproduce
npm run check
npm test
npm run build
```

原始結果與 PPI 未一致案例另以 `npm run reproduce:original` 重跑。GitHub Pages 工作流程會重跑 40 份標準函式庫縮小基準，並核對已存原始結果的資料及程式雜湊；不會在部署時另安裝科學分析環境。

變更實作後須先重跑；驗證器會拒絕來源雜湊不符的舊結果。建置更新離線 `assets/dataset.js`、`exports/` 與 `dist/`。不要直接編輯生成檔。

| 路徑 | 內容 |
| --- | --- |
| data/complete-math-physics.json | M01–M08、P01–P06 的 14 份專題 |
| data/complete-materials-earth.json | P07–P08、C01–C06、E01–E06 的 14 份專題 |
| data/complete-life-computation.json | L01–L06、X01–X06 的 12 份專題 |
| data/batch01-institutions-*.json | 第 1–25 名官方研究群、範圍與下一輪問題 |
| data/batch01-dossiers-*.json | 25 份機構代表論文與推導 |
| data/global-frontier-*.json | 全球前沿精選 G01 的 10 份新專題 |
| data/global-round2-*.json | 全球前沿第二輯的 12 份研究導讀 |
| data/global-round3-*.json | 全球前沿第三輯的 13 份研究導讀 |
| data/global-round4-*.json | 全球前沿第四輯的 14 份研究導讀 |
| sources/global-frontier/ | 來源清單、有授權的公開材料及本地雜湊 |
| exports/global-frontier.md | 本輪全球前沿研究合輯 |
| exports/global-source-materials.zip | 可獨立下載的來源與研究資料包 |
| reproductions/ | 原始結果重算腳本、公開來源資料、授權及產物 |
| reports/original-reproductions.json | 原始目標、觀測、誤差與資料雜湊驗收 |
| data/frontier-*.json | 原有 12 份延伸導讀 |
| practices/modules/ | 40 個領域專屬縮小模型 |
| reports/practice-results.json | 實際執行紀錄、參數、數值與驗收 |
| exports/frontier-dossiers.md | 76 份全球精選、25 份機構專題、40 份學門專題及 12 份延伸導讀合輯 |
| exports/dossiers/ | 逐篇 Markdown，含推導與實作數值 |
| exports/discipline-research-coverage.csv | 40 學門逐門覆蓋與實作狀態 |
| exports/institution-research-ledger.json | 500 機構進度、作者隸屬及來源證據 |
| exports/research-batches.json | 20 批固定機構清單與進度 |
| exports/research-practices.zip | 可單獨解壓執行的實作套件 |
| docs/research-audit-*.md | 本輪選題、來源核對與內容限制 |

## 發布與來源

指定儲存庫：[kuonanhong/Einstein_Institute_for_Science_Practice](https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice)。網站入口：[愛因斯坦理科實踐學院](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/)。實際發布狀態以該儲存庫 Actions 的部署結果為準。

`.github/workflows/pages.yml` 會在 main 推送後重新執行模型、驗證並建置，部署 `dist/`。先在本機完成資料與網站，再同步 GitHub。詳見 [發布說明](docs/publishing.md)。

LINE 的 TXT／JSONL 是草稿與自訂內容交換格式，目標帳號 [郭南宏（官方帳號） @530pgchc](https://line.me/R/ti/p/@530pgchc)；尚未匯入或發送。

- [博士級內容與證據標準](docs/doctoral-research-standard.md)
- [Nature Index 收錄方法](docs/institution-methodology.md)
- [分批深挖路線](docs/roadmap.md)
- [來源與授權](docs/credits.md)
- [v4.1 驗證紀錄](docs/validation-v4.1.md)
- [全球前沿選題與材料方法](docs/global-frontier-methodology.md)
- [版本 4 驗證紀錄](docs/validation-v4.md)
- [原始結果重現審核](docs/original-reproduction-audit.md)

舊版 ZIP 與已解壓目錄保留，根目錄為目前版本。IAS 是獨立高等研究院，與 Princeton University 分開標示；母機構與分支的論文關係依各篇證據註明。
