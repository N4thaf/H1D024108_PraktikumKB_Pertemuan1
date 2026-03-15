import numpy as np
import math

nilai_mahasiswa = []

mahasiswa1 = {"nama": "Budi", "nilai": 85}
mahasiswa2 = {"nama": "Sari", "nilai": 70}
mahasiswa3 = {"nama": "Doni", "nilai": 55.7}

nilai_mahasiswa.append(mahasiswa1)
nilai_mahasiswa.append(mahasiswa2)
nilai_mahasiswa.append(mahasiswa3)

semua_nilai = np.array([m["nilai"] for m in nilai_mahasiswa])

print("===== DAFTAR NILAI MAHASISWA =====")
print()

for mhs in nilai_mahasiswa:
    nama  = mhs["nama"]
    nilai = math.floor(mhs["nilai"])

    if nilai >= 80:
        grade = "A"
    elif nilai >= 70:
        grade = "B"
    elif nilai >= 60:
        grade = "C"
    else:
        grade = "D"

    print("Nama:", nama, "| Nilai:", nilai, "| Grade:", grade)

print()
print("Rata-rata kelas :", np.mean(semua_nilai))
print("Nilai tertinggi :", np.max(semua_nilai))
print("Nilai terendah  :", np.min(semua_nilai))