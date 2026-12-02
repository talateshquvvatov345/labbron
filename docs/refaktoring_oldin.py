def hisobot(bandlar, tur):
    if tur == "matn":
        return "\n".join(f"{k}: {t} {b}-{o}" for k, t, b, o in bandlar)
    elif tur == "csv":
        qatorlar = ["kod,talaba,boshi,oxiri"]
        qatorlar += [",".join(map(str, x)) for x in bandlar]
        return "\n".join(qatorlar)
    raise ValueError("Noma'lum format")
