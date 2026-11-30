"""Check the statistics reported by KATRIN in Science 388, 180–185 (2025)."""
import hashlib
import json
from pathlib import Path


def main():
    # Table 1, Live time (hrs), in the paper's campaign/configuration order.
    table_hours = {
        "KNM1": 522, "KNM2": 694, "KNM3-SAP": 220, "KNM3-NAP": 224,
        "KNM4-NOM": 835, "KNM4-OPT": 432, "KNM5": 1226,
    }
    data_file = Path(__file__).with_name("KATRIN_data_KNM1-5.json")
    raw = data_file.read_bytes()
    if hashlib.sha256(raw).hexdigest() != "d8c3001235d4d1b88b6b263085a3b37c11560300bc11677dc72ccfa95a819079":
        raise ValueError("Unexpected input. Use Zenodo 13644900, version v1.")
    campaigns = json.loads(raw)["Campaigns"]
    if campaigns.keys() != table_hours.keys():
        raise ValueError("Campaigns and table labels differ")
    event_total = 0
    for name, published_hours in table_hours.items():
        points = campaigns[name]
        hours = sum(point["Live_time"] for point in points) / 3600
        counts = sum(sum(point["Event_counts"]) for point in points)
        if not counts.is_integer() or round(hours) != published_hours:
            raise ValueError(f"{name}: invalid counts or live time")
        print(f"{name:8s}  {int(counts):10,d} events  {hours:8.2f} h  table {published_hours} h")
        event_total += int(counts)
    if round(event_total / 1_000_000) != 36:
        raise ValueError("Total differs from the published rounded 36 million")
    print(f"Total: {event_total:,} events. All seven live times match Table 1 to the nearest hour.")


if __name__ == "__main__":
    main()
