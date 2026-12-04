"""核對摘要的 31/34=91.18% 及 17 年跨度，另用合成序列示範時間平滑如何改變越界年。
Source links and scope: G09-003 in exports/global-G09.md. Python 3, standard library.
"""

years = list(range(2023, 2028))
values = [1.7, 2.1, 1.8, 2.2, 2.3]
first = next(y for y, x in zip(years, values) if x >= 2)
smooth = next(years[i] for i in range(2, len(years)) if sum(values[i-2:i+1]) / 3 >= 2)
assert (first, smooth) == (2024, 2026)
print(f'Published region count: {31/34:.2%}, horizon: {2040-2023} years')
print('Illustration only, annual vs trailing three-year means:', first, smooth)
