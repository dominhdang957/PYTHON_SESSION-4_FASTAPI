from fastapi import FastAPI
from fastapi import HTTPException
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

VALID_STATUS  = ['pending','paid','cancelled']
@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    if status not in VALID_STATUS:
        raise HTTPException(status_code=404,detail="ERROR VALUE NOT IN DATA")
    fillter_ordered = [order for order in orders if order['status'] == status]
    return {
        "status_code":200,
        "message":"Bạn đã lấy danh sách trạng thái thành công",
        "data":fillter_ordered
    }

# Endpoint hiện tại có Path Parameter không? Có path parameter
# Path Parameter trong bài này là gì? {status}
# Khi gọi /orders/status/pending, biến status nhận giá trị gì? pending
# Vì sao API hiện tại trả về sai dữ liệu? vì đang return về cả danh sách order
# Dòng code nào đang khiến API bỏ qua giá trị status? return order