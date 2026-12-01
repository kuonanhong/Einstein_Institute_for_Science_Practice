"""Recompute the final CHSH run from the ETH Research Collection archive (Python 3)."""
from collections import Counter
from math import sqrt
from pathlib import Path
from zipfile import ZipFile


def main():
    archive = Path(__file__).with_name("Storz_Loopholefree_Nature_2023.zip")
    counts = Counter()
    with ZipFile(archive) as bundle, bundle.open("ETH_repo_upload/main_dataset_all_events.txt") as rows:
        for expected in (b"The following list", b"Each line"):
            if not rows.readline().strip().startswith(expected):
                raise ValueError("Unexpected event header")
        if rows.readline().strip():
            raise ValueError("Missing separator before trial records")
        for row in rows:
            a, x, b, y = map(int, row.split(b","))
            if (a not in (0, 1) or b not in (0, 1)
                    or x not in (-1, 1) or y not in (-1, 1)):
                raise ValueError("Invalid setting or outcome")
            counts[a, b, x * y] += 1

    s, variance, wins = 0.0, 0.0, 0
    for a, b, sign in [(0, 0, 1), (0, 1, -1), (1, 0, 1), (1, 1, 1)]:
        plus, minus = counts[a, b, 1], counts[a, b, -1]
        n = plus + minus
        corr = (plus - minus) / n
        s += sign * corr
        variance += (1 - corr**2) / (n - 1)
        wins += counts[a, b, sign]
        print(f"a={a} b={b} xy=+1:{plus} xy=-1:{minus} E={corr:+.9f}")
    n = sum(counts.values())
    print(f"n={n} wins={wins} S={s:.9f} SE={sqrt(variance):.9f} "
          f"delta_S={s - 2.0747:+.9f} delta_SE={sqrt(variance)-0.0033:+.9f}")
    if n != 2**20 or round(s, 4) != 2.0747 or round(sqrt(variance), 4) != 0.0033:
        raise ValueError("Mismatch with the published trial total, CHSH value or standard error")


if __name__ == "__main__":
    main()
