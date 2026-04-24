import re
from collections import Counter


def tach_tu(van_ban):
	van_ban_sach = re.sub(r"[.,!?;:]", " ", van_ban)
	danh_sach_tu = van_ban_sach.split()
	return danh_sach_tu


doan_van = input("Van ban: ").strip()

tu_goc = tach_tu(doan_van)
tu_thuong = [tu.lower() for tu in tu_goc]

print("\nDanh sach tu:", tu_goc)
print("Tong so tu:", len(tu_goc))

if tu_thuong:
	tan_suat = Counter(tu_thuong)
	tu_nhieu_nhat, so_lan = tan_suat.most_common(1)[0]
	print("Tu xuat hien nhieu nhat:", tu_nhieu_nhat)
	print("So lan xuat hien:", so_lan)
else:
	print("ko co tu")
