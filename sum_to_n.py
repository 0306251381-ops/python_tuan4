print("--- TÍNH TỔNG TỪ 1 ĐẾN N ---")
try:
        n_str = input("Nhập một số nguyên dương N: ")
        n = int(n_str)
        if n > 0:
            total_sum = 0 # Biến để lưu trữ tổng
            for i in range(1, n + 1): # Lặp từ 1 đến N
                total_sum += i # Tích lũy tổng
                print(f"Tổng các số từ 1 đến {n} là: {total_sum}")
        else:
            print("Lỗi: Vui lòng nhập một số nguyên dương.")
except ValueError:
        print("Lỗi: Vui lòng nhập một số nguyên hợp lệ.")