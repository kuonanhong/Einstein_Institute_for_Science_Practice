"""Check Chang'e-5 glass-bead tables from Ziqing Li, Figshare v1 (CC BY 4.0)."""
import hashlib
import json
import math
from pathlib import Path
import posixpath
import statistics
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parent
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"


def read_sheet(filename, sheet_name, published_md5):
    """Read cached values for the named sheet from the pinned, unmodified workbook."""
    path = ROOT / filename
    if hashlib.md5(path.read_bytes()).hexdigest() != published_md5:
        raise ValueError(f"{filename} differs from the Figshare v1 deposit")
    with zipfile.ZipFile(path) as book:
        shared = ET.fromstring(book.read("xl/sharedStrings.xml"))
        strings = ["".join(node.itertext()).strip() for node in shared]
        workbook = ET.fromstring(book.read("xl/workbook.xml"))
        sheet = next(s for s in workbook.findall("m:sheets/m:sheet", NS)
                     if s.get("name") == sheet_name)
        relationships = ET.fromstring(book.read("xl/_rels/workbook.xml.rels"))
        target = next(link.get("Target") for link in relationships
                      if link.get("Id") == sheet.get(REL))
        target_path = posixpath.join("xl", target).lstrip("/")
        sheet_xml = ET.fromstring(book.read(target_path))
        cells = {}
        for cell in sheet_xml.iterfind(".//m:c", NS):
            value = cell.findtext("m:v", namespaces=NS)
            if value is not None:
                cells[cell.get("r")] = strings[int(value)] if cell.get("t") == "s" else float(value)
    return cells


def check_tables():
    trace = read_sheet("data-S1.xlsx", "Trace elements", "31ccbdbb0638221cdbf0d32e9104e242")
    if trace["L1"] != "Nb" or [trace[f"A{r}"] for r in range(2, 6)] != ["G107", "G108", "G114", "G230"]:
        raise ValueError("Unexpected S1 sample or element labels")
    if "L3" in trace:
        raise ValueError("G108 was not measured for trace elements")
    nb_values = {trace[f"A{r}"]: trace[f"L{r}"] for r in (2, 4, 5)}
    observed = [round(min(nb_values.values()), 1), round(max(nb_values.values()), 1)]
    if observed != [40.8, 103.8]:
        raise ValueError("S1 range disagrees with the reported Nb range in ppm")

    modes = read_sheet("data-S8.xlsx", "sheet1", "fa54b1db8c3877ef4c3a71d5adfa3fa0")
    blocks = [("A", "C"), ("H", "J"), ("O", "Q"), ("V", "X"),
              ("AC", "AE"), ("AJ", "AL"), ("AQ", "AS")]
    sensitivity = []
    for row, fraction in [(22, .20), (27, .25), (32, .30)]:
        grains = {}
        for residual_col, ilmenite_col in blocks:
            if modes[f"{ilmenite_col}2"] != "Ilm" or not math.isclose(modes[f"{residual_col}{row}"], fraction):
                raise ValueError("Unexpected S8 mineral column or residual anorthite proportion")
            grain = str(modes[f"{residual_col}1"])
            grains[grain] = modes[f"{ilmenite_col}{row}"]
        sensitivity.append({"residual_anorthite": fraction, "n_beads": len(grains),
                            "mean_ilmenite_vol_percent": round(statistics.mean(grains.values()), 2),
                            "range_vol_percent": [round(min(grains.values()), 2),
                                                  round(max(grains.values()), 2)]})
    return {"source": "10.6084/m9.figshare.31144267.v1", "Nb_ppm_by_bead": nb_values,
            "published_Nb_range_ppm_rounded": observed,
            "editorial_equal_weight_bead_summary": sensitivity}


if __name__ == "__main__":
    print(json.dumps(check_tables(), ensure_ascii=False, indent=2))
