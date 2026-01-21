berat = float(input("Masukkan berat badan (kg): "))
print()
tinggi = float(input("Masukkan tinggi badan (m): "))

bmi = berat / (tinggi * tinggi)

print()
print("Berat badan: " + str(berat) + " kg")
print("Tinggi badan: " + str(tinggi) + " m")
print("BMI Anda: " + str(round(bmi, 2)))

if bmi < 18.5:
    print("Kategori: Berat Badan Kurang")
    print("Saran: Anda perlu menambah berat badan. Konsultasikan dengan dokter atau ahli gizi untuk program nutrisi yang tepat.")
elif 18.5 <= bmi < 25:
    print("Kategori: Berat Badan Ideal")
    print("Saran: Pertahankan pola hidup sehat dengan olahraga teratur dan nutrisi seimbang.")
elif 25 <= bmi < 30:
    print("Kategori: Berat Badan Berlebih")
    print("Saran: Mulai kurangi berat badan dengan olahraga dan diet sehat.")
else:
    print("Kategori: Obesitas")
    print("Saran: Segera konsultasikan dengan dokter untuk program penurunan berat badan yang aman.")