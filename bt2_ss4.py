from fastapi import FastAPI

app = FastAPI()

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    valid_statuses = ["pending", "paid", "cancelled"]

    if status not in valid_statuses:
        return {"message": "Trạng thái đơn hàng không hợp lệ"}
    
    filtered_orders = []
    for order in orders:
        if order["status"] == status:
            filtered_orders.append(order)

    return filtered_orders

'''
Endpoint hiện tại có Path Parameter không? Có, endpoint này có sử dụng Path Parameter.

Path Parameter trong bài này là gì? Path Parameter chính là {status} nằm trong đường dẫn /orders/status/{status}.

Khi gọi /orders/status/pending, biến status nhận giá trị gì? Biến status (được định nghĩa trong tham số của hàm def get_orders_by_status(status: str)) sẽ nhận giá trị là chuỗi "pending".

Vì sao API hiện tại trả về sai dữ liệu? Vì hàm xử lý đang nhận được giá trị truyền vào từ người dùng thông qua biến status, nhưng lại không hề sử dụng biến đó để thực hiện việc lọc danh sách. Nó lấy toàn bộ dữ liệu từ biến toàn cục orders và trả về thẳng cho người dùng.

Dòng code nào đang khiến API bỏ qua giá trị status? Đó chính là dòng return orders.
'''