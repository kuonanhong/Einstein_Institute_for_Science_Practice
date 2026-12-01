# 同一批碰撞資料中，W⁺ 比 W⁻ 多多少？為什麼量測範圍會改變答案？
類別: 參考資料
來源: https://doi.org/10.1007/JHEP01(2026)047
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G07-002
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G07-002/check_wz.py
關鍵字: G07-002、威斯康辛大學麥迪遜分校與 CMS 合作組、CMS、大型強子對撞機、電弱作用、截面比、部分子分布
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

在 CMS 指定的可見區域，W⁺/W⁻ 約為 1.303。用各自的接受度外推到論文指定的總相空間後，比例升至約 1.348。

## 研究與證據

CMS 發表此集體署名研究。論文作者名單在威斯康辛大學麥迪遜分校列出 K. Black、T. Bose、S. Dasu、M. Herndon 等成員。公開來源支持其共同作者身分，分析由整個合作組署名。

由表 7 的可見截面及接受度推得 W⁺ 與 Z 的總截面乘 μ 子分支比分別為 11.93492 與 2.02116 nb。W⁺/W⁻ 總比為 1.34787，原文表 8 為 1.348。

## 小郭逐步推理

1. 從可見截面乘分支比起算，5.428/4.167=1.30262。這兩個測量共享積分亮度。

2. W⁺ 的接受度 45.48% 較 W⁻ 的 47.06% 小；補回可見範圍外的產額時，W⁺ 的校正比較大，故總比為 1.30262×47.06/45.48。

3. 共同亮度因子在相除時抵消。接受度來自粒子產生與衰變的理論計算，其形狀與電荷有關；這部分不確定度須另外傳播。

## 可以推到哪裡

結果針對 13.6 TeV 質子碰撞及 μ 子終態。截面比結合多種部分子過程和選取條件，抽取個別夸克分布還需要其他觀測量。

## 自己算一次

若兩個通道的亮度同時上修 1.4%，接受度固定，對各自的截面和 W⁺/W⁻ 比有什麼影響？

各自的截面乘以 1/1.014，約下降 1.38%。兩者相除時這個因子抵消，比值保持固定。

## 數值核對

由表 7、8 重算 W⁺/W⁻ 總比 1.34787；從 HEPData 圖 5a 反推 1.347%–1.444% 的亮度誤差。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G07-002/check_wz.py

## 來源與查閱範圍

CMS Collaboration. Measurement of the inclusive W and Z boson production cross sections and their ratios in proton-proton collisions at √s = 13.6 TeV (2026)。Journal of High Energy Physics 01 (2026) 047；預印本 arXiv:2503.09742。交叉核對表 7、8、方程式 2–4、亮度誤差及 Wisconsin–Madison 共同作者。
https://doi.org/10.1007/JHEP01(2026)047

CMS Collaboration, CERN. CMS-SMP-22-017: public analysis results and figures (2026)。CMS 官方分析頁，SMP-22-017。核對出版識別碼、正式期刊、圖表與 HEPData 連結。
https://cms-results.web.cern.ch/cms-results/public-results/publications/SMP-22-017/

CMS Collaboration. HEPData for CMS SMP-22-017, Figure 5a: fiducial cross sections normalized to the measurement (2026)。HEPData 157226，第 1 版，表 13，CC0。讀取 fig5a 機讀表中四種通道的量測誤差（計入及排除亮度）；核對 table_license。
https://doi.org/10.17182/hepdata.157226.v1/t13

Stefano Camarda, Maarten Boonekamp, Giuseppe Bozzi 等. DYTurbo: fast predictions for Drell–Yan processes (2020)。European Physical Journal C 80, 251。確認固定階數與低橫向動量重求和的角色，以及對 Drell–Yan 產率作數值積分的方法。
https://doi.org/10.1140/epjc/s10052-020-7757-5

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G07-002
