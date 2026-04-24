import matplotlib.pyplot as plt


ton_kho = {
	"Balo": 150,
	"Tui xach": 80,
	"Vali": 120,
}


so_luong_vi_da = int(input("Vi da: "))
ton_kho["Vi da"] = so_luong_vi_da

ton_kho["Balo"] -= 30

print("\nTon kho hien tai:")
for ten_hang, so_luong in ton_kho.items():
	print(f"{ten_hang}: {so_luong}")


labels = list(ton_kho.keys())
sizes = list(ton_kho.values())

plt.figure(figsize=(7, 7))
plt.pie(
	sizes,
	labels=labels,
	autopct="%1.1f%%",
	startangle=90,
)
plt.title("Ty trong cac mat hang trong kho")
plt.axis("equal")
plt.show()
