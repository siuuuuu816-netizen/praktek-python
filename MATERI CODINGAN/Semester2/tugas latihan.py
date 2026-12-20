#soal 1
inputlampu=str(input("input lampu on/off: "))
if inputlampu=="on":
    print("lampu menyala")
elif inputlampu=="off":
    print("lampu mati")
else:
    print("anda salah meng input")  

#soal 2
hari=str(input("iput hari: "))
if hari=="senin" or hari=="selasa":
    print("memakai baju putih abu-abu")
elif hari=="rabu" or hari=="kamis":
    print("batik hitam")
elif hari=="jumat":
    print("memakai baju pramuka")
elif hari=="sabtu":
    print("olah raga")
else:
    print("anda salah meng input hari")