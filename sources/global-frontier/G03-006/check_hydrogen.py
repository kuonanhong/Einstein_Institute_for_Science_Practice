"""Recompute Extended Data Table 3 scan counts and Eqs. 6–8, Maisenbacher et al. (2026).

Default input is the 17 unmodified main-analysis mask CSVs selected from the
authors' CC BY 4.0 Zenodo v1. See manifest.json for attribution and provenance.
An optional path accepts the complete, original H2S6P2019Condensed_v1.zip.
"""
import argparse
import csv
from decimal import Decimal as D
from io import BytesIO, TextIOWrapper
from pathlib import Path
from zipfile import ZipFile


# Extended Data Table 3, published top and bottom detector scan counts.
PUBLISHED_COUNTS = {
    'G1A': (285, 285), 'G1B': (148, 141), 'G1C': (77, 68),
    'G2': (147, 138), 'G3': (598, 564), 'G4': (34, 31), 'G5': (34, 31),
    'G6': (132, 119), 'G7A': (162, 162), 'G7B': (143, 116),
    'G8': (151, 124), 'G9': (568, 461), 'G10': (21, 20), 'G11': (22, 21),
    'G12': (87, 80), 'G13': (106, 106), 'G14': (440, 394),
}


def compare_counts(archive):
    totals = [0, 0]
    print('group,top,bottom')
    for group, expected in PUBLISHED_COUNTS.items():
        path = f'{group}/Metadata/{group}_scans_valid_main_analysis_mask.csv'
        scans = {'Ch0': set(), 'Ch1': set()}
        with archive.open(path) as stream:
            for row in csv.DictReader(TextIOWrapper(stream, encoding='utf-8')):
                if row['Value'] == 'True':
                    scans[row['MCSchannelID']].add(row['ScanUID'])
        counts = (len(scans['Ch0']), len(scans['Ch1']))
        if counts != expected:
            raise ValueError(f'{group}: {counts} vs published {expected}')
        print(group, *counts, sep=',')
        totals[0] += counts[0]
        totals[1] += counts[1]
    print('total', *totals, sep=',')


def check_centroid():
    low, high = D('730690111486.30'), D('730690516650.91')  # Eqs. 4, 5, kHz
    centroid = (low + 2 * high) / 3 + D('-132985.25')       # Table 1, Eq. 7
    split = high - low
    reference = D('730690248610.79')                        # Eq. 8
    combined = (D('0.48') ** 2 + D('0.23') ** 2).sqrt()
    # Allow the half-last-digit rounding of inputs and published outputs.
    if abs(centroid-reference) > D('0.015') or abs(split-D('405164.62')) > D('0.015'):
        raise ValueError('Inconsistent with the precision of the printed frequencies')
    print(f'centroid_kHz={centroid:.4f}, splitting_kHz={split:.2f}')
    print(f'combined_uncertainty_ppt={combined / reference * D(10)**12:.4f}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', nargs='?', type=Path,
                        default=Path(__file__).with_name('analysis-masks.zip'))
    args = parser.parse_args()
    with ZipFile(args.archive) as archive:
        nested = '2026-01-03_condensed_dataset.zip'
        if nested in archive.namelist():
            with ZipFile(BytesIO(archive.read(nested))) as condensed:
                compare_counts(condensed)
        else:
            compare_counts(archive)
    check_centroid()


if __name__ == '__main__':
    main()
