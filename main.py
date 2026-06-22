from devices import *
from gateways import *
from utils import *

devices_list = []
current_device = None
def main():
    while True:

        print("\n===== RIKKEI SMART FACTORY IOT SIMULATOR =====")
        print("1. Đăng ký thiết bị")
        print("2. Xem thông tin")
        print("3. Check-in giờ vận hành")
        print("4. Diagnostic")
        print("5. Operator Overloading")
        print("6. Export dữ liệu")
        print("7. Thoát")

        choice = input("Chọn chức năng (1-7): ")

        if choice == "1":

            kind = input("1.Robot 2.Sensor 3.Hybrid: ")

            code = input("Nhập mã thiết bị 10 ký tự: ")

            if not BaseDevice.validate_device_code(code):
                print(
                    "[Lỗi] (ERR-IOT-01): Mã thiết bị không hợp lệ! "
                    "Phải gồm đúng 10 ký tự và bắt đầu bằng tiền tố quy định."
                )
                continue

            name = input("Nhập tên thiết bị: ")

            if kind == "1":
                current_device = ProductionRobot(code, name)

            elif kind == "2":
                current_device = ThermalSensor(code, name)

            else:
                current_device = HybridSmartActuator(code, name)

            devices_list.append(current_device)

            print("[Thành công]: Đăng ký thiết bị thành công!")
            print("Tên thiết bị:", current_device.device_name)

        elif choice == "2":

            if current_device is None:
                print(
                    "[Lỗi] (ERR-IOT-02): Thao tác bị từ chối! "
                    "Hệ thống chưa có thông tin thiết bị hoạt động."
                )
                continue

            print("Loại thiết bị:", type(current_device).__name__)
            print("Nhà máy:", current_device.factory_name)
            print("Mã:", current_device.device_code)
            print("Tên:", current_device.device_name)
            print("Số giờ:", current_device.operating_hours)

            mro_chain = " -> ".join(
                cls.__name__
                for cls in type(current_device).mro()
            )

            print("[Hệ thống MRO]:", mro_chain)

        elif choice == "7":
            print(
                "Cảm ơn bạn đã sử dụng hệ thống Quản lý Thiết bị "
                "Rikkei Smart Factory IoT Pro!"
            )
            break

        else:
            print(
                "[Lỗi] (ERR-IOT-06): Lựa chọn không hợp lệ! "
                "Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 7."
            )

if __name__ == "__main__":
    main()