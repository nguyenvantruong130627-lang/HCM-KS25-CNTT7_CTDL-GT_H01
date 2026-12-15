"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng ô tô chờ sửa của gara AutoFix.

Ô tô đến trước được sửa trước. Mỗi phần tử trong hàng là mã phiếu sửa (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (ô tô sắp được sửa)
        self.tail = None    # node cuối hàng (ô tô vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        node = Node(value)
        if self.is_empty():
            # Hàng rỗng: head và tail cùng trỏ tới node mới
            self.head = self.tail = node
        else:
            # Nối node mới vào sau tail rồi cập nhật tail
            self.tail.next = node
            self.tail = node
        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        value = self.peek()  # Tự động raise IndexError("hàng đợi rỗng") nếu hàng rỗng
        self.head = self.head.next
        self._size -= 1
        if self._size == 0:
            # Đã lấy phần tử cuối cùng thì đưa cả head và tail về None
            self.tail = None
        return value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        return self._size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Ô tô có mã phiếu sửa value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        prev = None
        curr = self.head

        # Tìm node đầu tiên khớp value trong một lần duyệt O(n)
        while curr is not None and curr.value != value:
            prev = curr
            curr = curr.next

        # Không tìm thấy value (bao gồm cả trường hợp hàng rỗng)
        if curr is None:
            return False

        # Trường hợp xóa node đầu hàng
        if prev is None:
            self.head = curr.next
            if self.head is None:
                # Hàng chỉ có đúng 1 phần tử -> tail cũng trở thành None
                self.tail = None
        else:
            # Xóa node ở giữa hoặc cuối hàng
            prev.next = curr.next
            if curr is self.tail:
                # Xóa node cuối -> cập nhật lại tail về node đứng trước
                self.tail = prev

        self._size -= 1
        return True
