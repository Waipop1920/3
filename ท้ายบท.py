# กำหนดเซต a และ b
a = {10, 20, 30, 40, 50, 60}
b = {30, 40, 50, 60, 70, 80}

# 1. การรวมเซต (Union)
print("Union:", a | b)  # หรือ a.union(b)

# 2. ค่าที่อยู่ร่วมกัน (Intersection)
print("Intersection:", a & b)  # หรือ a.intersection(b)

# 3. ค่าที่อยู่ใน a แต่ไม่อยู่ใน b (Difference)
print("Difference (a - b):", a - b)

# 4. ค่าที่ไม่ซ้ำกันในทั้งสองเซต (Symmetric Difference)
print("Symmetric Difference:", a ^ b)  # หรือ a.symmetric_difference(b)
