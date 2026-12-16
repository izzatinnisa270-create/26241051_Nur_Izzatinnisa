nama = input("Masukkan nama lengkap : ")
nim = input("Masukkan NIM : ")
nilai = float(input("Masukkan nilai akhir : "))
kehadiran = float(input("Masukkan kehadiran (%) : "))

if nilai >= 85:
    huruf = "A"
elif nilai >= 70:
    huruf = "B"
elif nilai >= 55:
    huruf = "C"
else:
    huruf = "D"

if nilai >= 70 and kehadiran >= 80:
    status = "Lulus"
else:
    status = "Tidak Lulus"

print("========== HASIL AKADEMIK ==========")
print("Nama         : ", nama)
print("NIM          : ", nim)
print("Nilai Akhir  : ", nilai)
print("Kehadiran    : ", kehadiran, "%")
print("Nilai Huruf  : ", huruf)
print("Status       : ", status)
print("=====================================")