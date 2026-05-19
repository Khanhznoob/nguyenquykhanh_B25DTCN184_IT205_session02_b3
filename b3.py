# input nhap ho ten va tuoi cua benh nhan
# output neu du lieu hop le in ra phieu kham va phan luong

# su dung if else de kiem tra du lieu va phan luong

name = input("Nhap ho ten benh nhan: ")
if name() == "":
    print("Khong duoc de trong")
    exit()
age = int(input("Nhap tuoi: "))
if not(0 < age < 150):
    print("Tuoi khong hop le")
    exit()
elif age < 6:
    print("Ho ten:", name)
    print("Tuoi:", age)
    print("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
elif age >= 80:
    print("Ho ten:", name)
    print("Tuoi:", age)
    print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")
else:
    print("Ho ten:", name)
    print("Tuoi:", age)
    print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")