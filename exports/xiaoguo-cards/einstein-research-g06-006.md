# 想把氦三核半徑再量準一倍，只把雷射光譜計數增加四倍，夠嗎？
類別: 參考資料
來源: https://doi.org/10.1126/science.adj2610
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G06-006
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G06-006/check_helion.py
關鍵字: G06-006、瑞士保羅謝勒研究所（PSI）／CREMA 合作組、緲子氦三、核電荷半徑、蘭姆位移、精密光譜、超精細分裂
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

在這組量測中，即使線心的統計誤差減半，半徑的總不確定度仍近乎原值。主要限制來自將蘭姆位移換算成半徑所需的核結構補正。

## 研究與證據

CREMA 團隊在 PSI 的 CHRISP 設施完成測量。Aldo Antognini 同列 ETH Zürich 與 PSI，作者名單亦列出 PSI 中子及緲子科學中心成員。

由三條已公布的躍遷能量與精細分裂理論約束，重算 E_LS=1258.598598 meV、r_h=1.9700720 fm。半徑的實驗與理論不確定度各為 0.0001179、0.0009283 fm，合成 0.0009357 fm，對應作者報告的 1.97007(94) fm。

## 小郭逐步推理

1. 雷射分別激發三個帶不同精細、超精細位移的躍遷。先扣除已知子能階偏移，再將三線組合，才能抽出 2P₁/₂ 與 2S₁/₂ 的重心差。

2. 用 2P 精細分裂理論值作約束，可從三個已公布的線能量獨立重算出蘭姆位移 1258.5986 meV，三線的統計誤差貢獻約 0.0480 meV。

3. 有限的核電荷半徑使 E_LS 隨 r_h² 改變。反演後的半徑約為 1.97007 fm，實驗與理論標準不確定度約 0.00012 與 0.00093 fm；核結構補正的不確定度占大部分。

## 可以推到哪裡

這裡比較的是特定論文與理論輸入下的方均根電荷半徑。模型的有限大小項描述電荷分布的二階矩，不足以重建整個核電荷密度剖面。

## 自己算一次

假設計數增加四倍，統計標準差依 1/√N 縮小，理論誤差維持 0.00093 fm。兩項獨立時，新總誤差約為多少？

約 √[(0.00012/2)²+0.00093²]=0.000932 fm。原來約為 0.000938 fm，改善約百分之零點六。要大幅提高精度，得同步降低核結構輸入誤差。

## 數值核對

由三線重算有約束的蘭姆位移 1258.598598 meV、氦三核半徑 1.9700720±0.0009357 fm。執行 python3 check_helion.py，需 NumPy。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G06-006/check_helion.py

## 來源與查閱範圍

Karsten Schuhmann 等, CREMA Collaboration. The helion charge radius from laser spectroscopy of muonic helium-3 ions (2025)。Science 388, 854–858，已出版。對讀期刊典藏全文的三條量測、式 (8)–(18) 的能階與核結構補正，以及理論誤差。
https://doi.org/10.1126/science.adj2610

Karsten Schuhmann 等, CREMA Collaboration. The helion charge radius from laser spectroscopy of muonic helium-3 ions — journal text (2025)。馬普學會典藏之期刊全文。原文第 854–856 頁核對 PSI 作者隸屬、三線各自的能量誤差、F=1 混合與 15.499(378) meV 的核結構項。
https://pure.mpg.de/rest/items/item_3652495_1/component/file_3652612/content

Paul Scherrer Institute. New standards in nuclear physics (2025)。PSI 研究成果說明。核對 CHRISP 測量場址、緲子氦三的共振偵測及與普通氦的比較範圍。
https://www.psi.ch/en/news/media-releases/new-standards-in-nuclear-physics

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G06-006
