class parkir:
    def __init__(self,nomor_polisi,jenis,durasi=1,member=False):
        self.nomor_polisi = nomor_polisi      
        self.jenis = jenis                    
        self.member = member                  
        self.__durasi = 1                     
        
        if jenis =="motor":
            self.__tarif = 2000.0            
        elif jenis =="mobil":
            self.__tarif = 5000.0
        else:
            self.__tarif = 0.0
            print("jenis tidak tersedia")

        self.durasi = durasi                  

    @property
    def durasi(self):
        return self.__durasi

    @durasi.setter
    def durasi(self, durasi_baru):
        if isinstance(durasi_baru, int) and durasi_baru >= 1:
            self.__durasi = durasi_baru
        else:
            raise ValueError("durasi parkir minimal 1 jam")

    def informasi(self):
        print("Nomor Polisi:", self.nomor_polisi)
        print("Jenis Kendaraan:", self.jenis)
        print("Durasi Parkir:", self.durasi, "jam")
        print("Member:", "Ya" if self.member else "Tidak")
        print("Tarif per Jam: Rp", self.__tarif)

    def hitung_total(self, diskon=0):
        total = self.durasi * self.__tarif
        if self.member:
            diskon = diskon + 10
        total = total - (total * diskon / 100)
        return total

class tanpa_constructor:
    def informasi(self):
        print("Nomor Polisi:", self.nomor_polisi)

kendaraan1=parkir("N 1234 PP","motor")             
kendaraan2=parkir("N 4321 XX","mobil",2,True)      
kendaraan3=parkir("N 5678 MM","mobil",3)           

print("\nkendaraan 1")
kendaraan1.informasi()
print("total biaya:", kendaraan1.hitung_total())

print("\nkendaraan 2")
kendaraan2.informasi()
print("total biaya:", kendaraan2.hitung_total())

print("\nkendaraan 3")
kendaraan3.informasi()
print("total biaya:", kendaraan3.hitung_total())

print("\nmengubah satu objek tidak memengaruhi objek lain")
kendaraan3.durasi = 6
print("durasi kendaraan 1:", kendaraan1.durasi)
print("durasi kendaraan 2:", kendaraan2.durasi)
print("durasi kendaraan 3:", kendaraan3.durasi)

print("\n akses langsung atribut private")
try:
    print(kendaraan1.__durasi)
except AttributeError:
    print("erer")

print("\n setter menolak nilai negatif")
try:
    kendaraan1.durasi = -1
except ValueError as error:
    print("error:", error)

print("\nsetter menolak nilai bukan angka bulat")
try:
    kendaraan1.durasi = "dua"
except ValueError as error:
    print("error:", error)

print("\nsetter menerima nilai valid")
kendaraan1.durasi = 4
print("durasi kendaraan 1 sekarang:", kendaraan1.durasi)

print("\n kalau constructor tidak ada")
m=tanpa_constructor()
try:
    m.informasi()
except AttributeError:
    print("hasil")
m.nomor_polisi = "N 0000 ZZ"      
m.informasi()