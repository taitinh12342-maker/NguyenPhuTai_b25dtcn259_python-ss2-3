full_name = input("Nhập họ và tên bệnh nhân : ")
age = int(input("Nhập tuổi của bệnh nhân : "))

if full_name == "" or (age < 0 and age > 150 ) :
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    exit()
    
if age < 6 :
    ranking = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
elif age > 80 :
    ranking = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
else :
    ranking = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
    

print("\n --- Phiếu khám bệnh điện tử --- \n")
print(f"Tên : {full_name}")
print(f"Tuổi : {age}")
print(f"Kết quả phân luồng : {ranking}")
