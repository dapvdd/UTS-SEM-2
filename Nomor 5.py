class Rekening:
    def __init__(self, nama, no_rekening, saldo):
        self.nama = nama
        self.no_rekening = no_rekening
        self.saldo = saldo

    def setor_tunai(self, nominal_setor):
        self.saldo += nominal_setor
        print(f"{self.nama} berhasil setor tunai sebesar Rp{nominal_setor}")

    def tarik_tunai(self, nominal_tarik):
        if nominal_tarik <= self.saldo:
            self.saldo -= nominal_tarik
            print(f"{self.nama} berhasil tarik tunai sebesar Rp{nominal_tarik}")
        else:
            print(f"{self.nama} tidak dapat tarik tunai karena saldo anda tidak mencukupi.")

class Nasabah(Rekening):
    def tampilkan_data(self):
        print("* Data Nasabah *")
        print(f"Nama         : {self.nama}")
        print(f"No. Rekening : {self.no_rekening}")
        print(f"Saldo        : Rp{self.saldo:,.2f}")
        print()

nasabah1 = Nasabah("Budi", 5555, 500000.0)
nasabah2 = Nasabah("Wati", 6666, 2000000.0)

print("Data Sebelum Transaksi:")
nasabah1.tampilkan_data()
nasabah2.tampilkan_data()

print("Transaksi ATM:")
nasabah1.setor_tunai(1000000.0)  
nasabah2.tarik_tunai(1000000.0)  
print()

print("Data Setelah Transaksi:")
nasabah1.tampilkan_data()
nasabah2.tampilkan_data()
