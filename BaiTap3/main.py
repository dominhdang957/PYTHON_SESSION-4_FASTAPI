from fastapi import FastAPI, HTTPException

app = FastAPI()
products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_product(keyword: str = None, max_price: float = None):
    if max_price is not None and max_price < 0:
        raise HTTPException(status_code=400, detail="max_price không được âm!")
        
    filtered_products = products.copy()
    
   
    if keyword:
        filtered_products = [product for product in filtered_products if keyword.lower() in product['name'].lower()]
        
    if max_price is not None:
        filtered_products = [product for product in filtered_products if product['price'] <= max_price]
        
        
    has_filter = (keyword is not None) or (max_price is not None)
    message = "Lấy danh sách thành công" if has_filter else "Bạn đã lấy toàn bộ danh sách"
        
    return {
        "status_code": 200,
        "message": message,
        "data": filtered_products
    }