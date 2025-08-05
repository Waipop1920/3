# รับค่าอุณหภูมิหน่วยองศาเซลเซียสจากผู้ใช้
celsius = float(input("กรุณาใส่อุณหภูมิ (องศาเซลเซียส): "))

# คำนวณค่าองศาฟาเรนไฮต์และเคลวิน
fahrenheit = (9 / 5) * celsius + 32
kelvin = celsius + 273.15

# แสดงผลลัพธ์
print("ผลการแปลงอุณหภูมิ:")
print(f"- องศาเซลเซียส: {celsius:.2f} °C")
print(f"- ฟาเรนไฮต์: {fahrenheit:.2f} °F")
print(f"- เคลวิน: {kelvin:.2f} K")
