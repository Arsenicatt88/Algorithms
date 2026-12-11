from types import SimpleNamespace as NS
import matplotlib.pyplot as plt

R, B = 'R', 'B'

NIL = NS(key=None, color=B, left=None, right=None, parent=None)
NIL.left = NIL
NIL.right = NIL
NIL.parent = NIL


def new_node(key):
    return NS(key=key, color=R, left=NIL, right=NIL, parent=NIL)


def rotate(root, x, left):
    if left:
        down = 'left'
        up = 'right'
    else:
        down = 'right'
        up = 'left'

    y = getattr(x, up)
    inner = getattr(y, down)
    setattr(x, up, inner)
    if inner is not NIL:
        inner.parent = x

    y.parent = x.parent

    if x.parent is NIL:
        root = y
    elif x is getattr(x.parent, down):
        setattr(x.parent, down, y)
    else:
        setattr(x.parent, up, y)

    setattr(y, down, x)
    x.parent = y
    return root


def insert(root, key):
    z = new_node(key)
    y = NIL
    x = root
    while x is not NIL:
        if key == x.key:
            return root
        y = x
        if key < x.key:
            x = x.left
        else:
            x = x.right

    z.parent = y
    if y is NIL:
        root = z
    elif key < y.key:
        y.left = z
    else:
        y.right = z

    while z.parent.color == R:
        g = z.parent.parent
        left = (z.parent is g.left)
        u = g.right if left else g.left

        if u.color == R:
            z.parent.color = B
            u.color = B
            g.color = R
            z = g
        else:
            inner = z.parent.right if left else z.parent.left
            if z is inner:
                z = z.parent
                root = rotate(root, z, left)

            z.parent.color = B
            g.color = R
            root = rotate(root, g, not left)

    root.color = B
    return root


def transplant(root, u, v):
    if u.parent is NIL:
        root = v
    elif u is u.parent.left:
        u.parent.left = v
    else:
        u.parent.right = v
    v.parent = u.parent
    return root


def fix_delete(root, x):
    while x is not root and x.color == B:
        left = (x is x.parent.left)
        w = x.parent.right if left else x.parent.left

        if w.color == R:
            w.color = B
            x.parent.color = R
            root = rotate(root, x.parent, left)
            w = x.parent.right if left else x.parent.left

        near = w.left if left else w.right
        far = w.right if left else w.left

        if near.color == B and far.color == B:
            w.color = R
            x = x.parent
        else:
            if far.color == B:
                near.color = B
                w.color = R
                root = rotate(root, w, not left)
                w = x.parent.right if left else x.parent.left
                far = w.right if left else w.left

            w.color = x.parent.color
            x.parent.color = B
            far.color = B
            root = rotate(root, x.parent, left)
            x = root

    x.color = B
    return root


def delete(root, key):
    z = root
    while z is not NIL and z.key != key:
        if key < z.key:
            z = z.left
        else:
            z = z.right
    if z is NIL:
        return root

    y = z
    y_color = z.color

    if z.left is NIL or z.right is NIL:
        x = z.left if z.left is not NIL else z.right
        root = transplant(root, z, x)
    else:
        y = z.right
        while y.left is not NIL:
            y = y.left
        y_color = y.color
        x = y.right

        if y.parent is z:
            x.parent = y
        else:
            root = transplant(root, y, y.right)
            y.right = z.right
            y.right.parent = y

        root = transplant(root, z, y)
        y.left = z.left
        y.left.parent = y
        y.color = z.color

    if y_color == B:
        root = fix_delete(root, x)

    return root


def draw(root, title="RB Tree"):
    fig, ax = plt.subplots(figsize=(11, 6))
    fig.canvas.manager.set_window_title(title)
    pos = {}

    def walk(n, lo, hi, depth):
        if n is NIL:
            return
        mid = (lo + hi) / 2
        pos[id(n)] = (n, mid, -depth)
        walk(n.left, lo, mid, depth + 1)
        walk(n.right, mid, hi, depth + 1)

    walk(root, 0, 1, 0)

    for n, x, y in pos.values():
        for child in (n.left, n.right):
            if child is not NIL:
                cx = pos[id(child)][1]
                cy = pos[id(child)][2]
                ax.plot([x, cx], [y, cy], color='gray', lw=1.2)

        face = 'red' if n.color == R else 'black'
        ax.scatter(x, y, s=700, c=face, edgecolors='black', linewidths=1.2, zorder=2)
        ax.text(x, y, str(n.key), color='white',
                ha='center', va='center', fontsize=12, fontweight='bold', zorder=3)

    ax.set_xlim(-0.1, 1.1)
    if pos:
        ys = [y for _, _, y in pos.values()]
        ax.set_ylim(min(ys) - 0.8, max(ys) + 0.8)
    ax.axis('off')
    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    root = NIL

    print("=== Вставка ===")
    keys_to_insert = [10, 20, 30, 15, 25, 5, 1, 35, 40, 50, 60]
    for k in keys_to_insert:
        root = insert(root, k)
        draw(root, f"insert {k}")

    print("=== Удаление ===")
    keys_to_delete = [30, 15, 10, 5]
    for k in keys_to_delete:
        root = delete(root, k)
        draw(root, f"delete {k}")