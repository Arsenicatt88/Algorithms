from types import SimpleNamespace as NS
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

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

    # x.up = y.down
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

    # --- обычный BST-спуск ---
    y = NIL
    x = root
    while x is not NIL:
        if key == x.key:
            return root            # дубликат — игнорируем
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

    # --- балансировка ---
    while z.parent.color == R:
        g = z.parent.parent

        if z.parent is g.left:
            left = True
        else:
            left = False

        if left:
            u = g.right
        else:
            u = g.left

        if u.color == R:
            # случай 1: дядя красный — перекрашиваем и идём выше
            z.parent.color = B
            u.color = B
            g.color = R
            z = g
        else:
            if left:
                inner = z.parent.right
            else:
                inner = z.parent.left

            if z is inner:
                # случай 2: зигзаг → превращаем в линию
                z = z.parent
                root = rotate(root, z, left)

            # случай 3: линия → перекраска + поворот дедушки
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
        if x is x.parent.left:
            left = True
        else:
            left = False

        if left:
            w = x.parent.right
        else:
            w = x.parent.left

        # случай 1: брат красный
        if w.color == R:
            w.color = B
            x.parent.color = R
            root = rotate(root, x.parent, left)
            if left:
                w = x.parent.right
            else:
                w = x.parent.left

        if left:
            near = w.left
            far = w.right
        else:
            near = w.right
            far = w.left

        if near.color == B and far.color == B:
            # случай 2: оба ребёнка брата чёрные — поднимаем «двойную черноту»
            w.color = R
            x = x.parent
        else:
            if far.color == B:
                # случай 3: зигзаг — превращаем в линию
                near.color = B
                w.color = R
                root = rotate(root, w, not left)
                if left:
                    w = x.parent.right
                else:
                    w = x.parent.left
                if left:
                    far = w.right
                else:
                    far = w.left

            # случай 4: «двойная чернота» уходит вверх
            w.color = x.parent.color
            x.parent.color = B
            far.color = B
            root = rotate(root, x.parent, left)
            x = root

    x.color = B
    return root



def delete(root, key):
    # --- поиск ---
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
        # у z не более одного ребёнка
        if z.left is not NIL:
            x = z.left
        else:
            x = z.right
        root = transplant(root, z, x)
    else:
        # у z два ребёнка — берём преемника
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



def draw(root):
    global keys_to_insert, keys_to_delete
    fig, ax = plt.subplots(figsize=(8, 5))
    fig.canvas.manager.set_window_title("Окошечко")
    pos = {}

    def walk(n, lo, hi, depth):
        if n is NIL:
            return
        mid = (lo + hi) / 2
        pos[n.key] = (n, mid, -depth)
        walk(n.left, lo, mid, depth + 1)
        walk(n.right, mid, hi, depth + 1)

    walk(root, 0, 1, 0)

    for n, x, y in pos.values():
        # рёбра
        for child in (n.left, n.right):
            if child is not NIL:
                cx = pos[child.key][1]
                cy = pos[child.key][2]
                ax.plot([x, cx], [y, cy], color='gray', lw=1)

        # сам узел
        if n.color == R:
            face = 'red'
        else:
            face = 'black'
        ax.add_patch(Circle((x, y), 0.025, color=face))
        ax.text(x, y, n.key, color='white',
                ha='center', va='center', fontsize=9, zorder=3)

    ax.set_aspect('equal')
    ax.axis('off')
    plt.show()
    

if __name__ == '__main__':
    root = NIL

    print("=== Вставка ===")
    keys_to_insert = [10, 20, 30, 15, 25, 5, 1, 35, 40, 50]
    for k in keys_to_insert:
        root = insert(root, k)
        draw(root)

    print("=== Удаление ===")
    keys_to_delete = [30, 15, 10, 5]
    for k in keys_to_delete:
        root = delete(root, k)
        draw(root)
