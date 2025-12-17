from binary_tree import LinkedBinaryTree

class MinPriorityQueueList:
    def __init__(self):
        self.data = []

    def __len__(self):
        return len(self.data)

    def get_min(self):
        return self.data[0]

    def _get_left_child_index(self, index):
        left_child_index = index * 2 + 1
        if left_child_index >= len(self.data):
            return None
        return left_child_index

    def _get_right_child_index(self, index):
        right_child_index = index * 2 + 2
        if right_child_index >= len(self.data):
            return None
        return right_child_index

    def _downheap(self, index):
        left_child_index = self._get_left_child_index(index)
        right_child_index = self._get_right_child_index(index)
        if left_child_index or right_child_index:
            smallest_child_index = left_child_index
            if right_child_index and self.data[right_child_index].__compare__(self.data[left_child_index]) < 0:
                smallest_child_index = right_child_index
            if self.data[index].__compare__(self.data[smallest_child_index]) > 0:
                self._swap(index, smallest_child_index)
                self._downheap(smallest_child_index)

    def remove(self):
        data = self.data[0]
        item = self.data.pop()
        if len(self.data):
            self.data[0] = item
        self._downheap(0)
        return data

    def _get_parent_index(self, index):
        return (index - 1) // 2

    def _upheap(self, index):
        if index != 0:
            parent_index = self._get_parent_index(index)
            if self.data[index].__compare__(self.data[parent_index]) < 0:
                self._swap(index, parent_index)
                self._upheap(parent_index)

    def _swap(self, index, parent_index):
        temp = self.data[index]
        self.data[index] = self.data[parent_index]
        self.data[parent_index] = temp

    def add(self, data):
        self.data.append(data)
        self._upheap(len(self.data) - 1)


#Sorting Class
class SortableItem:
    def __init__(self, data):
        self.data = data

    def __compare__(self, other):
        # Return a negative value if self is less than other, positive if greater, and zero if equal
        if self.data < other.data:
            return -1
        elif self.data > other.data:
            return 1
        return 0

    def __repr__(self):
        return f"SortableItem({self.data})"