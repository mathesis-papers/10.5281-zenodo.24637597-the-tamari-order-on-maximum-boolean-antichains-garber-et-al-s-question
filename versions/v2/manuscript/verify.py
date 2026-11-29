"""Finite check for maximum Boolean antichains in Tamari lattices."""

from itertools import product
from math import comb


def leq(left, right):
    return all(a <= b for a, b in zip(left, right))


def brackets(size):
    return sorted(
        (values for values in product(*(range(i, size + 1) for i in range(1, size + 1)))
         if all(values[j - 1] <= endpoint for i, endpoint in enumerate(values, 1)
                for j in range(i, endpoint + 1))), key=sum)


def proper_cliques(neighbors, start, chosen=()):
    yield chosen
    for offset, index in enumerate(start):
        remaining = [other for other in start[offset+1:] if other in neighbors[index]]
        yield from proper_cliques(neighbors, remaining, chosen + (index,))


def check(size):
    small = brackets(size)
    large = brackets(size + 1)
    top = len(large) - 1
    ranks = {vector: index for index, vector in enumerate(large)}
    upper = [{j for j, upper_bound in enumerate(large) if leq(vector, upper_bound)}
             for vector in large]
    joins = {(i, j): min(upper[i] & upper[j]) for i in range(len(large)) for j in range(len(large))}
    neighbors = [{j for j in range(i + 1, top) if joins[i, j] == top} for i in range(top)]
    maximum = []
    boolean_families = set()
    max_size = 0
    for candidate in proper_cliques(neighbors, list(range(top))):
        values = [top]
        for index in candidate:
            values += [ranks[tuple(map(min, zip(large[entry], large[index])))] for entry in values]
        if any(joins[left, right] != values[mask & other]
               for mask, left in enumerate(values) for other, right in enumerate(values)):
            continue
        boolean_families.add(candidate)
        if len(candidate) > max_size:
            max_size = len(candidate)
            maximum = []
        if len(candidate) == max_size:
            maximum.append(candidate)
    assert max_size == size
    reflected = {}
    for candidate in maximum:
        endpoints = {}
        for index in candidate:
            vector = large[index]
            positions = [i for i, value in enumerate(vector, 1) if value != size + 1]
            start, end = positions[0], positions[-1]
            assert positions == list(range(start, end + 1))
            assert all(vector[i-1] == end for i in positions)
            endpoints[end] = start
        assert set(endpoints) == set(range(1, size + 1))
        reflected[candidate] = tuple(size + 1 - endpoints[i] for i in range(size, 0, -1))
    assert len(maximum) == len(small) and set(reflected.values()) == set(small)
    for left, left_image in reflected.items():
        for right, right_image in reflected.items():
            assert all(upper[entry].intersection(right) for entry in left) == leq(right_image, left_image)
    extendible = {tuple(index for bit, index in enumerate(family) if mask & (1 << bit))
                  for family in maximum for mask in range(1 << size)}
    assert extendible <= boolean_families
    counts = tuple(sum(len(family) == k for family in extendible) for k in range(size+1))
    assert counts == tuple(comb(2*k, k) // (k+1) * comb(size+k, 2*k) for k in range(size+1))
    print(f'n={size}: |T_(n+1)|={len(large)}; maximum size={max_size}; '
          f'maximum families={len(maximum)}; reflection reverses every ideal comparison; '
          f'extendible counts by size={counts}')


if __name__ == '__main__':
    for size in range(1, 5):
        check(size)
