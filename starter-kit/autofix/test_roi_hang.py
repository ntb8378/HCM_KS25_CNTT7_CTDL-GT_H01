"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục autofix: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_o_to_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("PS-111")
    q.enqueue("PS-222")
    q.enqueue("PS-333")

    assert q.roi_hang("PS-333") is True
    assert q.to_list() == ["PS-111", "PS-222"]
    assert q.size() == 2

    q.enqueue("PS-444")
    assert q.to_list() == ["PS-111", "PS-222", "PS-444"]

    assert q.dequeue() == "PS-111"
    assert q.dequeue() == "PS-222"
    assert q.dequeue() == "PS-444"

    assert q.is_empty()
    assert q.head is None
    assert q.tail is None


def test_roi_o_to_dau_hang():
    q = LinkedQueue()
    q.enqueue("PS-111")
    q.enqueue("PS-222")

    assert q.roi_hang("PS-111") is True
    assert q.to_list() == ["PS-222"]
    assert q.size() == 1

    assert q.dequeue() == "PS-222"
    assert q.is_empty()
    assert q.head is None
    assert q.tail is None
