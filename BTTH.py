import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[logging.StreamStream(sys.stdout)]
)

def show_devices(device_list):
    if not device_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return
    print("————— DANH SÁCH THIẾT BỊ GIÁM SÁT —————")
    print(f"{'MÃ TB'} | {'VỊ TRÍ PHÂN XƯỞNG'} | {'CHỈ SỐ CŨ'} | {'CHỈ SỐ MỚI'} | {'TRẠNG THÁI'}")
    print("-" * 68)
    for dev in device_list:
        print(f"{dev['id']} | {dev['location']} | {dev['old_index']} | {dev['new_index']} | {dev['status']}")
    print("-" * 68)

def update_indices(device_list):
    print("————— CẬP NHẬT CHỈ SỐ ĐIỆN —————")
    dev_id = input("Nhập mã thiết bị: ").strip()
    
    target_device = None
    for dev in device_list:
        if dev['id'] == dev_id:
            target_device = dev
            break
            
    if not target_device:
        print(f"[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống")
        return

    while True:
        try:
            old_val = int(input("Nhập chỉ số cũ: "))
            if old_val < 0:
                print("Chỉ số cũ phải lớn hơn hoặc bằng 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ.")

    while True:
        try:
            new_val = int(input("Nhập chỉ số mới: "))
            if new_val < 0:
                print("Chỉ số mới phải lớn hơn hoặc bằng 0. Vui lòng nhập lại.")
                continue
            if new_val < old_val:
                print(f"[Lỗi] (ERR-E02): Chỉ số mới không được nhỏ hơn chỉ số cũ. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ.")

    target_device['old_index'] = old_val
    target_device['new_index'] = new_val
    print(f"[Thành công]: Thiết bị {dev_id} đã được cập nhật số liệu mới")

def activate_warning(device_list):
    print("————— KÍCH HOẠT TRẠNG THÁI CẢNH BÁO —————")
    dev_id = input("Nhập mã thiết bị cần duyệt: ").strip()
    
    target_device = None
    for dev in device_list:
        if dev['id'] == dev_id:
            target_device = dev
            break
            
    if not target_device:
        print(f"[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống")
        return

    if target_device['status'] == 'Overload':
        print(f"[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
        return

    consumption = target_device['new_index'] - target_device['old_index']
    print(f"Tìm thấy thiết bị tại: {target_device['location']} (Lượng tiêu thụ: {consumption} kWh)")
    
    if consumption > 5000:
        logging.warning(f"[Cảnh báo]: Thiết bị {dev_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!")
        target_device['status'] = 'Overload'
        print(f"[Thành công]: Thiết bị {dev_id} đã được kích hoạt trạng thái OVERLOAD!")
    else:
        print(f"[Thông báo]: Thiết bị {dev_id} có mức tiêu thụ an toàn ({consumption} kWh). Không kích hoạt cảnh báo.")

def calculate_energy_financials(device_list):
    total_consumption = 0
    for dev in device_list:
        total_consumption += (dev['new_index'] - dev['old_index'])
        
    base_rate = 3000
    total_cost_before_discount = total_consumption * base_rate
    
    if total_consumption >= 50000:
        discount_rate = 3
    else:
        discount_rate = 0
        
    final_cost = int(total_cost_before_discount * (1 - discount_rate / 100))
    return (total_consumption, discount_rate, final_cost)

def display_financials(financial_tuple):
    total_consumption, discount_rate, final_cost = financial_tuple
    print("————— BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG —————")
    print(f"+ Tổng lượng điện tiêu thụ thực tế: {total_consumption:,} kWh")
    print(f"+ Tỷ lệ chiết khấu áp dụng từ nhà nước: {discount_rate}%")
    print(f"+ Tổng chi phí năng lượng phải trả sau chiết khấu: {final_cost:,} VND")

def show_menu():
    print("   SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN   ")
    print("1. Xem danh sách thiết bị giám sát")
    print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
    print("3. Kích hoạt trạng thái cảnh báo quá tải")
    print("4. Tính tổng lượng điện & Chi phí năng lượng")
    print("5. Thoát chương trình")

def main():
    devices = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
    ]
    
    while True:
        show_menu()
        try:
            choice = int(input("Mời chọn chức năng (1-5): "))
        except ValueError:
            print("Vui lòng nhập một số nguyên từ 1 đến 5.")
            continue
            
        if choice == 1:
            show_devices(devices)
        elif choice == 2:
            update_indices(devices)
        elif choice == 3:
            activate_warning(devices)
        elif choice == 4:
            financial_data = calculate_energy_financials(devices)
            display_financials(financial_data)
        elif choice == 5:
            print("Cảm ơn bạn đã sử dụng phần mềm Smart Energy Monitor!")
            print("[Chương trình kết thúc]")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 5.")

if __name__ == "__main__":
    main()