class Universitet:
    def ish_kuni_boshlash(self):
        pass

    def maosh_hisoblash(self, soat):
        pass


class Talaba(Universitet):
    def ish_kuni_boshlash(self):
        return "Darslarga qatnashadi"

    def maosh_hisoblash(self, soat):
        return 0  # talabada maosh yo'q


class Oqituvchi(Universitet):
    def __init__(self, soat_narx):
        self.soat_narx = soat_narx

    def ish_kuni_boshlash(self):
        return "Dars o'tadi"

    def maosh_hisoblash(self, soat):
        return self.soat_narx * soat

    def dars_otish(self, fan):
        return f"{fan} fanidan dars o'tdi"


class Xodim(Universitet):
    def __init__(self, kunlik_tarif):
        self.kunlik_tarif = kunlik_tarif

    def ish_kuni_boshlash(self):
        return "Ishlaydi"

    def maosh_hisoblash(self, soat):
        return self.kunlik_tarif * soat


# --- maoshlar hisoblash ---
royxat = [
    Talaba(),
    Oqituvchi(50000),
    Xodim(20000)
]

maoshlar = sum(item.maosh_hisoblash(160) for item in royxat)  # 160 soat = 1 oy

print("Oylik jami maosh:", maoshlar)
print("Oqituvchi darsi:", royxat[1].dars_otish("Matematika"))
