n=int(input("input nilain n"))
if n<=0:
    print("bukan bilangan desimal")
else:
    total=0
    print("bilangan desimal")
    for n in range(1,n+1):
        if n    %4==0:
                total=total+n
    print("hasila setelah dibagi 4:",total)