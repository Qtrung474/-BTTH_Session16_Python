def display_inventory(inventory):
    if not inventory:
        print("\nKho máu hiện chưa có túi máu nào.")
        return
        
    print("\n--- DANH SÁCH KHO MÁU ---")
    print(f"{'Mã Túi':<6} | {'Người Hiến':<16} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | {'Ngày Hết Hạn'}")
    print("-" * 62)
    
    total_volume = 0
    for bag in inventory:
        parts = bag.split("-")
        
        if len(parts) == 6:
            b_id, b_name, b_type, _, b_vol, b_exp = parts
            b_type += "-"
        else:
            b_id, b_name, b_type, b_vol, b_exp = parts
        
        print(f"{b_id:<6} | {b_name:<16} | {b_type:<8} | {b_vol + ' ml':<8} | {b_exp}")
        total_volume += int(b_vol)
        
    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    
    b_id = input("Nhập mã túi máu mới: ").strip().upper()
    if not b_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        
    for bag in inventory:
        if bag.split("-")[0] == b_id:
            print(f"\nLỗi: Mã túi máu {b_id} đã tồn tại! Vui lòng nhập mã khác.")
            return

    b_name = input("Nhập tên người hiến: ").strip().title()
    if not b_name:
        print("\nLỗi: Tên người hiến không được để trống!")
        return

    b_type = input("Nhập nhóm máu: ").strip().upper()
    
    raw_vol = input("Nhập thể tích (ml): ").strip()
    try:
        b_vol = int(raw_vol)
        if b_vol <= 0:
            print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
            return
    except ValueError:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    b_exp = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    new_bag = "-".join([b_id, b_name, b_type, str(b_vol), b_exp])
    inventory.append(new_bag)
    
    print(f"\nThành công: Đã nhập túi máu {b_id} vào kho!")


def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    b_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    
    if not b_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for i, bag in enumerate(inventory):
        parts = bag.split("-")
        if parts[0] == b_id:
            new_exp = input("Nhập ngày hết hạn mới: ").strip()
            parts[-1] = new_exp
            inventory[i] = "-".join(parts)
            print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {b_id}!")
            return
            
    print(f"\nLỗi: Không tìm thấy túi máu {b_id} trong kho!")


def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    b_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    
    if not b_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for i, bag in enumerate(inventory):
        if bag.split("-")[0] == b_id:
            inventory.pop(i)
            print(f"\nThành công: Đã xuất túi máu {b_id} khỏi kho!")
            return
            
    print(f"\nLỗi: Không tìm thấy túi máu {b_id} trong kho!")


def main():
    blood_inventory = [
        "BL001-Nguyen Van A-O+-250-31/12/2026",
        "BL002-Tran Thi B-A--350-15/11/2026",
        "BL003-Le Van C-AB+-250-20/10/2026"
    ]

    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == '1':
            display_inventory(blood_inventory)
        elif choice == '2':
            add_blood_bag(blood_inventory)
        elif choice == '3':
            update_expiry(blood_inventory)
        elif choice == '4':
            remove_blood_bag(blood_inventory)
        elif choice == '5':
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()