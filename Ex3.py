try:
	can_nang_text = input("Nhap can nang (kg): ")
	chieu_cao_text = input("Nhap chieu cao (m): ")

	can_nang = float(can_nang_text)
	chieu_cao = float(chieu_cao_text)

	bmi = can_nang / (chieu_cao ** 2)

	if bmi < 18.5:
		phan_loai = "Gay"
	elif bmi < 25:
		phan_loai = "Binh thuong"
	else:
		phan_loai = "Thua can"

	print(f"BMI cua ban la: {bmi:.2f}")
	print(f"Phan loai: {phan_loai}")

except ValueError:
	print("Loi: Vui long nhap so hop le cho can nang va chieu cao.")
except ZeroDivisionError:
	print("Loi: Chieu cao khong duoc bang 0.")
