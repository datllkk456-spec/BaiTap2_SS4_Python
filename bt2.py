total = 0
count = 0
number_days = 8
for i in range(1, number_days):
    revenue = int(input(f"Nhập doanh thu Ngày {i}: "))
    total += revenue
    if revenue >= 5000000:
        count += 1

print("-- BÁO CÁO DOANH THU TUẦN RIKKEI STORE")
print("Tổng doanh thu cả tuần:", total, "VND")
print("Doanh thu trung bình mỗi ngày:", total / number_days , "VND")
print("Số ngày đạt doanh thu mục tiêu (≥ 5,000,000 VND):", count, "ngày")