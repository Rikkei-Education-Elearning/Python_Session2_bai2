# toán tử logic bị sử dụng sai là or, phải sử dụng and
# vì sử dụng or nên chỉ cần 1 trong 2 đúng thì vẫn ra kết quả 
# and là cả 2 đều phải đúng còn or là chỉ cần 1 trong 2 đúng

print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra điều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")