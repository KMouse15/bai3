import datetime


def calculate_eta(depart_time, duration_min):
    depart_datetime = datetime.datetime.strptime(
        depart_time,
        "%Y-%m-%d %H:%M:%S"
    )

    eta = depart_datetime + datetime.timedelta(minutes=duration_min)

    return eta


def show_eta(flights):
    print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")

    flight_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()

    for flight in flights:
        if flight["flight_id"] == flight_id:
            eta = calculate_eta(
                flight["depart_time"],
                flight["duration_min"]
            )

            print(
                "-> Chuyến bay "
                + flight_id
                + " cất cánh lúc: "
                + flight["depart_time"]
            )

            print("-> Thời gian hạ cánh dự kiến (ETA):", eta)
            return

    print("Lỗi: Không tìm thấy mã chuyến bay!")