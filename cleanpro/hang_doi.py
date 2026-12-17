"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng đơn giặt chờ giặt của tiệm CleanPro.

Đơn giặt đến trước được giặt trước. Mỗi phần tử trong hàng là mã đơn giặt (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (đơn giặt sắp được giặt)
        self.tail = None    # node cuối hàng (đơn giặt vừa đến)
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
        # HOAN_THIEN
        # pass
        new_node = Node(value)
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size +=1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        # HOAN_THIEN
        # pass
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        data = self.head.value
        self.head = self.head.next
        self._size -= 1
        return data
    
    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        # HOAN_THIEN
        # pass
        return self._size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Đơn giặt có mã đơn giặt value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        # PHA_2
        # pass
        if self.is_empty():
            return False
        cur: Node | None = self.head 
        prev: None | Node = None 
        while cur is not None:
            if cur.value == value:
                if prev is None:
                    self.head = self.head.next
                else:
                    prev.next = cur.next
                if cur.next is None:
                    self.tail = prev
                    if prev.next is not None:
                        prev.next = None 
                if self.head is None:
                    self.tail = None
                self._size -=1 
                return True 
            prev = cur
            cur = cur.next 
        return False
