import json
import time

giris_dosyasi = input("JSON dosyasının adını gir ")

with open(giris_dosyasi, "r") as f:
    veriler = json.load(f)

kume1 = set(veriler["liste1"])
kume2 = set(veriler["liste2"])


sonuclar = {}

basla = time.time()
birlesim = list(kume1.union(kume2))
bitis = time.time()
sonuclar["birlesim"] = birlesim
sonuclar["birlesim_sure"] = bitis - basla

basla = time.time()
kesisim = list(kume1.intersection(kume2))
bitis = time.time()
sonuclar["kesisim"] = kesisim
sonuclar["kesisim_sure"] = bitis - basla

basla = time.time()
fark = list(kume1.difference(kume2))
bitis = time.time()
sonuclar["fark"] = fark
sonuclar["fark_sure"] = bitis - basla


with open("sonuc.json", "w") as f:
    json.dump(sonuclar, f, indent=4)

print("bitti 'sonuc.json' oldu")
