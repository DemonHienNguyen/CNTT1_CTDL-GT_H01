"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    # Thêm 3 đơn giặt (đầu hàng -> cuối hàng: DG01 -> DG02 -> DG03)
    q.enqueue("DG01")
    q.enqueue("DG02")
    q.enqueue("DG03")

    # Cho đơn giặt cuối cùng ("DG03") rời hàng
    assert q.roi_hang("DG03") is True
    assert q.size() == 2

    # Thêm 1 đơn giặt mới ("DG04") vào cuối hàng
    q.enqueue("DG04")
    assert q.size() == 3

    # Kiểm tra thứ tự các đơn giặt trong hàng
    assert q.to_list() == ["DG01", "DG02", "DG04"]


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    # Thêm 2 đơn giặt (DG01 ở đầu, DG02 ở cuối)
    q.enqueue("DG01")
    q.enqueue("DG02")

    # Cho đơn giặt đầu ("DG01") rời hàng và kiểm tra giá trị trả về của roi_hang
    ket_qua = q.roi_hang("DG01")
    assert ket_qua is True
    assert q.size() == 1

    # Kiểm tra đơn giặt được dequeue() tiếp theo là "DG02"
    assert q.dequeue() == "DG02"
    assert q.is_empty() is True