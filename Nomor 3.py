from abc import ABC, abstractmethod

class SusuProtein(ABC):
    def __init__(self, merk):
        self.merk = merk

    @abstractmethod
    def deskripsi(self):
        pass

class SusuWhey(SusuProtein):
    def deskripsi(self):
        print(f"{self.merk} adalah whey protein yang tinggi protein dan rendah kalori, cocok untuk cutting")

class SusuMass(SusuProtein):
    def deskripsi(self):
        print(f"{self.merk} adalah mass gainer yang tinggi protein dan kalori, cocok untuk bulking")

def tampilkan_deskripsi(SusuProtein):
    SusuProtein.deskripsi()

susu1 = SusuWhey("Vectorlab Master Whey")
susu2 = SusuMass("Vectorlab Master Mass")

tampilkan_deskripsi(susu1)
tampilkan_deskripsi(susu2)