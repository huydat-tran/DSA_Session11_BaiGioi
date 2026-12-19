# Phân tích và thiết kế: công thức khuyến mãi Haravan

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem giá | Không cần nhập | Mã SP, tên, giá gốc và giá sau KM | Công thức đang lưu không hợp lệ (nếu có) |
| Đổi công thức | Chuỗi postfix | `Đã áp dụng: <công thức>` | `Biểu thức không hợp lệ`, chia 0, giá KM âm |
| Thử công thức | Chọn giải pháp (str), công thức (str), giá (int) | `Kết quả: <giá>` | Sai lựa chọn, biểu thức sai, chia cho 0 |
| Benchmark | Không cần nhập | Thời gian chạy 2 giải pháp | Không có bẫy riêng |
| Thoát | Chọn `5` | Đã lưu công thức và thoát | — |

**Quy ước:** token cách nhau bằng dấu cách; toán hạng là số nguyên không âm hoặc `gia`; toán tử gồm `+ - * /`. Phép `/` dùng chia lấy phần nguyên

## 2. Luồng chương trình

1. Tạo `Shop`, công thức mặc định là `gia`.
2. Hiện menu và nhận lựa chọn.
3. Xử lý chức năng tương ứng bằng `match/case`.
4. Khi đổi công thức: chuẩn hóa khoảng trắng, kiểm tra với tất cả SP. Chỉ lưu nếu toàn bộ hợp lệ và giá KM không âm
5. Khi thử công thức: chọn cách giải, nhập công thức và giá, sau đó in kết quả hoặc lỗi
6. Lặp lại đến khi chọn thoát.

## 3. Hai giải pháp

### Giải pháp 1

Dùng list. Mỗi vòng tìm toán tử đầu tiên, lấy 2 toán hạng trước nó để tính rồi ghép kết quả lại vào list. Dễ hình dung nhưng phải tạo list mới nhiều lần

### Giải pháp 2

Dùng Stack (LIFO). Đọc từng token: số hoặc `gia` thì push; gặp toán tử thì pop 2 số, tính rồi push kết quả. Cuối cùng stack phải còn đúng 1 phần tử

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n²), chậm khi công thức dài | O(n), nhanh hơn |
| Bộ nhớ phụ | O(n), tạo list mới nhiều lần | O(n), lưu các toán hạng trên stack |
| Độ dễ đọc | Dễ hiểu cách rút gọn biểu thức | Cần hiểu nguyên tắc LIFO |
| Dễ bảo trì | Logic đơn giản nhưng thao tác list hơi nhiều | Tách bạch, dễ thêm xử lý |
| Phù hợp công thức dài | Không phù hợp lắm | Phù hợp hơn |

**Kết quả benchmark** (chạy 1 lần mỗi cỡ dữ liệu, nên thời gian có thể dao động):
Phiên bản Python: `3.13.5`  

CPU: `Không xác định`

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---:|---:|
| 1,000 | 3.247 | 0.366 |
| 2,000 | 10.955 | 0.641 |
| 4,000 | 38.856 | 1.357 |

**Lựa chọn và lý do:** Chọn giải pháp 2 vì độ phức tạp O(n), xử lý công thức dài tốt hơn. Giải pháp 1 dễ hiểu để so sánh cách làm, nhưng càng nhiều token thì càng chậm