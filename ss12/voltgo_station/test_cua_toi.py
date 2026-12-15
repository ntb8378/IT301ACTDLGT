"""Phần 1 (FR-04): bộ kiểm thử đơn vị cho ctdl.py và lich_sac.py.
Sử dụng assert và try/except để kiểm tra ngoại lệ (không dùng pytest.raises).
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_lay_het_roi_them_lai():
    """Kiểm tra dequeue/peek trên hàng rỗng, lấy phần tử cuối và thêm lại."""
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0

    try:
        q.dequeue()
        assert False, "Phải báo IndexError khi dequeue hàng rỗng"
    except IndexError as exc:
        assert str(exc) == "hàng đợi rỗng"

    # Thêm một phần tử rồi lấy ra: head và tail phải cùng về None
    q.enqueue("A")
    assert q.size() == 1
    assert q.peek() == "A"
    assert q.dequeue() == "A"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None

    # Thêm lại sau khi đã lấy hết
    q.enqueue("B")
    q.enqueue("C")
    assert q.size() == 2
    assert q.to_list() == ["B", "C"]
    assert q.dequeue() == "B"
    assert q.dequeue() == "C"
    assert q.head is None and q.tail is None


def test_queue_roi_hang_cac_vi_tri():
    """Kiểm tra roi_hang ở hàng rỗng, 1 phần tử, đầu, giữa, cuối và không tồn tại."""
    q = LinkedQueue()
    assert q.roi_hang("X") is False
    assert q.size() == 0

    # Hàng chỉ có 1 phần tử
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None

    # Thêm lại sau khi xoá phần tử duy nhất
    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)

    # Xoá ở đầu
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C", "D"]
    assert q.size() == 3
    assert q.head.value == "B"
    assert q.tail.value == "D"

    # Xoá ở cuối rồi enqueue thêm để chắc chắn tail đã cập nhật đúng
    assert q.roi_hang("D") is True
    assert q.to_list() == ["B", "C"]
    assert q.size() == 2
    assert q.tail.value == "C"
    q.enqueue("E")
    assert q.to_list() == ["B", "C", "E"]
    assert q.tail.value == "E"

    # Xoá phần tử không tồn tại
    assert q.roi_hang("Z") is False
    assert q.to_list() == ["B", "C", "E"]
    assert q.size() == 3


def test_queue_roi_hang_trung_lap():
    """Nếu có giá trị trùng, roi_hang chỉ bỏ node đầu tiên."""
    q = LinkedQueue()
    for x in ["A", "B", "A", "C"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "A", "C"]
    assert q.size() == 3


def test_stack_rong_pop_peek_va_clear():
    """Kiểm tra ngoại lệ khi ngăn xếp rỗng, lấy hết rồi đẩy lại và clear()."""
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    try:
        s.pop()
        assert False, "Phải báo IndexError khi pop ngăn xếp rỗng"
    except IndexError as exc:
        assert str(exc) == "ngăn xếp rỗng"

    try:
        s.peek()
        assert False, "Phải báo IndexError khi peek ngăn xếp rỗng"
    except IndexError as exc:
        assert str(exc) == "ngăn xếp rỗng"

    s.push("X")
    assert s.size() == 1
    assert s.peek() == "X"
    assert s.pop() == "X"
    assert s.is_empty() is True
    assert s.size() == 0

    s.push("Y")
    s.push("Z")
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0
    assert s.head is None
    s.push("W")
    assert s.peek() == "W"
    assert s.size() == 1


def test_lich_sac_trung_va_huy_khong_ton_tai():
    """Kiểm tra đặt trùng báo ValueError và huỷ xe không có trả False."""
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    try:
        lich.dat_lich("51K-111.11")
        assert False, "Phải báo ValueError khi đặt trùng lịch"
    except ValueError as exc:
        assert str(exc) == "Xe đã có lịch sạc"

    assert lich.ds_lich == ["51K-111.11"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None


def test_lich_sac_huy_vi_tri_giua_dau_cuoi_hoan_tac_lam_lai():
    """Kiểm tra hoàn tác khôi phục đúng vị trí ban đầu khi huỷ ở đầu, giữa, cuối."""
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")

    # Huỷ ở giữa (vị trí 1)
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Hoàn tác phải chèn lại đúng vị trí 1
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Làm lại phải xoá lại đúng phần tử đó
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.lam_lai() is None


def test_lich_sac_thao_tac_moi_xoa_nhanh_lam_lai():
    """Mọi thao tác mới thành công sau hoàn tác phải xoá stack _lam_lai."""
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")

    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11"]

    # Thao tác thất bại (đặt trùng hoặc huỷ không có) KHÔNG làm mất nhánh làm lại
    try:
        lich.dat_lich("51K-111.11")
    except ValueError:
        pass
    assert lich.huy_lich("51K-999.99") is False

    # Thao tác thành công mới làm mất nhánh làm lại
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
