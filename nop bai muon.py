#1
def analyze_tuple(t):
    tong = sum(t)
    max_val = max(t)
    min_val = min(t)
    return tong, max_val, min_val

# Ví dụ
t = (1, 5, 3, 9, 2)
tong, lon_nhat, nho_nhat = analyze_tuple(t)
print("Tổng:", tong)
print("Giá trị lớn nhất:", lon_nhat)
print("Giá trị nhỏ nhất:", nho_nhat)
#2
def tinh_diem_trung_binh(diem_sinh_vien):
    if len(diem_sinh_vien) == 0:
        return 0
    tong = sum(diem_sinh_vien.values())
    return tong / len(diem_sinh_vien)

# Ví dụ
diem = {
    "Anh": 8.5,
    "Bình": 7.0,
    "Cường": 9.0
}

trung_binh = tinh_diem_trung_binh(diem)
print("Điểm trung bình của các sinh viên:", trung_binh)
#3
def kiem_tra_key(dic, key):
    if key in dic:
        print(f"Key '{key}' tồn tại trong dictionary.")
    else:
        print(f"Key '{key}' không tồn tại trong dictionary.")

# Ví dụ
diem = {"Anh": 8.5, "Bình": 7.0, "Cường": 9.0}

kiem_tra_key(diem, "Anh")      # tồn tại
kiem_tra_key(diem, "Dũng")     # không tồn tại
#4
class Hoa:
    def __init__(self, ten, mau):
        self.ten = ten
        self.mau = mau

# Tạo đối tượng
hoa1 = Hoa("Hồng", "Đỏ")

# In thông tin
print(f"Hoa: {hoa1.ten}, Màu: {hoa1.mau}")
#5
class Product:
    def __init__(self, price):
        self._price = 0
        self.set_price(price)

    def get_price(self):
        return self._price

    def set_price(self, value):
        if value > 0:
            self._price = value
        else:
            print("Giá phải lớn hơn 0.")

    def __str__(self):
        return f"Product price: {self._price}"

# Ví dụ
p = Product(-5)          # sẽ in lỗi
p.set_price(100)
print(p)
