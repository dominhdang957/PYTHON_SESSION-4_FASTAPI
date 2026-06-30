from fastapi import FastAPI
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }


# Vì sao /products/product_id không phải là Path Parameter FastAPI 
# và Python không tự nhận diện từ khóa qua tên biến thông thường.
# Để khai báo Path Parameter, tham số đó bắt buộc phải được đặt trong cặp dấu ngoặc nhọn {}.