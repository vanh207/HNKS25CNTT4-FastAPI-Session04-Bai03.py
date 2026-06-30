
""" 
    PHẦN 1: 
    + INPUT: GỒM HAU QUERY PARAMETERS:
    KEYWORD: STR
    MAX_PRICE: FLOAT
    + OUTPUT: TRẢ VỀ CÁC SẢN PHẨM THỎA MÃN TÌM KIẾM
    + NẾU KHÔNG TRUYỀN THAM SỐ NÀO THÌ TRẢ VỀ TOÀN BỘ DANH SÁCH
    NẾU MAX_PRICE < 0 => TRẢ VỀ max_price không được âm
    
+ ĐỀ XUẤT GIẢI PHÁP: TA SẼ SỬ DỤNG CÂU LỆNH IF ELSE ĐỂ XÉT CÁC TRƯỜNG
HỢP VÀ TRẢ VỀ DANH SÁCH SẢN PHẨM HỢP LỆ 

+ THIẾT KẾ CÁC BƯỚC XỬ LÝ 
BƯỚC 1: NHẬN QUERY PARAMETER:
BƯỚC 2: KIỂM TRA ĐIỀU KIỆN:
    NẾU max_price < 0 
    NẾU ĐÚNG THÌ TRẢ LỖI
    NẾU SAI THÌ SẼ KHỞI TẠO SẢN PHẨM 
    - NẾU CÓ KEYWORD THÌ SẼ LỌC CÁC TÊN CÓ CHỨA KEYWORD
    - NẾU CÓ max_price THÌ SẼ LỌC CÁC SẢN PHẨM CÓ GIÁ <= max_price
=> TRẢ VỀ DANH SÁCH

CODE
"""
from fastapi import FastAPI
app = FastAPI()
products: list[dict[str, str | int]] = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_the_product(
    keyword: str =  "",
    max_price: float = 0
):
    if max_price < 0:
        return{
            "detail": "max_price không được âm"
        }
    if not keyword and not max_price:
        return products
    if keyword and max_price:
        return [product for product in products if float(product["price"]) <= max_price and (keyword.lower() in str(product["name"]).lower())]
    if keyword:
        return [product for product in products if (keyword.lower() in str(product["name"]).lower())]
    if max_price:
        return [product for product in products if float(product["price"]) <= max_price]
    
