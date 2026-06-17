"""
Câu 1:Vì sao bị `AttributeError`?
Trong `Warrior.__init__()`, lập trình viên không gọi hàm khởi tạo của lớp cha nên các thuộc tính `name`, `hp`, `attack_power` không được tạo. Khi truy cập `w1.name` sẽ báo lỗi `AttributeError`.
Thiếu dòng:
    super().__init__(name, hp, attack_power)

Câu 2:Nếu không dùng `super()` thì gọi thế nào?
Có thể gọi trực tiếp:
    Character.__init__(self, name, hp, attack_power)

Câu 3: Sau khi sửa lỗi 1, dòng `if w1 > w2:` lỗi gì?
Lỗi:
    TypeError
Vì Python không biết cách so sánh hai đối tượng `Warrior` bằng dấu `>`.

Câu 4: Cần thêm Magic Method nào?
Cần thêm:
    def __gt__(self, other):
Phương thức này nhận 2 tham số là `self` và `other`, dùng để định nghĩa cách hoạt động của toán tử `>`.

"""
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power


class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    # Operator Overloading cho dấu >
    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()


w1 = Warrior("Arthur", 1000, 150, 50)      # 200
w2 = Warrior("Lancelot", 900, 180, 10)     # 190

print(f"Chiến binh {w1.name} xuất trận!")

if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")