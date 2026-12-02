# LabBron

Laboratoriya uskunalarini (ossillograf, generator, multimetr) band qilish tizimi.
"Dasturiy injiniringga kirish" fanidan 3-topshiriq loyihasi.

## Dizayn patternlari
- Factory Method: `UskunaFabrikasi`
- Facade: `BandlovFasadi`
- Observer: `Kuzatuvchi`, `TalabaXabarnomasi`
- Strategy (refaktoring): `HisobotStrategiyasi`

## Ishga tushirish
```
pip install pytest coverage
python labbron.py
python -m pytest -q
coverage run --include=labbron.py -m pytest -q && coverage report
```

## Tarkib
- `labbron.py` - asosiy kod
- `test_labbron.py` - 12 ta test (qamrov 92%)
- `prototip/index.html` - bosiladigan prototip
- `docs/` - diagrammalar va ekran maketlari
