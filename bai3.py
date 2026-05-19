name = input("Nhập họ tên bệnh nhân: ")
age = int(input("Nhập tuổi bệnh nhân: "))

if name.strip() == "":
    exit()
if age < 0 and age > 150:
    exit()

if age < 6:
    rank = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
elif age >= 80:
    rank = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
else:
    rank = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

print(f"Tên: {name}")
print(f"Tuổi: {age}")
print(f"Xếp loại: {rank}")