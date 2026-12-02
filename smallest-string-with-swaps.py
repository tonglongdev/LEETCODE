import numpy as np


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        a, b = np.fromiter(chain.from_iterable(pairs), int, 2 * len(pairs)).reshape(-1, 2).T
        group = np.arange(n)  # group[i]: the root of i's group, the smallest index known to be in it
        while True:
            lo, hi = np.minimum(group[a], group[b]), np.maximum(group[a], group[b])  # the two roots of every pair
            if (lo == hi).all():
                break
            np.minimum.at(group, hi, lo)  # the larger root joins the smaller one
            while (group != (root := group[group])).any():  # everybody points at the new root
                group = root

        codes = np.frombuffer(s.encode(), np.uint8)  # the letters as numbers
        result = np.empty(n, np.uint8)
        places = np.argsort(group, kind='stable')  # positions, group by group, from left to right
        result[places] = np.sort(group * 256 + codes) % 256  # letters, group by group, in increasing order
        return result.tobytes().decode()
