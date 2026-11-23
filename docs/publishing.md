# GitHub Pages 與內容匯出

更新：2026-11-23 · v4.1.0

## 本機與儲存庫

指定儲存庫：[kuonanhong/Einstein_Institute_for_Science_Practice](https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice)。
網站入口：[愛因斯坦理科實踐學院](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/)。

研究來源先保存於本機 `data/` 與 `sources/`，完整導讀與公開材料再由建置產生。`npm run check` 核對引用、機構映射與材料雜湊；`npm test` 驗證關鍵規則；`npm run build` 產生 `assets/dataset.js`、匯出合輯及 `dist/`。完整套件用 `npm run package` 產生。舊版發布套件在本機保留，不把它們重複提交至 Git 歷史。

## GitHub Pages 部署

使用 `.github/workflows/pages.yml`，來源設定為 GitHub Actions。推送 `main` 後重跑 40 個縮小模型、驗證、測試、建置，將 `dist/` 部署至 Pages。原始論文分析環境沒有在 CI 安裝，CI 核對的是已保存的資料及程式雜湊。以 [Actions 實際結果](https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/actions) 及實際網頁為準，不能把推送成功等同部署成功。

所有網站內部路徑保留相對路徑，支援 GitHub 專案站子目錄與本機離線閱讀。研究定位使用 `#/frontier/G01-001` 等雜湊路由。更新時保留 Git 歷史，先核對遠端新修改，不強制覆蓋未知內容。

公開範圍只含網站、來源資料、授權材料、研究程式、測試、必要驗收報告與選定網站截圖。個人瀏覽器筆記不會自動匯入 GitHub。原始學術來源的授權與署名見 `docs/credits.md` 和各材料清單。

[GitHub 官方部署文件](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)。

## 3. LINE 官方帳號入口

官方帳號名稱：**郭南宏（官方帳號）**；Basic ID：**@530pgchc**。

現有參考學院使用的入口：<https://line.me/R/ti/p/@530pgchc>。這個連結是開啟／加入帳號入口，不是知識庫匯入 API，也不會替帳號新增教材或發送訊息。

### 手動發布短文

1. 由學院匯出學門短文或複製所需段落；批次草稿位於 `exports/line-drafts.txt`，自訂交換資料位於 `exports/line-drafts.jsonl`。
2. 在 LINE Official Account Manager 選擇郭南宏官方帳號。
3. 建立訊息草稿，貼入標題、單一知識問題、簡明說明、實作提示與已上線的完整教材網址。
4. 檢查手機預覽、網址與受眾，再依實際需要選擇發送或排程。

文字檔與 JSONL 並非 LINE Official Account Manager 通用的一鍵匯入格式。文字內容可作人工貼入草稿；若有現成 Bot，JSON／JSONL 需由其現有資料結構轉接。

建議單則內容格式：

```text
【愛因斯坦理科實踐學院｜學門名稱】
今天的問題：一個具體、可檢驗的問題。
核心概念：用短段落說明，保留必要條件。
動手試試：一個可完成的觀測、計算或公開資料任務。
深入閱讀：正式網站的學門網址。
來源：原始機構／教材名稱與來源網址。
```

### 日後接入既有 Bot

先確認既有 Bot 的知識庫匯入規格，再選擇 JSON、JSONL 或 API。匯入資料應保留穩定 ID、標題、正文、學門、來源網址、查核日期及教材網址；用 ID 更新同一筆，避免每次同步產生重複文章。記錄匯入筆數、失敗項目及來源版本，確認 Bot 實際檢索到更新內容後才標記同步成功。

本次不假定既有 Bot 的端點、驗證方式或管理介面；不以網站的資料下載代替 Bot 的匯入結果。參考工程學院的做法，保留原官方帳號 Webhook，避免影響既有問答與知識庫。

## 4. 正式 Messaging API 所需條件

若之後需要自動回覆或主動發送，必須連接該官方帳號所屬的 Messaging API Channel，並設置伺服器端整合。呼叫 API 使用 Channel access token；接收 Webhook 使用 Channel secret 驗證原始請求簽章。這些憑證存放後端的秘密設定，不放入 GitHub Pages、公開 JSON 或前端 JavaScript。[LINE 官方：Channel access token](https://developers.line.biz/en/docs/basics/channel-access-token/)、[LINE 官方：Webhook 簽章驗證](https://developers.line.biz/en/docs/messaging-api/verify-webhook-signature/)。

Webhook 指向可處理 HTTPS 請求的後端，GitHub Pages 靜態檔案無法直接代替 Bot。新增學院資料時優先擴充現有後端；若真的要遷移 Webhook，先保存既有設定並驗證原功能、簽章與實際回覆。訊息型別、收件人、配額與錯誤回應依目前官方規格處理。[LINE 官方：接收訊息](https://developers.line.biz/en/docs/messaging-api/receiving-messages/)、[LINE 官方：Messaging API 參考](https://developers.line.biz/en/reference/messaging-api/)。

「可下載 LINE 草稿」「已匯入 Bot」「已發送」「已送達」是四種不同狀態，應各自保留證據。本次先準備內容與轉接所需資料；未把任何訊息傳送給官方帳號好友。
