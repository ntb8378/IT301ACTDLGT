from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong():
    q = LinkedQueue()
    assert q.is_empty() and q.size() == 0
    for thao_tac in (q.dequeue, q.peek):
        try:
            thao_tac()
        except IndexError as exc:
            assert str(exc) == "hàng đợi rỗng"
        else:
            assert False
    assert not q.roi_hang("X")


def test_queue_lay_het_them_lai():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.head is q.tail
    assert q.dequeue() == "A"
    assert q.head is None and q.tail is None and q.size() == 0
    q.enqueue("B")
    assert q.peek() == "B" and q.head is q.tail


def test_queue_roi_dau_giua_cuoi_duy_nhat():
    q = LinkedQueue()
    for x in (1, 2, 3, 4):
        q.enqueue(x)
    assert q.roi_hang(1) and q.head.value == 2 and q.size() == 3
    assert q.roi_hang(3) and q.to_list() == [2, 4]
    assert q.roi_hang(4) and q.tail is q.head and q.tail.next is None
    assert q.roi_hang(2) and q.is_empty() and q.tail is None and q.size() == 0
    q.enqueue(9)
    assert q.to_list() == [9]


def test_queue_chi_xoa_gia_tri_dau():
    q = LinkedQueue()
    for x in (1, 2, 1):
        q.enqueue(x)
    assert q.roi_hang(1)
    assert q.to_list() == [2, 1] and q.size() == 2
    assert not q.roi_hang(3) and q.to_list() == [2, 1]


def test_stack_rong():
    s = LinkedStack()
    for thao_tac in (s.pop, s.peek):
        try:
            thao_tac()
        except IndexError as exc:
            assert str(exc) == "ngăn xếp rỗng"
        else:
            assert False
    assert s.is_empty() and s.size() == 0


def test_stack_clear_va_them_lai():
    s = LinkedStack()
    s.push(1)
    s.push(2)
    assert s.peek() == 2 and s.size() == 2
    assert s.pop() == 2 and s.size() == 1
    s.clear()
    assert s.head is None and s.size() == 0
    s.push(3)
    assert s.pop() == 3 and s.is_empty()


def test_lich_huy_khoi_phuc_vi_tri():
    l = LichSac()
    for x in ("A", "B", "C"):
        l.dat_lich(x)
    assert l.huy_lich("B")
    assert l.ds_lich == ["A", "C"]
    assert l.hoan_tac() == "B" and l.ds_lich == ["A", "B", "C"]
    assert l.lam_lai() == "B" and l.ds_lich == ["A", "C"]


def test_lich_thao_tac_moi_xoa_redo():
    l = LichSac()
    l.dat_lich("A")
    l.dat_lich("B")
    l.hoan_tac()
    l.dat_lich("C")
    assert l.lam_lai() is None and l.ds_lich == ["A", "C"]
    assert l.hoan_tac() == "C"
    assert l.huy_lich("A")
    assert l.lam_lai() is None


def test_lich_that_bai_khong_xoa_redo():
    l = LichSac()
    assert l.hoan_tac() is None and l.lam_lai() is None
    l.dat_lich("A")
    l.dat_lich("B")
    l.hoan_tac()
    try:
        l.dat_lich("A")
    except ValueError as exc:
        assert str(exc) == "Xe đã có lịch sạc"
    else:
        assert False
    assert not l.huy_lich("Z")
    assert l.lam_lai() == "B" and l.ds_lich == ["A", "B"]


def test_lich_nhieu_hoan_tac():
    l = LichSac()
    l.dat_lich("A")
    l.dat_lich("B")
    l.huy_lich("A")
    assert l.hoan_tac() == "A" and l.ds_lich == ["A", "B"]
    assert l.hoan_tac() == "B" and l.ds_lich == ["A"]
    assert l.lam_lai() == "B" and l.ds_lich == ["A", "B"]
    assert l.lam_lai() == "A" and l.ds_lich == ["B"]