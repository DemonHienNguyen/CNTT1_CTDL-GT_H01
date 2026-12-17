# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên: Nguyễn Minh Hiển**
- **Lớp: CNTT1**
- **Link repository: [github.com/DemonHienNguyen/CNTT1_CTDL-GT_H01](https://github.com/DemonHienNguyen/CNTT1_CTDL-GT_H01)**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): Gemini**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**
  - [share.gemini.google/VvHdyfS9H4IL](https://share.gemini.google/VvHdyfS9H4IL)
  - 

## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [X] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file cleanpro/test_roi_hang.py.
>
> ```python
> def test_roi_don_giat_cuoi_hang():
>     q = LinkedQueue()
>     # Thêm 3 đơn giặt (đầu hàng -> cuối hàng: DG01 -> DG02 -> DG03)
>     q.enqueue("DG01")
>     q.enqueue("DG02")
>     q.enqueue("DG03")
>
>     # Cho đơn giặt cuối cùng ("DG03") rời hàng
>     assert q.roi_hang("DG03") is True
>     assert q.size() == 2
>
>     # Thêm 1 đơn giặt mới ("DG04") vào cuối hàng
>     q.enqueue("DG04")
>     assert q.size() == 3
>
>     # Kiểm tra thứ tự các đơn giặt trong hàng
>     assert q.to_list() == ["DG01", "DG02", "DG04"]
>
>
> def test_roi_don_giat_dau_hang():
>     q = LinkedQueue()
>     # Thêm 2 đơn giặt (DG01 ở đầu, DG02 ở cuối)
>     q.enqueue("DG01")
>     q.enqueue("DG02")
>
>     # Cho đơn giặt đầu ("DG01") rời hàng và kiểm tra giá trị trả về của roi_hang
>     ket_qua = q.roi_hang("DG01")
>     assert ket_qua is True
>     assert q.size() == 1
>
>     # Kiểm tra đơn giặt được dequeue() tiếp theo là "DG02"
>     assert q.dequeue() == "DG02"
>     assert q.is_empty() is True
> ```

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.12s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("DG-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có DG-111, đơn giặt đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng DG-111, DG-222, DG-333; đơn giặt cuối rời hàng, sau đó thêm DG-444
   roi_hang trả True; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm DG-444: to_list() = ['DG-111', 'DG-222', 'DG-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng DG-111, DG-222; gọi roi_hang("DG-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp                                                        | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
| -------------------------------------------------------------------- | --------------------------- | ------------------ |
| TH1. Hàng rỗng                                                     | Đúng so với mục 4.6     |                    |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng       | Đúng so với mục 4.6     |                    |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | Đúng so với mục 4.6     |                    |
| TH4. Mã đơn giặt không có trong hàng                          | Đúng so với mục 4.6     |                    |

### b) Độ phức tạp của roi_hang

| Bước                                                              | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                                                                      |
| ------------------------------------------------------------------- | ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| Tìm node có giá trị value                                       | O(n)                         | Trường hợp xấu nhất phải duyệt qua toàn bộ **$n$** node của danh sách khi node nằm ở cuối hoặc không tồn tại. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                         | Chỉ cần cập nhật lại vài con trỏ (`head`, `tail`, `prev.next`) và giảm `_size` với số thao tác cố định.          |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Đổi sang danh sách liên kết đôi, độ phức tạp của cả `roi_hang` **không giảm** (vẫn là **$O(n)$** ở trường hợp xấu nhất). Vì danh sách liên kết đôi vẫn phải duyệt tuần tự từ đầu để tìm node có giá trị `value`, trong khi bước gỡ node vốn đã là **$O(1)$** trên danh sách liên kết đơn khi giữ `prev`.
