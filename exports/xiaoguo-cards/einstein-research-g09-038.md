# 受壓晶體的放光峰紅移 131 nm，為何用能量刻度讀出的靈敏度隨起始波長而變？
類別: 參考資料
來源: https://doi.org/10.1039/D6TC01401A
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-038
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-038/check.py
關鍵字: G09-038、大阪大學、壓致變色、螢光、晶體壓縮、光子能量
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

從 458 到 589 nm 對應約 0.602 eV 的下降。除以 3.5 GPa 得平均 −0.172 eV/GPa。局部值還要乘一個隨波長變化的換算因子。

## 研究與證據

大阪大學 Ryusei Oketani 與合作者以發光光譜、拉曼與同步輻射繞射比較兩種芳香烴晶體。

較細長分子的晶體在壓力升至 3.5 GPa 時，峰位從 458 移到 589 nm。

## 小郭逐步推理

1. 先從兩端求得約 37.4 nm/GPa。

2. 再各自換成能量，相減後才除以壓力差。

3. 若要重畫整條光譜，還須改變縱軸密度以保持積分。

## 可以推到哪裡

這裡追蹤原波長峰所對應的光子能量。增亮涉及另一組量測。

## 自己算一次

若峰位波長翻倍，而每吉帕的波長位移相同，局部能量靈敏度變成多少？

大小剩四分之一，因為換算因子與波長平方成反比。

## 數值核對

依兩端峰位核對波長與能量的平均壓力靈敏度

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-038/check.py

## 來源與查閱範圍

Ryusei Oketani, Kaisei Niibori, Hikaru Sotome, Yuki Nakamoto, Naohisa Hirao, Hirokazu Kadobayashi, Ryoya Kamiyama, Hiroyasu Sato, Ichiro Hisaki. Pressure-induced fluorescence enhancement and highly sensitive colour change of anthracene-introduced phenacene derivatives in solid state (2026)。Journal of Materials Chemistry C 原始研究。核對大阪大學典藏摘要中的波長靈敏度與校方說明中的兩段壓力範圍。
https://doi.org/10.1039/D6TC01401A

Ryusei Oketani, Kaisei Niibori, Hikaru Sotome, Yuki Nakamoto, Naohisa Hirao, Hirokazu Kadobayashi, Ryoya Kamiyama, Hiroyasu Sato, Ichiro Hisaki. Pressure-induced fluorescence enhancement and highly sensitive colour change of anthracene-introduced phenacene derivatives in solid state (2026)。大阪大學典藏書目與摘要。典藏書目及摘要。核對壓致增亮範圍、最高壓和總紅移。
https://ir.library.osaka-u.ac.jp/repo/ouka/all/106094/

NIST. 2022 CODATA Recommended Values of the Fundamental Constants of Physics and Chemistry (2024)。方法或常數。依 NIST SP 959 核對國際單位制基本常數和能量換算。
https://physics.nist.gov/cuu/pdf/wallet_2022.pdf

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-038
