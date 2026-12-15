"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục smilecare: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""

"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue."""
from hang_doi import LinkedQueue


def test_roi_benh_nhan_cuoi_hang():
    hang_doi = LinkedQueue()

    hang_doi.enqueue("BN001")
    hang_doi.enqueue("BN002")
    hang_doi.enqueue("BN003")

    assert hang_doi.roi_hang("BN003") is True

    hang_doi.enqueue("BN004")

    assert hang_doi.to_list() == ["BN001", "BN002", "BN004"]


def test_roi_benh_nhan_dau_hang():
    hang_doi = LinkedQueue()

    hang_doi.enqueue("BN001")
    hang_doi.enqueue("BN002")

    ket_qua = hang_doi.roi_hang("BN001")

    assert ket_qua is True
    assert hang_doi.dequeue() == "BN002"
    assert hang_doi.is_empty()
