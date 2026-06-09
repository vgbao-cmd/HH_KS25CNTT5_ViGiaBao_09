tickets = []


def print_ticket(list_ticket):
    if len(list_ticket) == 0:
        print("Danh sách rỗng")
        return

    for item in list_ticket:
        print(
            f"Mã định danh: {item['id']} | "
            f"Khiếu nại: {item['report']} | "
            f"Tên khách hàng: {item['name']} | "
            f"Thời gian xử lý cam kết: {item['time_ck']} | "
            f"Thời gian xử lý thực tế: {item['time_tt']} | "
            f"Chỉ số thời gian chênh lệch: {item['time_cl']} | "
            f"Trạng thái vi phạm SLA: {item['status']}"
        )


def check_time(time_tt, time_ck):
    time = time_tt - time_ck

    if time < 0:
        status = "Hoàn hảo"
    elif time == 0:
        status = "Đạt chuẩn"
    elif 1 <= time < 20:
        status = "Cảnh báo"
    else:
        status = "Nghiêm trọng"

    return time, status


def add_ticket(list_ticket):
    while True:
        new_id = input("Mời nhập mã định danh: ")

        if new_id == "":
            print("Không được để trống")
            continue

        check = False
        for item in list_ticket:
            if item["id"] == new_id:
                check = True
                break

        if check:
            print("Mã đã tồn tại")
            continue

        break

    while True:
        new_report = input("Mời nhập nội dung khiếu nại: ")
        if new_report == "":
            print("Nội dung không được để trống")
            continue
        break

    while True:
        new_name = input("Mời nhập tên khách hàng: ")
        if new_name == "":
            print("Không được để trống")
            continue
        break

    while True:
        try:
            new_timeck = int(input("Mời nhập thời gian cam kết: "))
            if new_timeck < 0:
                print("Phải >= 0")
                continue
            break
        except ValueError:
            print("Chỉ nhập số")

    while True:
        try:
            new_timett = int(input("Mời nhập thời gian thực tế: "))
            if new_timett < 0:
                print("Phải >= 0")
                continue
            break
        except ValueError:
            print("Chỉ nhập số")

    time_cl, status = check_time(new_timett, new_timeck)

    list_ticket.append(
        {
            "id": new_id,
            "report": new_report,
            "name": new_name,
            "time_ck": new_timeck,
            "time_tt": new_timett,
            "time_cl": time_cl,
            "status": status,
        }
    )

    print("Thêm ticket thành công")


def update_ticket(list_ticket):
    ticket_id = input("Nhập mã ticket cần cập nhật: ")

    for item in list_ticket:
        if item["id"] == ticket_id:
            while True:
                try:
                    new_timett = int(
                        input("Nhập thời gian xử lý thực tế mới: ")
                    )
                    if new_timett < 0:
                        print("Phải >= 0")
                        continue
                    break
                except ValueError:
                    print("Chỉ nhập số")

            item["time_tt"] = new_timett
            item["time_cl"], item["status"] = check_time(
                item["time_tt"],
                item["time_ck"]
            )

            print("Cập nhật thành công")
            return

    print("Không tìm thấy ticket")


def delete_ticket(list_ticket):
    ticket_id = input("Nhập mã ticket cần xóa: ")

    for item in list_ticket:
        if item["id"] == ticket_id:
            list_ticket.remove(item)
            print("Xóa thành công")
            return

    print("Không tìm thấy ticket")


def search_ticket(list_ticket):
    keyword = input("Nhập từ khóa tìm kiếm: ").lower()

    found = False

    for item in list_ticket:
        if (
            keyword in item["id"].lower()
            or keyword in item["name"].lower()
            or keyword in item["report"].lower()
        ):
            print(
                f"Mã định danh: {item['id']} | "
                f"Khiếu nại: {item['report']} | "
                f"Tên khách hàng: {item['name']} | "
                f"Trạng thái SLA: {item['status']}"
            )
            found = True

    if not found:
        print("Không tìm thấy ticket")


while True:
    print("\n1. Hiển thị danh sách chi tiết")
    print("2. Tiếp nhận ticket mới")
    print("3. Cập nhật tiến độ xử lý")
    print("4. Xóa ticket khỏi hệ thống")
    print("5. Tìm kiếm yêu cầu hỗ trợ")
    print("6. Thống kê chất lượng dịch vụ")
    print("7. Phân loại trạng thái SLA tự động")
    print("8. Thoát")

    try:
        choice = int(input("Mời nhập lựa chọn: "))
    except ValueError:
        print("Vui lòng nhập số")
        continue

    match choice:
        case 1:
            print_ticket(tickets)

        case 2:
            add_ticket(tickets)

        case 3:
            update_ticket(tickets)

        case 4:
            delete_ticket(tickets)

        case 5:
            search_ticket(tickets)

        case 8:
            print("Kết thúc chương trình!!!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")