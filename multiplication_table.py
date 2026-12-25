print("--- BẢNG CỬU CHƯƠNG ---")
try:
    number_str = input("Nhập một số nguyên (từ 2 đến 9) để in bảng cửu chương: ")
    number = int(number_str)
    if 2 <= number <= 9:
        print(f"\nBảng cửu chương của {number}:")
        for i in range(1, 11): # Lặp từ 1 đến 10
            result = number * i
            print(f"{number} x {i} = {result}")
    else:
        print("Lỗi: Vui lòng nhập số trong khoảng từ 2 đến 9.")
except ValueError:
    print("Lỗi: Vui lòng nhập một số nguyên hợp lệ.")