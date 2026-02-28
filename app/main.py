from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="UAV Sensor Processing API")

# Định nghĩa cấu trúc dữ liệu nhận vào
class SensorData(BaseModel):
    altitude: float
    obstacle_distance_cm: float
    camera_status: str

@app.get("/")
def read_root():
    return {"message": "Hệ thống API thu thập dữ liệu đang hoạt động"}

@app.post("/analyze")
def analyze_sensor_data(data: SensorData):
    # Logic xử lý đơn giản: Cảnh báo nếu có vật cản dưới 30cm
    alert = False
    status_msg = "An toàn"

    if data.obstacle_distance_cm <= 30.0:
        alert = True
        status_msg = "Cảnh báo va chạm! Vật cản quá gần."

    return {
        "received_data": data.dict(),
        "alert": alert,
        "status": status_msg
    }