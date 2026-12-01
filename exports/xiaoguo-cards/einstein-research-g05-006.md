# 熱成像把加熱頻率提高四倍，會看到多深？能藉此排除岩塊內部裂隙嗎？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-68505-1
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G05-006
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G05-006/check_depth.py
關鍵字: G05-006、NASA OSIRIS-REx 任務與亞利桑那大學領銜團隊、貝努、OSIRIS-REx、熱慣量、小行星裂隙
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

對同一均質材料，熱波深度與頻率平方根成反比，因此提高四倍頻率，雙 e 折深度減半。這能改變對裂隙的靈敏度。

## 研究與證據

第一作者 A. J. Ryan 隸屬亞利桑那大學。NASA 的 NTRS 作者紀錄列 E. L. Berger、N. G. Lunning 隸屬 Johnson Space Center，J. P. Dworkin 與 D. P. Glavin 隸屬 Goddard Space Flight Center。樣本由 NASA OSIRIS-REx 任務帶回。

NASA 典藏作者稿 Extended Data Table 1 所列熱擴散率可重算出八筆取樣深度，涵蓋 0.5–40 Hz。與表中值之最大絕對差為 4.13 µm。

## 小郭逐步推理

1. 熱擴散率的單位為面積/時間。將它除以頻率後取平方根才是長度。雙 e 折深度內側的訊號權重較高，到該深度振幅約剩 13.5%。

2. 用相同 D 的兩個頻率作比較，可省去導熱係數和單位轉換。若不同位置或頻率得到不同 D，實測深度比還會混入材料差異。

3. 如果低頻熱波可觸及裂隙而高頻熱波主要留在基質，兩種實驗的表觀擴散率有理由不同。先核對相位是否能穿越裂隙連續追蹤，才適合估計 D。

## 可以推到哪裡

半無限均質介質的平方根律給出基準。對有限、具方向性的裂隙樣本，單一頻率無法識別裂網的尺寸與排列。

## 自己算一次

若 2 Hz 時雙 e 折深度為 340 µm，同一材料在 8 Hz 時預期為何？若導熱係數減至 0.6 倍、體積熱容固定，熱慣量剩幾成？

深度約 170 µm。熱慣量為原值的 √0.6≈0.775，約剩 77.5%。

## 數值核對

以作者稿八筆擴散率與頻率獨立重算取樣深度，最大差 4.13 µm。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-006/check_depth.py

## 來源與查閱範圍

A. J. Ryan 等. Low thermal inertia of carbonaceous asteroid Bennu driven by cracks observed in returned samples (2026)。Nature Communications 正式期刊版。核對標題、年度、任務、裂縫與熱慣量的研究結論。
https://doi.org/10.1038/s41467-026-68505-1

A. J. Ryan 等. Ryan et al. — NASA archived accepted manuscript, Methods and Extended Data Table 1 (2025)。作者接受稿全文。讀取鎖相熱成像的頻率、平均熱擴散率及取樣深度，核對裂網模型尺度。表號採 NASA 典藏稿。
https://ntrs.nasa.gov/api/citations/20250010685/downloads/Ryan%20et%20al_OREXThermalProperties.pdf

Andrew Ryan. 3d models and crack networks in support of the manuscript entitled Low thermal inertia of carbonaceous asteroid Bennu driven by cracks observed in returned samples (2026)。作者公開 Figshare 資料，CC BY 4.0。檢查作者、日期、分割裂網與立體模型檔、授權。
https://doi.org/10.6084/m9.figshare.30276397

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G05-006
