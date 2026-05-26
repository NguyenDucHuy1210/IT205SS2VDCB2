try:
    donor_age = int(input("Nhập tuổi người hiến máu: "))
    donor_weight = float(input("Nhập cân nặng người hiến máu (kg): "))
    
    print("\n--- KẾT QUẢ KIỂM TRA ---")
    
    # Sử dụng toán tử and để bắt buộc thỏa mãn ĐỒNG THỜI cả 2 điều kiện
    if donor_age >= 18 and donor_weight >= 50:
        print("KẾT LUẬN: ĐỦ ĐIỀU KIỆN HIẾN MÁU")
    else:
        print("KẾT LUẬN: KHÔNG ĐỦ ĐIỀU KIỆN")
        print("LÝ DO:")
        
        # Liệt kê chi tiết lý do vi phạm quy chuẩn y tế
        if donor_age < 18:
            print(f"- Chưa đủ tuổi quy định (Hiện tại: {donor_age} tuổi, yêu cầu: >= 18 tuổi)")
        if donor_weight < 50:
            print(f"- Không đủ cân nặng quy định (Hiện tại: {donor_weight} kg, yêu cầu: >= 50 kg)")

except ValueError:
    print("Lỗi: Vui lòng nhập đúng định dạng số cho Tuổi và Cân nặng!")