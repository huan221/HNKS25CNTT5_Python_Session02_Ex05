patient_name = input("Nhập họ tên bệnh nhân (VD: Nguyễn Văn A): ").strip()

patient_age = int(input("Nhập tuổi (VD: 25): "))

spo2_level = int(input("Nhập nồng độ oxy SpO2 (0-100). VD: 98: "))

heart_rate = int(input("Nhập nhịp tim (bpm). VD: 75: "))

has_insurance = input("Bạn có BHYT không? (chỉ nhập 'yes' hoặc 'no'): ").strip().lower()

if spo2_level < 90 or heart_rate > 120:
    triage = "ĐỎ - CẤP CỨU KHẨN"
elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage = "VÀNG - THEO DÕI SÁT"
else:
    triage = "XANH - KHÁM THƯỜNG"

base_fee = 500000

if patient_age < 6 or patient_age >= 80:
    final_fee = 0
elif has_insurance == "yes":
    final_fee = base_fee * 0.5
else:
    final_fee = base_fee

print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")
print("Tên bệnh nhân:", patient_name)
print("Tuổi:", patient_age)
print("SpO2:", spo2_level, "%")
print("Nhịp tim:", heart_rate, "bpm")
print("Phân luồng:", triage)
print("Tạm ứng viện phí:", int(final_fee), "VNĐ")

print("\n===== SYSTEM LOG =====")
print("patient_name:", type(patient_name))
print("patient_age:", type(patient_age))
print("spo2_level:", type(spo2_level))
print("heart_rate:", type(heart_rate))
print("has_insurance:", type(has_insurance))
print("final_fee:", type(final_fee))