data_absensi=["hadir","izin","hadir","sakit","hadir",]
print(f"data awal:{data_absensi}")

status_siswa_a= data_absensi[3]
print(f"status siswa a:{status_siswa_a}")

data_absensi[1]="hadir"
print(f"data setelah diubah:{data_absensi}")

print("\nLaporan Absensi:")
for indeks, status in enumerate(data_absensi):
    print(f"siswa ke-{indeks} : {status}")


nilai_ujian=[85,90,78,92,84]
nilai_ujian[2]=85
print(f"\nNilai Ujian setelah diubah: {nilai_ujian}")

print(f"\nNilai Ujian:")
for indeks, nilai in enumerate(nilai_ujian):
    print(f"siswa ke-{indeks} : {nilai}")
#jadikan nilai rata-rata
rata_rata=nilai_ujian