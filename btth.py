branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False] 

while True:
    print('''
        ===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
        1. Hiển thị báo cáo doanh thu tổng hợp
        2. Thống kê chi nhánh Cao nhất / Thấp nhất
        3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
        4. Thoát chương trình
        ================================================ 
          
        ''')
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    match choice:
        case "1" : 
            print(f"--- BÁO CÁO DOANH THU TỔNG HỢP ---")
            print(f"{'Tên cơ sở':<25} | {'Doanh thu':<15} | {'Trạng thái':<15}")    
            print("-"*55)
            for index,value in enumerate(daily_revenues):
                print(f"{branch_names[index]:<25} | {daily_revenues[index]:<15} | {"Đạt" if target_achieved[index] else "Không đạt":<15} ")
            print("-"*55)
            print(f"=> TỔNG DOANH THU TOÀN VÙNG : {sum(daily_revenues)}")
            
        case "2": 
            min_revenue = min(daily_revenues)
            max_revenue = max(daily_revenues)
            
            min_index = daily_revenues.index(min_revenue)
            max_index = daily_revenues.index(max_revenue)
            
            print("--- THỐNG KÊ CƠ SỞ NỔI BẬT ---")
            print(f"Cơ sở có doanh thu CAO NHẤT :  {branch_names[max_index]} ({max_revenue})")
            print(f"Cơ sở có doanh thu THẤP NHẤT : {branch_names[min_index]} ({min_revenue})")
            
        case "3":
            failed_branches = []
            for i,branch in enumerate(branch_names):
                if not  target_achieved[i]  :
                    failed_branches.append(branch)
            
            print("--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---")
            print(failed_branches) 
            
        case "4" :
            print("Hệ thống ghi nhận dữ liệu hoàn tất . Tạm biệt!!!")
            break
        case _: 
            print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")