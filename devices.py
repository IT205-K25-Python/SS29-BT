from abc import ABC, abstractmethod
import logging

logging.basicConfig(
    filename="iot_system.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class BaseDevice(ABC):
    factory_name = "Rikkei Smart Factory"
    base_maintenance_cost = 1_000_000

    def __init__(self, device_code, device_name, operating_hours=0):
        self.device_code = device_code
        self.device_name = device_name
        self.__operating_hours = operating_hours

    @property
    def device_name(self):
        return self.__device_name

    @device_name.setter
    def device_name(self, value):
        self.__device_name = value.strip().upper()

    @property
    def operating_hours(self):
        return self.__operating_hours

    def add_operating_hours(self, hours):
        self.__operating_hours += hours

    @staticmethod
    def validate_device_code(device_code):
        return len(device_code) == 10 and device_code[0].isalpha()

    @classmethod
    def update_maintenance_cost(cls, new_cost):
        cls.base_maintenance_cost = new_cost

    @abstractmethod
    def track_performance(self):
        pass

    @abstractmethod
    def run_diagnostic(self):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseDevice):
            raise TypeError(
                "[Lỗi] (ERR-IOT-04): Lỗi kiểu dữ liệu! Không thể thực hiện toán tử với đối tượng ngoài hệ thống."
            )

        return self.operating_hours + other.operating_hours

    def __lt__(self, other):
        if not isinstance(other, BaseDevice):
            raise TypeError(
                "[Lỗi] (ERR-IOT-04): Lỗi kiểu dữ liệu! Không thể thực hiện toán tử với đối tượng ngoài hệ thống."
            )

        return self.operating_hours < other.operating_hours


class ThermalSensor(BaseDevice):
    def __init__(
            self,
            device_code,
            device_name,
            operating_hours=0,
            current_temperature=25.0,
            safety_threshold=80.0):

        super().__init__(device_code, device_name, operating_hours)
        self.current_temperature = current_temperature
        self.safety_threshold = safety_threshold

    def track_performance(self):
        return abs(self.safety_threshold - self.current_temperature)

    def run_diagnostic(self):
        if self.current_temperature > self.safety_threshold:
            return (
                f"Nguy hiểm: Vượt ngưỡng nhiệt! "
                f"(Nhiệt độ hiện tại: {self.current_temperature} độ C / "
                f"Ngưỡng an toàn: {self.safety_threshold} độ C)"
            )

        return "Cảm biến hoạt động bình thường."


class ProductionRobot(BaseDevice):
    def __init__(
            self,
            device_code,
            device_name,
            operating_hours=0,
            completed_products=0):

        super().__init__(device_code, device_name, operating_hours)
        self.completed_products = completed_products

    def track_performance(self):
        if self.operating_hours == 0:
            return 0

        return round(
            self.completed_products / (self.operating_hours * 500) * 100,
            2
        )

    def run_diagnostic(self):
        if self.completed_products > 10000:
            return "Cảnh báo: Robot cần bảo dưỡng."

        return "Robot hoạt động ổn định."


class HybridSmartActuator(ProductionRobot, ThermalSensor):

    def __init__(
            self,
            device_code,
            device_name,
            operating_hours=0,
            completed_products=0,
            current_temperature=25,
            safety_threshold=80):

        ProductionRobot.__init__(
            self,
            device_code,
            device_name,
            operating_hours,
            completed_products
        )

        self.current_temperature = current_temperature
        self.safety_threshold = safety_threshold

    def run_diagnostic(self):

        if self.current_temperature > self.safety_threshold:
            return (
                f"Nguy hiểm: Vượt ngưỡng nhiệt! "
                f"(Nhiệt độ hiện tại: {self.current_temperature} độ C / "
                f"Ngưỡng an toàn: {self.safety_threshold} độ C)"
            )

        return ProductionRobot.run_diagnostic()