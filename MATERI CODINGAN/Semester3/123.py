class Sortir:
    def __init__(self, buah,jenis):
        self.__buah = buah
        self.__jenis=jenis

    def lihat_buah(self):
        return self.__buah

    def t(self,j):
        if j >0:
            self.__buah +=j
    def k(self,j):
        if j >0:
            self.__buah -=j
    def b(self,j):
        if j>0 :
            self.__buah //=j
        
s = Sortir(200)
print(s.lihat_buah())
s.t(20)
print(s.lihat_buah())
s.b(4)
print(s.lihat_buah())
