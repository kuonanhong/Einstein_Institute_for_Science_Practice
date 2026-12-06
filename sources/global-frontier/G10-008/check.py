"""換算公開保真度相對經典參照的差距及條件式篩前速率。等權平均僅為示例，未重建密度矩陣。

來源 10.1038/s41467-025-65911-9，圖 2–4 的糾纏、干涉與條件傳態結果。算例範圍見同目錄 manifest.json。
"""

classical = 2 / 3
minus, plus = 0.82, 0.77
margin = [(value - classical) / 0.01 for value in (minus, plus)]
selected_rate = 0.1
retained = 0.11
print(f"兩分支差距為 {margin[0]:.2f}、{margin[1]:.2f} 個報告誤差單位，等權示例 {(minus + plus)/2:.3f}，篩選前約 {selected_rate/retained:.2f} Hz")
