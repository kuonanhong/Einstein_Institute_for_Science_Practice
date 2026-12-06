"""由原文震級換算震矩，按文中向北及南段速度估算距離與時間，並檢查 NPW 對應尺度。未執行反演或動力模擬。

來源 10.1038/s41467-026-77203-x，圖 1–4 的測地反演、動力模擬與到時比較。算例範圍見同目錄 manifest.json。
"""

# Distances below are implied scales, not independently measured paths.
magnitude = 7.81
moment = 10**(1.5 * magnitude + 9.1)
north_km = 20 * 2.5
fast_segment_seconds = (300 - 150) / 6
implied_km = 50 * 4.9
print(f"靜態震矩約 {moment:.3e} N m，向北尺度 {north_km:g} km，快速段約 {fast_segment_seconds:g} s，NPW 時間乘速度對應 {implied_km:g} km")
