import os


def create_folder(folder_name):
    print("----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")

    if os.path.exists(folder_name):
        print("Thư mục đã tồn tại, bỏ qua bước khởi tạo")
    else:
        print(
            "[SYSTEM] Thư mục '"
            + folder_name
            + "' chưa tồn tại. Đang tiến hành khởi tạo..."
        )
        os.mkdir(folder_name)
        print("[SYSTEM] Tạo thư mục thành công!")