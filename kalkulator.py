berat = float(input("Masukkan berat badan (kg): "))
tinggi = float(input("Masukkan tinggi badan (m): "))

bmi = berat / (tinggi * tinggi)

print("Berat badan: " + str(berat) + " kg")
print("Tinggi badan: " + str(tinggi) + " m")
print("BMI Anda: " + str(round(bmi, 2)))