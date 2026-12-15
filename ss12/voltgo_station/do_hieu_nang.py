"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    # HOAN_THIEN
    ket_qua = []
    for n in cac_n:
        ds_list = list(range(n))

        def lay_het_list():
            while ds_list:
                ds_list.pop(0)

        ms_list = round(timeit.timeit(lay_het_list, number=1) * 1000, 1)

        hang_doi = LinkedQueue()
        for i in range(n):
            hang_doi.enqueue(i)

        def lay_het_linked():
            while not hang_doi.is_empty():
                hang_doi.dequeue()

        ms_linked = round(timeit.timeit(lay_het_linked, number=1) * 1000, 1)

        dq = deque(range(n))

        def lay_het_deque():
            while dq:
                dq.popleft()

        ms_deque = round(timeit.timeit(lay_het_deque, number=1) * 1000, 1)

        ket_qua.append((n, ms_list, ms_linked, ms_deque))
    return ket_qua
