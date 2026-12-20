import numpy as np


def supheli_mi(saatler, durumlar):
    basarisizlar = []
    i = 0
    while i < len(saatler):
        if durumlar[i] == 1:
            i += 1
            continue
        basarisizlar.append(saatler[i])
        i += 1

    sonuc = False
    for a in range(len(basarisizlar)):
        sayac = 0
        for b in range(len(basarisizlar)):
            fark = basarisizlar[b] - basarisizlar[a]
            if fark >= 0 and fark <= 5:
                sayac += 1
        if sayac >= 5:
            sonuc = True
            break

    return sonuc


def risk_hesapla(bilgi):
    basarisiz = np.sum(bilgi["durumlar"] == 0)
    puan = basarisiz * 5

    supheli = supheli_mi(bilgi["saatler"], bilgi["durumlar"])
    bilgi["supheli"] = supheli
    if supheli:
        puan += 40

    tekil_ip = []
    for ip in bilgi["ipler"]:
        if ip in tekil_ip:
            continue
        tekil_ip.append(ip)

    if len(tekil_ip) >= 3:
        puan += 25

    gece = np.sum(bilgi["saatler"] < 300)
    if gece >= 3:
        puan += 10

    return puan, basarisiz


kullanicilar = {}

for i in range(1, 101):
    ad = "kullanici_" + str(i)

    if i <= 5:
        rol = "yonetici"
    else:
        rol = "normal"

    saatler = np.arange(20, 1220, 200) + i

    if i % 25 == 0:
        saatler = np.array([100, 101, 102, 103, 104, 400])
        durumlar = np.array([0, 0, 0, 0, 0, 1])
        ipler = ["10.0.0.1", "10.0.0.2", "10.0.0.3", "10.0.0.1"]
    elif i % 10 == 0:
        durumlar = np.array([0, 1, 0, 1, 1, 1])
        ipler = ["192.168.1.1", "192.168.1.2", "192.168.1.3"]
    else:
        durumlar = np.array([1, 1, 0, 1, 1, 1])
        ipler = ["192.168.1.1"]

    kullanicilar[ad] = {
        "rol": rol,
        "saatler": saatler,
        "durumlar": durumlar,
        "ipler": ipler
    }

kullanicilar["kullanici_1"]["saatler"] = np.array([600, 601, 602, 603, 604, 900])
kullanicilar["kullanici_1"]["durumlar"] = np.array([0, 0, 0, 0, 0, 1])
kullanicilar["kullanici_1"]["ipler"] = ["10.0.0.1", "10.0.0.2", "10.0.0.3"]

kullanicilar["kullanici_42"]["saatler"] = np.array([120, 121, 122, 123, 124, 125, 125])
kullanicilar["kullanici_42"]["durumlar"] = np.array([0, 0, 0, 0, 0, 0, 0])
kullanicilar["kullanici_42"]["ipler"] = ["10.0.0.1", "10.0.0.2", "10.0.0.3", "10.0.0.4"]

en_riskli = ""
max_risk = 0
en_basarisiz = ""
max_basarisiz = 0
kilitlenen = 0

for isim, bilgi in kullanicilar.items():
    puan, basarisiz = risk_hesapla(bilgi)
    bilgi["risk"] = puan
    bilgi["basarisiz"] = basarisiz

    if puan > max_risk:
        max_risk = puan
        en_riskli = isim

    if basarisiz > max_basarisiz:
        max_basarisiz = basarisiz
        en_basarisiz = isim

    if puan > 80 and bilgi["rol"] == "yonetici":
        bilgi["kilitli"] = False
    elif puan > 80:
        bilgi["kilitli"] = True
        kilitlenen += 1
    else:
        bilgi["kilitli"] = False

print("En riskli kullanıcı:", en_riskli, "Risk:", max_risk)
print("En fazla başarısız giriş:", en_basarisiz, "Sayı:", max_basarisiz)
print("Kilitlenen hesap sayısı:", kilitlenen)