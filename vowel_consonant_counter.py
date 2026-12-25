print("--- ĐẾM NGUYÊN ÂM VÀ PHỤ ÂM ---")
text = input("Nhập một chuỗi văn bản: ")
vowels = "aeiouAEIOU"
vowel_count = 0
consonant_count = 0
for char in text:
    if char.isalpha(): # Kiểm tra xem ký tự có phải là chữ cái không
        if char in vowels: # Kiểm tra xem ký tự có trong chuỗi nguyên âmkhông
            vowel_count += 1
    else:
        consonant_count += 1
# else: # Có thể thêm phần này để đếm các ký tự khác nếu muốn
# print(f"Bỏ qua ký tự không phải chữ cái: {char}")
print(f"Số nguyên âm: {vowel_count}")
print(f"Số phụ âm: {consonant_count}")