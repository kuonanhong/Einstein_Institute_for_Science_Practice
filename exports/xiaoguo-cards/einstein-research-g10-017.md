# 6.8 fs 能直接當作電子相干壽命嗎？
類別: 參考資料
來源: https://doi.org/10.1038/s41567-026-03360-x
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-017
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-017/check.py
關鍵字: G10-017、史丹佛大學、阿秒、電荷遷移、光譜、退相干
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

只能作為該模型的包絡尺度，還需排除人口轉移和譜峰漂移。

## 研究與證據

Driver 等列 Stanford PULSE、SLAC 與史丹佛應用物理等合作單位。

計算的氧端空穴變化與氧邊下方吸收有相似結構。

## 小郭逐步推理

1. 突然游離留下相干疊加，氧端吸收對局部空穴敏感。

2. 即使總人口不變，譜峰移出 523–529 eV 也會讓積分下降。

3. 原文擬合的 6.8 fs 包絡約 4.71 fs 減半，還需分能區檢查機制。

## 可以推到哪裡

有限能窗及儀器響應會改變擬合。

## 自己算一次

如何用能窗測試剛性峰移？

移動兩端，檢查訊號變化是否隨邊界譜高差反號。

## 數值核對

已核算圖四經驗衰減項的半衰時間與五飛秒殘餘幅度。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-017/check.py

## 來源與查閱範圍

Taran Driver, Zhaoheng Guo 等. Attosecond response of molecules to impulsive ionization (2026)。Nature Physics 期刊論文。對照局域吸收與離子態計算。
https://doi.org/10.1038/s41567-026-03360-x

Taran Driver, Zhaoheng Guo 等. Attosecond response of molecules to impulsive ionization (2026)。機構典藏全文。讀圖二的 523–529 eV 窗與圖四後段延遲擬合。
https://escholarship.org/content/qt9042s753/qt9042s753.pdf

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-017
