# Bi/Ni 超導環的電阻峰整列平移半個週期，如何和週期變成一半區分？
類別: 參考資料
來源: https://doi.org/10.1126/sciadv.adw6625
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-034
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-034/check.py
關鍵字: G09-034、大阪大學與東京大學等合作團隊、超導環、磁通子、Little–Parks效應、相位繞行
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

平移半個週期時相鄰峰距可以維持 0.96 mT，整列只移動約 0.48 mT。真正的半週期振盪會把相鄰峰距也縮至 0.48 mT。

## 研究與證據

大阪大學 Yasuhiro Niimi 團隊與校內理論組、京都大學、東邦大學、復旦大學及東京大學等合作研究 Bi/Ni 雙層超導環。

Bi/Ni 環與參考鈮環的場週期分別約 0.96、0.84 mT。

## 小郭逐步推理

1. 先用參考環處理磁場零點。

2. 在振幅消失區兩側各自擬合峰位置對序號的直線。

3. 比較斜率及截距對週期取餘後的差異。

## 可以推到哪裡

半整數分支提供序參量的線索。要判定微觀配對還需要獨立觀測。

## 自己算一次

若原週期 1.2 mT，平移 π 相位後相鄰峰距是多少？

仍為 1.2 mT，每個峰相對原來偏移 0.6 mT。

## 數值核對

由論文兩個場週期估有效環面積及半週期偏移

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-034/check.py

## 來源與查閱範圍

Masashi Tokuda, Fumiya Matsumoto, Noriaki Maeda, Tomo Higashihara, Mai Nakao, Mori Watanabe, Sanghyun Lee, Ryoya Nakamura, Masaki Maeda, Nan Jiang, Di Yue, Hideki Narita, Kazushi Aoyama, Takeshi Mizushima, Jun-ichiro Ohe, Teruo Ono, Xiaofeng Jin, Kensuke Kobayashi, Yasuhiro Niimi. Observation of the crossover from quantum fluxoid to half-quantum fluxoid in a chiral superconducting device (2025)。Science Advances 原始研究。核對圖 2、零場偏移、兩個環的振盪週期與相位改變的判讀。
https://doi.org/10.1126/sciadv.adw6625

Masashi Tokuda, Fumiya Matsumoto, Noriaki Maeda, Tomo Higashihara, Mai Nakao, Mori Watanabe, Sanghyun Lee, Ryoya Nakamura, Masaki Maeda, Nan Jiang, Di Yue, Hideki Narita, Kazushi Aoyama, Takeshi Mizushima, Jun-ichiro Ohe, Teruo Ono, Xiaofeng Jin, Kensuke Kobayashi, Yasuhiro Niimi. Observation of the crossover from quantum fluxoid to half-quantum fluxoid in a chiral superconducting device (2025)。同篇公開版本。查閱 Bi/Ni 與鈮環的原始比較、低場及高場振盪。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12407050/

W. A. Little, R. D. Parks. Observation of Quantum Periodicity in the Transition Temperature of a Superconducting Cylinder (1962)。延伸論文。對照傳統超導環的週期量子化。
https://doi.org/10.1103/PhysRevLett.9.9

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-034
