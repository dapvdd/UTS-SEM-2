class KonversiJarak:
    def __init__(self, mil):
        self.mil = mil

    def kilometer(self):
        return self.mil * 1.609

mil_input = float(input("Masukkan jarak dalam mil : "))
konversi = KonversiJarak(mil_input)
kilometer = konversi.kilometer()

print(f"{mil_input} mil sama dengan {kilometer} kilometer")
