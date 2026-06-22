import logging

logging.basicConfig(
    filename="iot_system.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def export_telemetry_data(data_gateway, device_object):

    try:
        data_gateway.process_stream(device_object)

    except AttributeError:

        logging.error(
            "ERR-IOT-05: Gateway không tương thích."
        )

        print(
            "[Lỗi] (ERR-IOT-05): Xung đột kiến trúc! "
            "Không thể xuất dữ liệu do cấu hình cổng ngoại vi không tương thích."
        )