
from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []
        self._lich_su = LinkedStack()
        self._lam_lai = LinkedStack()

    def dat_lich(self, bien_so):
        if bien_so in self.ds_lich:
            raise ValueError("Xe đã có lịch sạc")

        self.ds_lich.append(bien_so)
        self._lich_su.push(("dat", bien_so))
        self._lam_lai.clear()

    def huy_lich(self, bien_so):
        if bien_so not in self.ds_lich:
            return False

        vi_tri = self.ds_lich.index(bien_so)
        self.ds_lich.pop(vi_tri)

        self._lich_su.push(("huy", bien_so, vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None

        thao_tac = self._lich_su.pop()
        bien_so = thao_tac[1]

        if thao_tac[0] == "dat":
            self.ds_lich.pop()
        else:
            self.ds_lich.insert(thao_tac[2], bien_so)

        self._lam_lai.push(thao_tac)
        return bien_so

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None

        thao_tac = self._lam_lai.pop()
        bien_so = thao_tac[1]

        if thao_tac[0] == "dat":
            self.ds_lich.append(bien_so)
        else:
            self.ds_lich.pop(thao_tac[2])

        self._lich_su.push(thao_tac)
        return bien_so
