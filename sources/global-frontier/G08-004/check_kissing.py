"""Reconstruct four 5D codes and verify Cohn & Rajagopal, Section 2, with integer arithmetic."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import argparse
import csv


# Coordinates are multiplied by ten. The squared radius is 200.
def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def root_system():
    points = set()
    for i, j in combinations(range(5), 2):
        for a, b in product((-10, 10), repeat=2):
            v = [0]*5
            v[i], v[j] = a, b
            points.add(tuple(v))
    return points


def replace_layer(points):
    kept = {p for p in points if sum(p) != 20}
    for p in points:
        if sum(p) == -20:
            kept.add(tuple(x + 8 for x in p))
    return kept


def construct():
    d5 = root_system()
    l5 = {p for p in d5 if p[-1] != 10}
    for signs in product((-5, 5), repeat=4):
        if signs.count(-5) % 2 == 1:
            l5.add((*signs, 10))
    return {'D5': d5, 'L5': l5, 'Q5': replace_layer(d5), 'R5': replace_layer(l5)}


def independent_basis(points):
    """Select indices by exact Gaussian elimination. Rows are stored in echelon form."""
    rows, basis = {}, []
    for i, p in enumerate(points):
        row = list(map(Fraction, p))
        for pivot in sorted(rows):
            factor = row[pivot]
            row = [a - factor*b for a, b in zip(row, rows[pivot])]
        pivot = next((j for j, a in enumerate(row) if a), None)
        if pivot is not None:
            rows[pivot] = [a / row[pivot] for a in row]
            basis.append(i)
            if len(basis) == 5:
                return basis
    raise ValueError('The points do not span five dimensions')


def symmetry_order(points, gram):
    # The image of a basis determines an orthogonal map. Verify its action on all points.
    basis = independent_basis(points)
    spectra = [Counter(row) for row in gram]
    choices = [[j for j in range(len(points)) if spectra[j] == spectra[i]] for i in basis]
    def signatures(indices):
        return {tuple(row[j] for j in indices) for row in gram}
    target = signatures(basis)
    def count(images):
        k = len(images)
        if k == len(basis):
            return int(signatures(images) == target)
        total = 0
        for j in choices[k]:
            if all(gram[j][image] == gram[basis[k]][basis[t]] for t, image in enumerate(images)):
                total += count([*images, j])
        return total
    return count([])


# Published journal Table 1. Keys represent unit-vector inner products multiplied by 200.
levels = [-200, -160, -150, -100, -60, -50, 0, 40, 100]
expected = {'D5': ([20, 0, 0, 240, 0, 0, 280, 0, 240], 3840),
            'L5': ([12, 0, 32, 192, 0, 32, 272, 0, 240], 384),
            'Q5': ([10, 30, 0, 180, 60, 0, 250, 10, 240], 240),
            'R5': ([6, 30, 20, 144, 60, 28, 242, 10, 240], 48)}


def verify(author_dir=None):
    with Path(__file__).with_name('coordinates.csv').open() as stream:
        reader = csv.reader(stream)
        assert next(reader) == ['configuration', '10x1', '10x2', '10x3', '10x4', '10x5']
        rows_by_name = {}
        for name, *cells in reader:
            rows_by_name.setdefault(name, []).append(tuple(map(int, cells)))
    assert set(rows_by_name) == set(expected)
    for name, code in construct().items():
        assert len(rows_by_name[name]) == 40 and set(rows_by_name[name]) == code
        points = sorted(code)
        if author_dir:
            rows = (author_dir / (name + '.txt')).read_text().splitlines()
            author_points = {tuple(10*Fraction(c.strip()) for c in r.split(',')) for r in rows}
            assert len(rows) == 40 and author_points == code, name + ': coordinate mismatch'
        gram = [[dot(x, y) for y in points] for x in points]
        assert len(points) == 40 and all(gram[i][i] == 200 for i in range(40))
        hist = Counter(gram[i][j] for i, j in combinations(range(40), 2))
        multiplicities, order = expected[name]
        assert hist == Counter({t: n for t, n in zip(levels, multiplicities) if n})
        assert max(hist) == 100 and sum(hist.values()) == 780
        observed = symmetry_order(points, gram)
        assert observed == order
        print(f'{name}: points={len(points)}, unordered pairs={sum(hist.values())}, '
              f'antipodal pairs={hist[-200]}, contacts={hist[100]}, symmetries={observed}')
    if author_dir:
        print('All four coordinate sets exactly match the original MIT files.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--author-dir', type=Path, help='Directory containing the four DSpace .txt files')
    verify(parser.parse_args().author_dir)
