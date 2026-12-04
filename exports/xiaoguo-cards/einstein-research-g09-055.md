# 用氣泡半徑和膨脹速度估算單位體積的能量注入率時，為什麼速度的誤差特別重要？
類別: 參考資料
來源: https://doi.org/10.1038/s41550-026-02981-9
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-055
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-055/check.py
關鍵字: G09-055、北京清華大學天文系與 FAST、JVLA 研究團隊、仙女座星系、FAST、JVLA、超級氣泡、湍流、超新星
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

速度同時決定氣體動能和膨脹時間。若半徑遵循連續供能解，兩者合起來讓注入率正比於速度三次方。比較不同星系半徑的能量收支時，須同時處理密度與速度選樣。

## 研究與證據

作者稿列清華大學天文系，校方說明李菂團隊與多機構合作分析仙女座星系的中性氫。

研究團隊合併 FAST 與 JVLA 的中性氫資料，辨識 118 個超級氣泡。作者比較膨脹動能注入與湍流耗散的徑向分布，發現成群超新星具有維持所見湍流的能量規模。

## 小郭逐步推理

1. 對時間微分得到 v=0.6r/t，再反解年齡。 r∝t^(3/5) ⇒ t=0.6r/v。

2. 質量正比於體積，除以體積時幾何因子消去。 ė=(Mv²/2)/(Vt)=μnv²/(2t)。

3. 示例年齡約 11.73 Myr，供能率約 7.11×10⁻²⁸ erg cm⁻³ s⁻¹。初稿樣本中有投影重疊的比例約 35.6%。

## 可以推到哪裡

能量充足仍須說明膨脹運動轉成隨機湍流的效率。氣泡互相投影重疊、盤厚與小氣泡漏檢都會改變估計。

## 自己算一次

只把速度估低 20%，注入率會估低多少？

0.8³=0.512，估計值只剩 51.2%，低估 48.8%。

## 數值核對

示例年齡約 11.73 Myr，供能率約 7.11×10⁻²⁸ erg cm⁻³ s⁻¹。初稿樣本中有投影重疊的比例約 35.6%。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-055/check.py

## 來源與查閱範圍

Fanyi Meng, Chao-Wei Tsai, Jingwen Wu 等. Supernova origin of galactic turbulence revealed by superbubbles (2026)。Nature Astronomy。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://doi.org/10.1038/s41550-026-02981-9

Fanyi Meng, Chao-Wei Tsai, Jingwen Wu 等. Supernova origin of galactic turbulence revealed by superbubbles（作者稿） (2026)。arXiv 2609.21854v1，2026 年公開的初投版本。查讀 2026 年作者初稿式 (1)、圖 2–3 與重疊討論，核對正式出版摘要與資料入口。數值例依初稿模型。
https://arxiv.org/pdf/2609.21854v1v1

M31 研究團隊. M31 FAST + JVLA H I FITS data cube (2026)。期刊資料可用性聲明所列典藏。延伸對讀。期刊提供的資料立方體入口，可供逐泡量測。此次核算採公式與摘要數字。
https://cloud.tsinghua.edu.cn/d/459ac2c2c8c847e68781/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-055
