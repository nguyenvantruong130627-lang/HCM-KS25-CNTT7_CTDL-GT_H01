"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục autofix: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_o_to_cuoi_hang():
    q = LinkedQueue()
    for ma in ["PS-101", "PS-102", "PS-103"]:
        q.enqueue(ma)

    assert q.roi_hang("PS-103") is True
    assert q.to_list() == ["PS-101", "PS-102"]
    assert q.size() == 2

    # Thêm ô tô mới sau khi ô tô cuối rời hàng để xác minh tail đúng
    q.enqueue("PS-104")
    assert q.to_list() == ["PS-101", "PS-102", "PS-104"]


def test_roi_o_to_dau_hang():
    q = LinkedQueue()
    q.enqueue("PS-201")
    q.enqueue("PS-202")

    assert q.roi_hang("PS-201") is True
    assert q.to_list() == ["PS-202"]
    assert q.size() == 1
    assert q.dequeue() == "PS-202"
    assert q.is_empty() is True