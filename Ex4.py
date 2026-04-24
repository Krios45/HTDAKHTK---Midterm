import random
import time


tu_vung = ["python", "apple", "river"]
tu_bi_mat = random.choice(tu_vung)

chu_da_doan = set()
so_luot_sai_toi_da = 5
so_luot_sai = 0

thoi_diem_bat_dau = time.time()

print("Tro choi doan chu cai - Mini Hangman")
print("Tu bi mat co", len(tu_bi_mat), "chu cai.")

while True:
	hien_thi = []
	for chu in tu_bi_mat:
		if chu in chu_da_doan:
			hien_thi.append(chu)
		else:
			hien_thi.append("_")

	print("\nTu hien tai:", " ".join(hien_thi))
	print("Luot sai con lai:", so_luot_sai_toi_da - so_luot_sai)

	if "_" not in hien_thi:
		thoi_gian_hoan_thanh = time.time() - thoi_diem_bat_dau
		print("Chuc mung! Ban da doan dung tu:", tu_bi_mat)
		print(f"Thoi gian hoan thanh: {thoi_gian_hoan_thanh:.2f} giay")

		with open("game_result.txt", "w", encoding="utf-8") as file:
			file.write("Ket qua: Thang\n")
			file.write(f"Tu bi mat: {tu_bi_mat}\n")
			file.write(f"Thoi gian hoan thanh: {thoi_gian_hoan_thanh:.2f} giay\n")
			file.write(f"So luot sai con lai: {so_luot_sai_toi_da - so_luot_sai}\n")
		break

	if so_luot_sai >= so_luot_sai_toi_da:
		print("Ban da het luot. Tu dung la:", tu_bi_mat)

		with open("game_result.txt", "w", encoding="utf-8") as file:
			file.write("Ket qua: Thua\n")
			file.write(f"Tu bi mat: {tu_bi_mat}\n")
			file.write("Thoi gian hoan thanh: Khong hoan thanh\n")
			file.write("So luot sai con lai: 0\n")
		break

	du_doan = input("Nhap 1 chu cai: ").strip().lower()

	if len(du_doan) != 1 or not du_doan.isalpha():
		print("Vui long nhap dung 1 chu cai.")
		continue

	if du_doan in chu_da_doan:
		print("Ban da doan chu nay roi.")
		continue

	chu_da_doan.add(du_doan)

	if du_doan in tu_bi_mat:
		print("Doan dung!")
	else:
		so_luot_sai += 1
		print("Doan sai!")

print("Da luu ket qua vao file game_result.txt")
