import pytest
from labbron import *


@pytest.fixture
def t():
    return demo_tizim()


def test_tc01_qidirish(t):
    assert [u.kod for u in t.katalog.qidir("rigol")] == ["OS-1"]

def test_tc02_bosh_qidiruv(t):
    assert t.katalog.qidir(" ") == []

def test_tc03_band_qilish(t):
    assert t.band_qil("OS-1", "Aziz", 10, 12) == "Band qilindi"

def test_tc04_kesishgan_vaqt(t):
    t.band_qil("OS-1", "Aziz", 10, 12)
    assert t.band_qil("OS-1", "Malika", 11, 13).startswith("Xato")

def test_tc05_ketma_ket_vaqt(t):
    t.band_qil("OS-1", "Aziz", 10, 12)
    assert t.band_qil("OS-1", "Malika", 12, 14) == "Band qilindi"

def test_tc06_teskari_vaqt(t):
    assert t.band_qil("OS-1", "Aziz", 14, 12).startswith("Xato")

def test_tc07_limit(t):
    assert t.band_qil("OS-1", "Aziz", 10, 13).startswith("Xato")

def test_tc08_notogri_kod(t):
    assert t.band_qil("XX-9", "Aziz", 10, 11).startswith("Xato")

def test_tc09_xabarnoma(t):
    k = TalabaXabarnomasi("Malika")
    t.band_qil("OS-1", "Aziz", 10, 12)
    t.kutishga_yozil("OS-1", k)
    t.bekor_qil("OS-1", "Aziz", 10)
    assert k.xabarlar == ["Rigol DS1054Z bo'shadi"]

def test_tc10_notogri_tur():
    with pytest.raises(ValueError):
        UskunaFabrikasi.yarat("lazer", "L-1", "X")

def test_tc11_hisobot():
    b = [("OS-1", "Aziz", 10, 12)]
    assert hisobot(b, MatnHisobot()) == "OS-1: Aziz 10-12"
    assert hisobot(b, CsvHisobot()).splitlines()[1] == "OS-1,Aziz,10,12"

def test_tc12_yoq_bandni_bekor_qilish(t):
    assert t.bekor_qil("OS-1", "Aziz", 10).startswith("Xato")
