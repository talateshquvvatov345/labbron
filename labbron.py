"""LabBron: laboratoriya uskunalarini band qilish tizimi."""
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Uskuna:
    kod: str
    nomi: str
    turi: str


class Ossillograf(Uskuna):
    max_soat = 2


class Generator(Uskuna):
    max_soat = 3


class Multimetr(Uskuna):
    max_soat = 4


class UskunaFabrikasi:                      # Factory Method (yaratuvchi)
    _turlar = {"ossillograf": Ossillograf, "generator": Generator,
               "multimetr": Multimetr}

    @classmethod
    def yarat(cls, turi, kod, nomi):
        if turi not in cls._turlar:
            raise ValueError(f"Noma'lum uskuna turi: {turi}")
        return cls._turlar[turi](kod, nomi, turi)


class Kuzatuvchi(ABC):                      # Observer (xulq-atvor)
    @abstractmethod
    def yangilash(self, xabar): ...


class TalabaXabarnomasi(Kuzatuvchi):
    def __init__(self, ism):
        self.ism, self.xabarlar = ism, []

    def yangilash(self, xabar):
        self.xabarlar.append(xabar)
        print(f"{self.ism} uchun xabar: {xabar}")


class Katalog:
    def __init__(self):
        self.uskunalar = {}

    def qosh(self, uskuna):
        self.uskunalar[uskuna.kod] = uskuna

    def qidir(self, matn):
        matn = matn.strip().lower()
        if not matn:
            return []
        return [u for u in self.uskunalar.values() if matn in u.nomi.lower()]


class BandlovJurnali:
    def __init__(self):
        self.bandlar = []

    def bosh_mi(self, kod, boshi, oxiri):
        for k, _, b, o in self.bandlar:
            if k == kod and boshi < o and oxiri > b:
                return False
        return True

    def yoz(self, kod, talaba, boshi, oxiri):
        self.bandlar.append((kod, talaba, boshi, oxiri))

    def ochir(self, kod, talaba, boshi):
        for band in self.bandlar:
            if band[:3] == (kod, talaba, boshi):
                self.bandlar.remove(band)
                return True
        return False


class BandlovFasadi:                        # Facade (tuzilmaviy)
    def __init__(self, katalog, jurnal):
        self.katalog, self.jurnal = katalog, jurnal
        self.kuzatuvchilar = {}

    def kutishga_yozil(self, kod, kuzatuvchi):
        self.kuzatuvchilar.setdefault(kod, []).append(kuzatuvchi)

    def band_qil(self, kod, talaba, boshi, oxiri):
        uskuna = self.katalog.uskunalar.get(kod)
        if uskuna is None:
            return "Xato: bunday uskuna topilmadi"
        if oxiri <= boshi:
            return "Xato: tugash vaqti boshlanishdan keyin bo'lsin"
        if oxiri - boshi > uskuna.max_soat:
            return f"Xato: {uskuna.max_soat} soatdan ortiq band qilib bo'lmaydi"
        if not self.jurnal.bosh_mi(kod, boshi, oxiri):
            return "Xato: bu vaqt band, boshqa vaqtni tanlang"
        self.jurnal.yoz(kod, talaba, boshi, oxiri)
        return "Band qilindi"

    def bekor_qil(self, kod, talaba, boshi):
        if not self.jurnal.ochir(kod, talaba, boshi):
            return "Xato: bunday band topilmadi"
        for k in self.kuzatuvchilar.get(kod, []):
            k.yangilash(f"{self.katalog.uskunalar[kod].nomi} bo'shadi")
        return "Bekor qilindi"


class HisobotStrategiyasi(ABC):              # Strategy (refaktoring)
    @abstractmethod
    def yarat(self, bandlar): ...


class MatnHisobot(HisobotStrategiyasi):
    def yarat(self, bandlar):
        return "\n".join(f"{k}: {t} {b}-{o}" for k, t, b, o in bandlar)


class CsvHisobot(HisobotStrategiyasi):
    def yarat(self, bandlar):
        qatorlar = ["kod,talaba,boshi,oxiri"]
        qatorlar += [",".join(map(str, x)) for x in bandlar]
        return "\n".join(qatorlar)


def hisobot(bandlar, strategiya):
    return strategiya.yarat(bandlar)


def demo_tizim():
    katalog = Katalog()
    for turi, kod, nomi in [("ossillograf", "OS-1", "Rigol DS1054Z"),
                            ("generator", "GN-1", "UNI-T UTG932E"),
                            ("multimetr", "MM-1", "Fluke 17B+")]:
        katalog.qosh(UskunaFabrikasi.yarat(turi, kod, nomi))
    return BandlovFasadi(katalog, BandlovJurnali())


if __name__ == "__main__":
    t = demo_tizim()
    print("Qidiruv:", [u.nomi for u in t.katalog.qidir("rigol")])
    print(t.band_qil("OS-1", "Aziz", 10, 12))
    print(t.band_qil("OS-1", "Malika", 11, 13))
    t.kutishga_yozil("OS-1", TalabaXabarnomasi("Malika"))
    print(t.bekor_qil("OS-1", "Aziz", 10))
    t.band_qil("GN-1", "Aziz", 9, 11)
    print(hisobot(t.jurnal.bandlar, CsvHisobot()))
