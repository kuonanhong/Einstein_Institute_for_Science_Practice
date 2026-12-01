# Gaia 如何從一顆可見星的搖擺，推算 Gaia BH3 看不見的伴星質量？
類別: 參考資料
來源: https://doi.org/10.1051/0004-6361/202449763
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G04-014
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G04-014/check_orbit.py
關鍵字: G04-014、法國國家科學研究中心（CNRS）／Gaia Collaboration、Gaia BH3、黑洞、軌道反演、最小平方法
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

先以視差把可見星的角軌道換成天文單位，再把軌道大小和週期代入克卜勒定律。要從質量函數解出伴星質量，還必須估計可見星的質量。

## 研究與證據

通訊作者 Pasquale Panuzzo 列巴黎天文台、PSL、CNRS 的 GEPI 實驗室。Gaia 合作組提供發現論文與軌道，ESA 公開同一系統的逐時量測及分析範例；研究由多國團隊共同完成。

ESA 的固定版本含 622 筆 CCD 位置，依旗標取 599 筆後獨立擬合 P=4235.861 日、e=0.728239、a₀=27.30380 mas。得到 f=31.87227、M₂=33.34183 個太陽質量，與作者筆記本顯示的 31.87、33.34 吻合。

## 小郭逐步推理

1. 每筆 CCD 位置只沿掃描方向測得一個投影。從 622 筆公開位置依旗標保留 599 筆，同時擬合天空位置、自行、視差與軌道，藉不同掃描方向拼回投影軌道。

2. 設 a₀ 為光心軌道的角半長軸、ϖ 為視差，若伴星足夠暗，a₀/ϖ 就是可見星繞系統質心的半長軸（AU）。用年表示週期 P，質量函數 f=(a₀/ϖ)³/P²，單位是太陽質量。

3. 以固定版 ESA 資料擬合得到 f=31.87227 M☉，代入可見星質量解得伴星 33.34183 M☉。發現論文合併光譜與天體測量得到 32.70±0.82 M☉，兩者使用的觀測約束不同。

## 可以推到哪裡

若伴星也貢獻顯著可見光，觀測到的光心會向它偏移，必須另估光度比。視差與軌道參數間的共變異數也會影響誤差。

## 自己算一次

假設視差與週期固定，角半長軸增加 1%，質量函數增加多少？

增加約 3.03%，由 1.01³−1 得到。要換成伴星質量的變化，仍要解含兩顆星質量的方程。

## 數值核對

兩組初值對 599 筆 CCD 量測重作軌道擬合，得到週期 4235.861 日、伴星質量 33.34183 M☉。將原始資料與程式放在同一目錄，使用 NumPy 執行。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-014/check_orbit.py

## 來源與查閱範圍

Gaia Collaboration, P. Panuzzo 等. Discovery of a dormant 33 solar-mass black hole in pre-release Gaia astrometry (2024)。Astronomy & Astrophysics 686, L2。查閱表 2、§2.2–2.3、附錄 B 及可見星質量，區分兩種擬合。
https://doi.org/10.1051/0004-6361/202449763

European Space Agency, Gaia Collaboration. Gaia BH3 fit astrometric orbit — ESA reproducibility notebook (2024)。ESA 作者公開程式，固定 Git 修訂。比對旗標、設計矩陣、時間原點、純天體測量軌道與作者保存的數值輸出。
https://github.com/esa/gaia-bhthree/blob/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/Gaia_BH3_fit_astrometric_orbit.ipynb

European Space Agency, Gaia Collaboration. Gaia BH3 along-scan epoch astrometry, epochast.dat (2024)。固定版本的逐次掃描資料。實際讀取全部 622 筆，第八欄剔除 23 筆；校驗原始資料雜湊。
https://raw.githubusercontent.com/esa/gaia-bhthree/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/epochast.dat

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G04-014
