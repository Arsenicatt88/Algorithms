import operator


#ВВЕРХ!!!!!
def _sift_up(h, i, less):
    while i > 0:
        p = (i - 1) // 2
        if not less(h[i], h[p]):
            break
        h[i], h[p] = h[p], h[i]
        i = p
#ВНИЗ!!!!!
def _sift_down(h, i, less):
    n = len(h)
    while True:
        l, r, m = 2 * i + 1, 2 * i + 2, i
        if l < n and less(h[l], h[m]): m = l
        if r < n and less(h[r], h[m]): m = r
        if m == i:
            break
        h[i], h[m] = h[m], h[i]
        i = m

def bh_build(items, less=operator.lt):
    h = list(items)
    for i in range(len(h) // 2 - 1, -1, -1):
        _sift_down(h, i, less)
    return h

def bh_insert(h, x, less=operator.lt):
    h.append(x)
    _sift_up(h, len(h) - 1, less)
    return h

def bh_peek(h):
    if not h:
        raise IndexError("heap is empty")
    return h[0]

def bh_extract(h, less=operator.lt):
    if not h:
        raise IndexError("heap is empty")
    res = h[0]
    last = h.pop()
    if h:
        h[0] = last
        _sift_down(h, 0, less)
    return res

def bh_merge(h1, h2, less=operator.lt):
    h1.extend(h2)
    h2.clear()
    for i in range(len(h1) // 2 - 1, -1, -1):
        _sift_down(h1, i, less)
    return h1



def lh_leaf(key):
    return (key, 1, None, None)

def _npl(node):
    return node[1] if node else 0

def lh_merge(a, b, less=operator.lt):
    if a is None: return b
    if b is None: return a
    if less(b[0], a[0]):
        a, b = b, a
    key, _, l, r = a
    new_r = lh_merge(r, b, less)
    if _npl(l) < _npl(new_r):
        l, new_r = new_r, l
    return (key, _npl(new_r) + 1, l, new_r)

def lh_insert(root, x, less=operator.lt):
    return lh_merge(root, lh_leaf(x), less)

def lh_peek(root):
    if root is None:
        raise IndexError("heap is empty")
    return root[0]

def lh_extract(root, less=operator.lt):
    if root is None:
        raise IndexError("heap is empty")
    key, _, l, r = root
    return key, lh_merge(l, r, less)

def lh_merge_many(roots, less=operator.lt):
    result = None
    for r in roots:
        result = lh_merge(result, r, less)
    return result

def _print_extract_bh(h, less, label=""):
    print(f"  extract {label}:", end=" ")
    while h:
        print(bh_extract(h, less), end=" ")
    print()

def _print_extract_lh(root, less, label=""):
    print(f"  extract {label}:", end=" ")
    while root is not None:
        v, root = lh_extract(root, less)
        print(v, end=" ")
    print()

def main():
    print("=" * 50)
    print(" ДВОИЧНАЯ КУЧА")
    print("=" * 50)

    # ---- min-heap ----
    print("[min-heap]")
    h = bh_build([5, 3, 8, 1, 9, 2])
    print(f"  построено из [5, 3, 8, 1, 9, 2] -> {h}")
    print(f"  peek = {bh_peek(h)}")
    _print_extract_bh(h, operator.lt, "(по возрастанию)")

    # ---- max-heap ----
    print("\n[max-heap]")
    h = bh_build([5, 3, 8, 1, 9, 2], less=operator.gt)
    print(f"  построено из [5, 3, 8, 1, 9, 2] -> {h}")
    print(f"  peek = {bh_peek(h)}")
    _print_extract_bh(h, operator.gt, "(по убыванию)")

    # ---- слияние двух куч ----
    print("\n[слияние двух двоичных куч]")
    h1 = bh_build([10, 4, 7])
    h2 = bh_build([1, 6, 3])
    print(f"  h1 = {h1}")
    print(f"  h2 = {h2}")
    bh_merge(h1, h2)
    print(f"  h1 после слияния = {h1}")
    print(f"  peek = {bh_peek(h1)}")
    _print_extract_bh(h1, operator.lt, "")

    print()
    print("=" * 50)
    print(" ЛЕВОСТОРОННЯЯ КУЧА")
    print("=" * 50)

    # ---- min ----
    print("[min-heap]")
    root = None
    for x in [10, 4, 7, 1, 6, 3, 15, 2]:
        root = lh_insert(root, x)
    print(f"  вставлено [10, 4, 7, 1, 6, 3, 15, 2]")
    print(f"  peek = {lh_peek(root)}")
    _print_extract_lh(root, operator.lt, "(по возрастанию)")

    # ---- max ----
    print("\n[max-heap]")
    root = None
    for x in [10, 4, 7, 1, 6, 3]:
        root = lh_insert(root, x, less=operator.gt)
    print(f"  вставлено [10, 4, 7, 1, 6, 3]")
    print(f"  peek = {lh_peek(root)}")
    _print_extract_lh(root, operator.gt, "(по убыванию)")

    # ---- слияние нескольких ----
    print("\n[слияние нескольких левосторонних куч]")
    roots = []
    for arr in ([10, 4, 7], [1, 6, 3], [15, 2]):
        r = None
        for x in arr:
            r = lh_insert(r, x)
        roots.append(r)
        print(f"  куча из {arr}")
    merged = lh_merge_many(roots)
    print(f"  peek после слияния трёх = {lh_peek(merged)}")
    _print_extract_lh(merged, operator.lt, "")

    print()



if __name__ == "__main__":
    main()