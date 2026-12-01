"""Verify the three explicit Ramsey colourings in Wesley, arXiv:2410.03625v2, Appendix A."""
from itertools import combinations
from math import comb
from pathlib import Path


def count_extensions(matrix, limits):
    """Colour each edge to one new vertex. Prune a branch as soon as an old spine overflows."""
    size = len(matrix)
    saturated = [[] for _ in matrix]
    for u, v in combinations(range(size), 2):
        colour = matrix[u][v]
        common = sum(matrix[u][w] == matrix[v][w] == colour
                     for w in range(size) if w != u and w != v)
        if common == limits[colour] - 1:
            saturated[v].append((u, colour))

    choices = []
    def visit():
        v = len(choices)
        if v == size:
            # Check the spines joining an old vertex to the new one.
            return int(all(sum(matrix[u][w] == choices[w] == colour
                               for w in range(size) if w != u) < limits[colour]
                           for u, colour in enumerate(choices)))
        count = 0
        for colour in (0, 1):
            if any(colour == old_colour == choices[u] for u, old_colour in saturated[v]):
                continue
            choices.append(colour)
            count += visit()
            choices.pop()
        return count

    return visit()


def check_certificate(size, blue_limit):
    path = Path(__file__).with_name(f"book-2-{blue_limit}.txt")
    matrix = [list(map(int, line)) for line in path.read_text().splitlines()]
    vertices = range(size)
    assert len(matrix) == size and all(len(row) == size for row in matrix)
    assert all(value in (0, 1) for row in matrix for value in row)
    assert all(matrix[u][u] == 0 for u in vertices)
    pages = {0: [], 1: []}
    for u, v in combinations(vertices, 2):
        colour = matrix[u][v]
        assert colour == matrix[v][u]
        common = sum(matrix[u][w] == matrix[v][w] == colour
                     for w in vertices if w != u and w != v)
        pages[colour].append(common)
    red_max, blue_max = max(pages[1]), max(pages[0])
    assert red_max < 2 and blue_max < blue_limit
    triangles = {colour: sum(counts) // 3 for colour, counts in pages.items()}
    assert all(sum(pages[c]) == 3 * triangles[c] for c in pages)
    mixed_wedges = sum(sum(row) * (size - 1 - sum(row)) for row in matrix)
    assert 2 * (comb(size, 3) - sum(triangles.values())) == mixed_wedges
    print(f"N={size}, edges={comb(size, 2)}, max pages red/blue={red_max}/{blue_max}, "
          f"triangles red/blue={triangles[1]}/{triangles[0]}, R(B2,B{blue_limit}) >= {size + 1}")


    if size == 20:
        extensions = count_extensions(matrix, {0: blue_limit, 1: 2})
        print(f"Legal one-vertex extensions of the 20-vertex certificate: {extensions}")
        assert extensions == 0


if __name__ == "__main__":
    for vertex_count, blue_limit in [(20, 8), (21, 9), (24, 10)]:
        check_certificate(vertex_count, blue_limit)
