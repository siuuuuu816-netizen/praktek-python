n=int(input("n"))
print("masukanan jumlah anak ayam:",n)
if n<=0:
    print("bukan desimal")
else:
    print("desimal")
    for i in range(n,0,-1):
        if i==1:
            print("Anak ayam turunlah 1, mati satu tinggal induknya")
        else:
            print("Anak ayam turunlah",i,", mati satu tinggal",i-1)
