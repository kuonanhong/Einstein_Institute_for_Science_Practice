# 高維接吻數的下界提高 3.44 倍，到底提高了哪一項？
類別: 參考資料
來源: https://doi.org/10.1353/ajm.2025.a966288
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G04-012
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G04-012/check_cap.py
關鍵字: G04-012、華威大學數學研究所／DIMAP 與合作者、幾何組合、球面碼、接吻數、統計物理
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

比較的是兩個高維漸近下界的前置常數。指數底數 2/√3 與多項式因子 d^(3/2) 相同，改善來自可證明的球面碼密度。

## 研究與證據

Irene Gil Fernández 與 Oleg Pikhurko 在作者稿列華威大學數學研究所及 DIMAP，與 Jaehoon Kim、Hong Liu 合作。華威著錄的期刊版刊於 2025 年，早期預印本於 2021 年公開。

2025 年期刊版證明高維接吻數至少達到上述漸近量。相對於文中比較的 Jenssen、Joos、Perkins 下界，乘法常數比為 3.44247460。

## 小郭逐步推理

1. 把中央單位球放在原點。與它相切的球，其球心距原點都是 2；彼此不重疊迫使兩條射線的夾角至少為 π/3。接吻數因此可以寫成球面上有最小角距限制的點數。

2. 一個點會排除附近的一個球冠。只用球冠面積的倒數估計點數，會遺漏排除區重疊的情形。作者利用硬球冠模型，對局部相容的點數建立更強的下界。

3. 把新舊漸近式相除，共有因子約去，留下 log(3/2)/log(9/8) ≈ 3.44247。隨卡程式另用數值積分檢查球冠面積的高維尺度。

## 可以推到哪裡

定理中的 o(1) 隨維度趨於無窮才消失。在指定的有限維度，還要控制誤差。若要找出球心座標，還需給出構造。

## 自己算一次

能直接把四維的已知接吻數乘以 3.44247 嗎？

不能。這個比值比較兩個保證下界在高維極限中的常數，無法給出四維的新配置。

## 數值核對

離線數值積分確認三個維度的球冠尺度，另算得兩篇漸近係數比 3.44247460。執行 python3 check_cap.py。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-012/check_cap.py

## 來源與查閱範圍

Irene Gil Fernández, Jaehoon Kim, Hong Liu, Oleg Pikhurko. New lower bounds on kissing numbers and spherical codes in high dimensions (2025)。American Journal of Mathematics 147(4), 901–925。已對照作者稿、期刊與華威的出版資訊。
https://doi.org/10.1353/ajm.2025.a966288

Irene Gil Fernández, Jaehoon Kim, Hong Liu, Oleg Pikhurko. New lower bounds on kissing numbers and spherical codes in high dimensions (2023)。作者修訂稿 v3。查閱作者隸屬、式 (5)、定理 1.1、1.2、4.2 與引理 4.3。
https://arxiv.org/pdf/2111.01255v3

Matthew Jenssen, Felix Joos, Will Perkins. On kissing numbers and spherical codes in high dimensions (2018)。Advances in Mathematics，前作。對照硬球冠方法、原先的維度因子與後作比較的下界。
https://doi.org/10.1016/j.aim.2018.07.001

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G04-012
