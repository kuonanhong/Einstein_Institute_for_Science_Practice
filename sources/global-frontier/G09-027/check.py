"""依圖 4 報告值換算總測試時間、保持率差及相對損失減幅。

來源 10.1038/s41467-026-70293-7，圖 1–4 的力學與熱疲勞對照。算例範圍見同目錄 manifest.json。
"""

treated, control = 0.84, 0.79
hours = 16 * 90 / 60
difference = treated - control
print(f"about {hours:.0f} h, {100 * difference:.1f} percentage points, relative loss reduction {difference / (1 - control):.2%}")
