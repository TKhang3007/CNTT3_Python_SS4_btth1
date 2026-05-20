input_price_first = int(input("Nhap tong tien hoa don ban dau: "))
price = input_price_first * 0.1
if input_price_first >= 500000:
    print("Ban duoc giam 10% tren tong so tien")
else:
    print("Ban khong duoc giam gia")

total_price = input_price_first - price

print(f"Tong so tien ban phai tra la: {total_price}")