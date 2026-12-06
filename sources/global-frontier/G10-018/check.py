"""已從圖二工作表重算 GHGSat，另算假設盛行率 1% 的情境。
Source links and scope: G10-018 in exports/global-G10.md. Python 3, standard library.
"""

tp, tn, fn, fp, cloud, missing = 47, 8, 4, 1, 42, 5
# Optional: python3 check.py 41586_2026_11115_MOESM5_ESM.xlsx
# Use source F. With no file argument, the printed table cells above run offline.
import sys
import zipfile
from xml.etree import ElementTree as ET

def read_counts(filename):
    with zipfile.ZipFile(filename) as book:
        strings = ET.fromstring(book.read("xl/sharedStrings.xml"))
        labels = ["".join(cell.itertext()) for cell in strings]
        sheet = ET.fromstring(book.read("xl/worksheets/sheet1.xml"))
    records = []
    for row in sheet.findall(".//{*}row"):
        values = {}
        for cell in row:
            col = cell.get("r").rstrip("0123456789")
            value = cell.findtext("{*}v")
            values[col] = labels[int(value)] if cell.get("t") == "s" else value
        records.append(values)
    headers = records[0]
    matches = [dict((headers[col], value) for col, value in row.items() if col in headers)
               for row in records[1:] if row.get("A") == row.get("B") == "GHGSat"]
    assert len(matches) == 1
    row = matches[0]
    assert int(row["Total_releases_n"]) == 107
    assert int(row["AT_Filtered_other"]) == int(row["ET_Filtered"]) == 0
    return tuple(int(row[key]) for key in
                 ("TP","TN","FN","FP","Cloudy","Not_tasked_no_imagery"))

if len(sys.argv) > 1:
    measured = read_counts(sys.argv[1])
    assert measured == (tp,tn,fn,fp,cloud,missing)
    tp,tn,fn,fp,cloud,missing = measured

n = tp+tn+fn+fp
assert n+cloud+missing == 107
t, f = tp/(tp+fn), fp/(tn+fp)
p = .01  # illustrative conditional prevalence
ppv = p*t/(p*t+(1-p)*f)
v = [100*x for x in (n/107,t,f,ppv)]
assert [round(x,2) for x in v[:3]] == [56.07,92.16,11.11] and round(v[3],1)==7.7
print(v)
