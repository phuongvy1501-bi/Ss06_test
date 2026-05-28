# CÂU 2: 
print()  

total_damaged_items = 0

while True:
    items_count = int(input("Nhập số lượng hàng lỗi của quầy (nhập -1 để kết thúc): "))

    if items_count == -1:
        break

    total_damaged_items += items_count

print(f"Tổng số hàng lỗi thu hồi trong ngày là: {total_damaged_items}")

