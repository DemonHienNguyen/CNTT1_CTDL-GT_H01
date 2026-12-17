 
"""Mục 4.3 và 4.4: danh sách lịch nhận đồ trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def clear(self):
        self._items.clear()


class LichNhan:
    def __init__(self):
        self.ds_nhan = []
        self._lich_su = ArrayStack()
        self._lam_lai = ArrayStack()

    def dat_nhan(self, ma_don_giat):
        self.ds_nhan.append(ma_don_giat)
        self._lich_su.push(("dat", ma_don_giat))
        self._lam_lai.clear()

    def huy_nhan(self, ma_don_giat):
        for vi_tri, ma in enumerate(self.ds_nhan):
            if ma == ma_don_giat:
                del self.ds_nhan[vi_tri]
                self._lich_su.push(("huy", ma_don_giat, vi_tri))
                self._lam_lai.clear()
                return True
        return False

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None

        data = self._lich_su.pop()
        self._lam_lai.push(data)
        if data[0] == "huy":
            self.ds_nhan.insert(data[2], data[1])
        else:
            for vi_tri in range(len(self.ds_nhan) - 1, -1, -1):
                if self.ds_nhan[vi_tri] == data[1]:
                    del self.ds_nhan[vi_tri]
                    break
        return data[1]

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None

        data = self._lam_lai.pop()
        self._lich_su.push(data)
        if data[0] == "huy":
            vi_tri = data[2]
            if vi_tri < len(self.ds_nhan) and self.ds_nhan[vi_tri] == data[1]:
                del self.ds_nhan[vi_tri]
            else:
                vi_tri = self.ds_nhan.index(data[1])
                del self.ds_nhan[vi_tri]
        else:
            self.ds_nhan.append(data[1])
        return data[1]