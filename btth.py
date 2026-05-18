import random

full_name = input("Nhập tên bệnh nhân: ")
gender = input("Nhập giới tính: ")
birth_year = int(input("Nhập năm sinh: "))

phone = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
symptom = input("Nhập triệu chứng ban đầu: ")
exam_fee = float(input("Nhập chi phí khám: "))


random_number = random.randint(100, 999)

patient_id = "BN" + str(birth_year) + str(random_number)


print("         THẺ BỆNH NHÂN")


print(f"Mã bệnh nhân      : {patient_id}")
print(f"Họ tên            : {full_name}")
print(f"Giới tính         : {gender}")
print(f"Năm sinh          : {birth_year}")
print(f"Số điện thoại     : {phone}")
print(f"Email             : {email}")
print(f"Triệu chứng       : {symptom}")
print(f"Chi phí khám      : {exam_fee}")


print("===== KIỂM TRA KIỂU DỮ LIỆU =====")

print("Tên bệnh nhân     :", type(full_name))
print("Giới tính         :", type(gender))
print("Năm sinh          :", type(birth_year))
print("Số điện thoại     :", type(phone))
print("Email             :", type(email))
print("Triệu chứng       :", type(symptom))
print("Chi phí khám      :", type(exam_fee))