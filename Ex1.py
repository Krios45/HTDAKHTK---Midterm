tasks = []

print("Nhap cac cong viec can lam trong ngay.")
print("Nhan Enter tren dong trong de ket thuc.")

while True:
	task = input("Nhap cong viec: ").strip()

	if task == "":
		break

	tasks.append(task)

print("\nDanh sach cong viec:")

with open("todo_list.txt", "w", encoding="utf-8") as file:
	if not tasks:
		print("Khong co cong viec nao.")
	else:
		for index, task in enumerate(tasks, start=1):
			numbered_task = f"{index}. {task}"
			print(numbered_task)
			file.write(numbered_task + "\n")

