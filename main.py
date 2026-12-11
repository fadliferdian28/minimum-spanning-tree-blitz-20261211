"""Minimum Spanning Tree Blitz — exact MST total, fast Kruskal.

Reads one graph from /input/<id>.in and writes the MST total (or -1 when the
graph is not connected) to /output/<id>.out. Python 3.13, stdlib only.

Speed notes: the whole file is parsed with one C-level split + int map; the
edges are built with strided slices and zip (no Python-level loop) and sorted
by weight with Timsort; union-find runs inline with path halving and union by
size. All arithmetic is exact Python int (weights reach 2**62 - 1 and the
answer can pass 2**63), never float.
"""

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    ins = [nm for nm in names if nm.endswith(".in")]
    name = ins[0] if ins else names[0]
    case = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        ans = 0
    elif m < n - 1:
        # Fewer edges than a spanning tree needs: disconnected, no
        # matter what the edges are. Skip the sort entirely.
        ans = -1
    else:
        # Edges as (weight, u, v): nums[2::3] are u, nums[3::3] are v,
        # nums[4::3] are w. Sorting tuples orders by weight first.
        edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
        par = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            ru = u
            while par[ru] != ru:
                par[ru] = par[par[ru]]
                ru = par[ru]
            rv = v
            while par[rv] != rv:
                par[rv] = par[par[rv]]
                rv = par[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case + ".out"), "w") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
