saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True : 
    print('''
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
''')
    choice = input("Vui lòng chọn chức năng (1-7): ").strip()
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
        continue
    choice = int(choice)
    if choice not in range(1, 8):
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
        continue

    match choice :
        case 1:
            if not saving_accounts:
                print("Danh sách sổ tiết kiệm hiện tại đang trống")
                continue
            print('Danh sách sổ tiết kiệm hiện tại:')
            for index, value in enumerate(saving_accounts, start=1):
                print(f"{index}. Mã sổ: {value['account_id']} | Khách hàng: {value['customer_name']} | Số tiền gửi: {value['balance']} | Kỳ hạn: {value['term_months']} tháng | Lãi suất: {value['interest_rate']}%/năm | Trạng thái: {value['status']}")
        case 2:
            new_id = input("- Nhập mã sổ tiết kiệm: ").strip().upper()
            new_name = input("- Nhập tên khách hàng: ").strip()
            new_balance = input("- Nhập số tiền gửi: ").strip()
            new_term = input("- Nhập kỳ hạn gửi theo tháng: ").strip()
            new_interest = input("- Nhập lãi suất năm: ").strip()

            if not new_balance.isdigit() or not new_term.isdigit():
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
            if not new_interest.replace(".", "", 1).isdigit():
                print("Lãi suất không hợp lệ!")
                continue

            new_balance = float(new_balance)
            new_term = int(new_term)
            new_interest = float(new_interest)

            if new_balance <= 0 or new_term <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
            if new_interest <= 0:
                print("Lãi suất không hợp lệ!")
                continue
            if not new_name:
                print("Lỗi! Tên khách hàng không được để trống.")
                continue

            for account in saving_accounts:
                if account["account_id"] == new_id:
                    print("Lỗi! Mã sổ tiết kiệm đã tồn tại.")
                    break
            else:
                if new_balance <= 0 or new_term <= 0 or new_interest <= 0:
                    print("Lỗi! Số tiền gửi, kỳ hạn và lãi suất phải là số dương.")
                    continue

                new_account = {
                    "account_id": new_id,
                    "customer_name": new_name,
                    "balance": new_balance,
                    "term_months": new_term,
                    "interest_rate": new_interest,
                    "status": "active"
                }
                saving_accounts.append(new_account)
                print("Đã thêm sổ tiết kiệm mới vào danh sách.")
        case 3:
            update_id = input("- Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            for index, account in enumerate(saving_accounts):
                if account["account_id"] == update_id:
                    if account["status"] != "active":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                        break

                    new_name = input("- Nhập tên khách hàng mới: ").strip()
                    new_balance = input("- Nhập số tiền gửi mới: ").strip()
                    new_term = input("- Nhập kỳ hạn mới theo tháng: ").strip()
                    new_interest = input("- Nhập lãi suất năm mới: ").strip()

                    if not new_balance.isdigit() or not new_term.isdigit():
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                        continue

                    if not new_interest.replace(".", "", 1).isdigit():
                        print("Lãi suất không hợp lệ!")
                        continue

                    new_balance = float(new_balance)
                    new_term = int(new_term)
                    new_interest = float(new_interest)

                    if not new_name:
                        print("Lỗi! Tên khách hàng không được để trống.")
                        break
                    if new_balance <= 0 or new_term <= 0 or new_interest <= 0:
                        print("Lỗi! Số tiền gửi, kỳ hạn và lãi suất phải là số dương.")
                        break

                    saving_accounts[index]["customer_name"] = new_name
                    saving_accounts[index]["balance"] = new_balance
                    saving_accounts[index]["term_months"] = new_term
                    saving_accounts[index]["interest_rate"] = new_interest
                    print("Đã cập nhật thông tin sổ tiết kiệm.")
                    break
            else:
                print("Không tìm thấy mã sổ tiết kiệm!")
        case 4:
            delete_id = input("- Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            for index, account in enumerate(saving_accounts):
                if account["account_id"] == delete_id:
                    if account["status"] == "closed":
                        print("Sổ tiết kiệm đã được tất toán trước đó!")
                        break
                    saving_accounts[index]["status"] = "closed"
                    print("Đã tất toán sổ tiết kiệm.")
                    break
            else:
                print("Không tìm thấy mã sổ tiết kiệm cần tất toán!")
        case 5:
            interest_id = input("- Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            for account in saving_accounts:
                if account["account_id"] == interest_id:
                    if account["status"] != "active":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                        break
                    interest_amount = account["balance"] * account["interest_rate"] / 100 * account["term_months"] / 12
                    total_amount = account["balance"] + interest_amount
                    print(f"Số tiền lãi dự kiến khi đến hạn: {interest_amount:.2f}")
                    print(f"Tổng tiền nhận khi đến hạn: {total_amount:.2f}")
                    break
            else:
                print("Không tìm thấy mã sổ tiết kiệm")
        case 6:
            check_id = input("- Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            actual_months = input("- Nhập số tháng thực gửi: ").strip()

            if not actual_months.isdigit():
                print("Số tháng thực gửi không hợp lệ!")
                continue

            actual_months = int(actual_months)

            if actual_months <= 0:
                print("Số tháng thực gửi không hợp lệ!")
                continue
            for account in saving_accounts:
                if account["account_id"] == check_id:
                    if account["status"] != "active":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                        break
                    if actual_months <= 0:
                        print("Lỗi! Số tháng thực gửi phải là số nguyên dương.")
                        break
                    if actual_months < account["term_months"]:
                        interest_amount = account["balance"] * 0.5 / 100 * actual_months / 12
                        total_amount = account["balance"] + interest_amount
                        print(f"Số tiền lãi khi rút trước hạn: {interest_amount:.2f}")
                        print(f"Tổng tiền nhận khi rút trước hạn: {total_amount:.2f}")
                    else:
                        interest_amount = account["balance"] * account["interest_rate"] / 100 * actual_months / 12
                        total_amount = account["balance"] + interest_amount
                        print(f"Số tiền lãi khi đủ kỳ hạn: {interest_amount:.2f}")
                        print(f"Tổng tiền nhận khi đủ kỳ hạn: {total_amount:.2f}")
                    break
            else:
                print("Không tìm thấy mã sổ tiết kiệm")
        case 7:
            print("Thoát chương trình. Hẹn gặp lại!")
            break
# input/ output : đầu vào nhập từ 1-7, đầu ra hiển thị danh sách stk, thông báo khi thêm, 
# cập nhật, xóa sổ tiết kiệm thành công hoặc lỗi, hiển thị số tiền lãi dự kiến và tổng tiền khi đến hạn hoặc rút trước hạn.
# giải pháp : sử dụng vòng lặp while để tạo menu chức năng, sử dụng match case để xử lý các lựa chọn của người dùng, sử dụng 
# list để lưu trữ thông tin sổ tiết kiệm và các thao tác thêm, cập nhật, xóa sổ tiết kiệm trong list.
# thuật toán :
# 1. Hiển thị menu chức năng
# 2. Nhận lựa chọn của người dùng
# 3. Xử lý lựa chọn bằng match case
# 4. Thực hiện các thao tác tương ứng với từng lựa chọn 
# 5. Kiểm tra điều kiện rút trước hạn và tính lãi dự kiến khi đến hạn hoặc rút trước hạn.
