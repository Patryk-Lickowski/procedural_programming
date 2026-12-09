import tkinter as tk

class Node:
    def __init__(self, data) -> None:
        self.data = data
        self.left: Node | None = None
        self.right: Node | None = None

    def __str__(self) -> str:
        return f'{self.data} {self.left} {self.right}'

class BST:
    def __init__(self) -> None:
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            return

        current = self.root
        while True:
            if key < current.data:
                if current.left is None:
                    current.left = Node(key)
                    return
                current = current.left
            elif key > current.data:
                if current.right is None:
                    current.right = Node(key)
                    return
                current = current.right
            else:
                return

    def search(self, key):
        current = self.root
        while current is not None:
            if key == current.data:
                return True
            current = current.left if key < current.data else current.right
        return False

    def search_with_path(self, key):
        visited = []
        current = self.root

        while current is not None:
            visited.append(current.data)
            if key == current.data:
                print(f"Found {key}: {' -> '.join(map(str, visited))}")
                return visited
            current = current.left if key < current.data else current.right

        print(f"{key} not found. Visited: {' -> '.join(map(str, visited))}")
        return visited


    def height(self):
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return -1
        return 1 + max(self._height(node.left), self._height(node.right))

    def minimum(self):
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
        return current.data

    def maximum(self):
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        return current.data

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is not None:
            self._inorder(node.left, result)
            result.append(node.data)
            self._inorder(node.right, result)

    def preorder(self):
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node is not None:
            result.append(node.data)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def postorder(self):
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node is not None:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.data)

    def plot(self):
        if self.root is None:
            print("Tree is empty.")
            return

        coords = {}
        self._assign_coords(self.root, depth=0, counter=[0], coords=coords)

        x_spacing = 55
        y_spacing = 75
        margin = 50
        radius = 20

        max_x = max(x for x, _ in coords.values())
        max_depth = max(d for _, d in coords.values())

        width = max(400, (max_x + 1) * x_spacing + margin * 2)
        height = max(300, (max_depth + 1) * y_spacing + margin * 2)

        root_win = tk.Tk()
        root_win.title("Binary Search Tree")
        root_win.geometry(f"{width}x{height}+100+100")

        canvas = tk.Canvas(root_win, width=width, height=height, bg="white", highlightthickness=0)
        canvas.pack(fill="both", expand=True)

        # Draw connecting lines first so they sit behind the circles
        for node, (ix, depth) in coords.items():
            x1 = ix * x_spacing + margin
            y1 = depth * y_spacing + margin
            if node.left is not None:
                lx, ld = coords[node.left]
                canvas.create_line(x1, y1, lx * x_spacing + margin, ld * y_spacing + margin, width=2, fill="#555555")
            if node.right is not None:
                rx, rd = coords[node.right]
                canvas.create_line(x1, y1, rx * x_spacing + margin, rd * y_spacing + margin, width=2, fill="#555555")

        # Draw node circles and numbers
        for node, (ix, depth) in coords.items():
            x = ix * x_spacing + margin
            y = depth * y_spacing + margin
            canvas.create_oval(x - radius, y - radius, x + radius, y + radius, fill="#87CEEB", outline="#1f4e78", width=2)
            canvas.create_text(x, y, text=str(node.data), font=("Arial", 11, "bold"), fill="black")

        # Force macOS to flush and paint the canvas immediately
        root_win.update_idletasks()
        root_win.geometry(f"{width + 1}x{height + 1}+100+100")
        root_win.update()
        root_win.lift()
        root_win.focus_force()

        root_win.mainloop()

    def _assign_coords(self, node, depth, counter, coords):
        if node is None:
            return
        self._assign_coords(node.left, depth + 1, counter, coords)
        coords[node] = (counter[0], depth)
        counter[0] += 1
        self._assign_coords(node.right, depth + 1, counter, coords)

    def count_leaf_nodes(self):
        return self._count_leaf_nodes(self.root)

    def _count_leaf_nodes(self, node):
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        return self._count_leaf_nodes(node.left) + self._count_leaf_nodes(node.right)



if __name__ == "__main__":
    bst = BST()
    val_list = [50, 27, 16, 88, 34, 65, 52, 77, 93, 4, 12, 29, 44, 92]
    for val in val_list:
        bst.insert(val)

    print(f'Preorder: {bst.preorder()}')
    print(f'Postorder: {bst.postorder()}')
    print(f'Leaf nodes: {bst.count_leaf_nodes()}')

    bst.plot()
