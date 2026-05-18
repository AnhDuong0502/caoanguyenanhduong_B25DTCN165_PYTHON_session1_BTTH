import random

name_patient = input('Nhập tên bệnh nhân: ')
sex = input('Giới tính: ')
age = int(input('Năm sinh: '))
tele = input('Số điện thoại: ')
email = input('Email: ')
symptom = input('Triệu chứng ban đầu: ')
fee = float(input('Chi phí khám: '))

random_num = random.randint(100, 999)
BA_code = f'BN{age}{random_num}'


print("\n--- KIỂM TRA KIỂU DỮ LIỆU ---")
print('Tên:', type(name_patient))
print('Giới tính:', type(sex))
print('SĐT:', type(tele))
print('Năm sinh:', type(age))
print('Email:', type(email))
print('Triệu chứng:', type(symptom))
print('Chi phí:', type(fee))
print('Mã bệnh nhân:', type(BA_code))

# XUẤT THẺ BỆNH NHÂNprint("\n========= THẺ BỆNH NHÂN =========")
print("Mã bệnh nhân:", BA_code)
print("Tên:", name_patient)
print("Giới tính:", sex)
print("Năm sinh:", age)
print("SĐT:", tele)
print("Email:", email)
print("Triệu chứng:", symptom)
print("Chi phí khám:", fee, "VND")
print("=================================")