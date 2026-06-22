class MQTTEngineGateway:

    def process_stream(self, device):

        print("[Hệ thống MQTT Engine]: Đang khởi tạo băng thông kết nối dữ liệu IoT...")
        print("Xác thực cổng ngoại vi bằng Duck Typing thành công!")
        print(
            f"Dữ liệu của thiết bị {device.device_code} "
            f"đã được đóng gói và xuất chuỗi luồng thành công."
        )


class ERPReportGateway:

    def process_stream(self, device):

        print("[ERP Gateway]: Đang đồng bộ dữ liệu lên hệ thống ERP...")
        print("Xác thực cổng ngoại vi bằng Duck Typing thành công!")
        print(
            f"Dữ liệu của thiết bị {device.device_code} "
            f"đã được đồng bộ thành công."
        )