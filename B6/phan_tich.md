
# PHÂN TÍCH - SHOPEE ABOVE AVERAGE

## 1. Mục tiêu

Xây dựng hàm above_average(customers) để tìm khách hàng có tổng chi tiêu lớn hơn mức trung bình của gian hàng.

Hàm trả về hai giá trị:

- Danh sách mã khách hàng có chi tiêu lớn hơn trung bình.
- Số lần cộng các khoản chi tiêu để tính tổng.

Yêu cầu:
- Giữ nguyên thứ tự khách hàng.
- Không chọn khách chi tiêu bằng mức trung bình.
- Tính tổng chỉ một lần.
- Không sử dụng sum() hoặc statistics.
- Xử lý được danh sách khách hàng rỗng.

## 2. Phân tích lỗi tính trung bình

Dữ liệu:

    KH01: 1000000
    KH02: 2000000
    KH03: 1500000
    KH04: 1500001

Tổng chi tiêu:

    1000000 + 2000000 + 1500000 + 1500001
    = 6000001

Số khách:

    4

Mức trung bình sử dụng phép chia /:

    6000001 / 4 = 1500000.25

Mức trung bình sử dụng phép chia //:

    6000001 // 4 = 1500000

So sánh:

| Khách | Chi tiêu | So với trung bình chính xác |
|---|---:|---|
| KH01 | 1000000 | Thấp hơn |
| KH02 | 2000000 | Cao hơn |
| KH03 | 1500000 | Thấp hơn |
| KH04 | 1500001 | Cao hơn |

Kết quả đúng:

    ["KH02", "KH04"]

### Hai lỗi của code cũ

Lỗi thứ nhất:

    average = total // len(customers)

Sử dụng // làm mất phần lẻ của mức trung bình.

Lỗi thứ hai:

    if c["spent"] >= average:

Sử dụng >= khiến khách chi đúng bằng mức trung bình vẫn được chọn.

Hai lỗi kết hợp khiến KH03 bị chọn nhầm.

Cách sửa:

    average = total / len(customers)

    if customer["spent"] > average:

## 3. Phân tích số lần cộng của code cũ

Code cũ sử dụng hai vòng lặp lồng nhau.

    for c in customers:
        total = 0
        for other in customers:
            total += other["spent"]

Với n khách:

- Vòng lặp ngoài chạy n lần.
- Vòng lặp trong chạy n lần cho mỗi lần của vòng ngoài.

Số lần cộng:

    n * n = n²

Độ phức tạp thời gian:

    O(n²)

Ví dụ:

| Số khách | Số lần cộng |
|---|---:|
| 100 | 10000 |
| 1000 | 1000000 |
| 200000 | 40000000000 |

Việc tính tổng lặp lại ở mỗi khách là không cần thiết vì tổng chi tiêu của toàn bộ gian hàng không thay đổi trong quá trình kiểm tra từng khách.

## 4. Thiết kế thuật toán mới

Tách thành hai vòng lặp nối tiếp.

### Vòng lặp thứ nhất

Tính tổng chi tiêu của toàn bộ khách hàng.

    total = 0

    for customer in customers:
        total += customer["spent"]
        additions += 1

Vòng lặp chạy n lần.

Số lần cộng:

    n

### Tính trung bình

    average = total / len(customers)

Sử dụng phép chia / để giữ nguyên phần lẻ.

### Vòng lặp thứ hai

Duyệt danh sách khách hàng để tìm khách chi tiêu lớn hơn trung bình.

    for customer in customers:
        if customer["spent"] > average:
            result.append(customer["code"])

Vòng lặp này không thực hiện phép cộng chi tiêu vào tổng.

Số lần cộng vẫn là n.

Độ phức tạp thời gian:

    O(n) + O(n) = O(2n) = O(n)

## 5. Xử lý danh sách rỗng

Nếu không có khách hàng:

    customers = []

Nếu tính trung bình trực tiếp:

    average = total / len(customers)

Sẽ gây lỗi ZeroDivisionError vì không thể chia cho 0.

Cách xử lý:

    if len(customers) == 0:
        return [], 0

Như vậy:
- Không xảy ra lỗi chia cho 0.
- Danh sách kết quả rỗng.
- Số lần cộng bằng 0.

## 6. So sánh khi số khách tăng 10 lần

### Code cũ

| Số khách | Số lần cộng |
|---|---:|
| 100 | 10000 |
| 1000 | 1000000 |

Số khách tăng 10 lần.

Số lần cộng tăng:

    1000000 / 10000 = 100 lần

Nguyên nhân:

    O(n²)

### Code mới

| Số khách | Số lần cộng |
|---|---:|
| 100 | 100 |
| 1000 | 1000 |

Số khách tăng 10 lần.

Số lần cộng tăng:

    1000 / 100 = 10 lần

Nguyên nhân:

    O(n)

## 7. Ước lượng với 200.000 khách

### Code cũ

    200000 * 200000
    = 40000000000

Tức là 40 tỷ lần cộng.

Đây là số lượng phép cộng rất lớn, khiến báo cáo có thể chạy rất lâu.

### Code mới

    200000 lần cộng

So sánh:

    40000000000 / 200000 = 200000

Code mới giảm số lần cộng xuống 200.000 lần so với code cũ.

Vì vậy việc tính tổng một lần giúp cải thiện hiệu suất rất lớn.

## 8. Thay đổi yêu cầu: lớn hơn 1,5 lần trung bình

Nếu gian hàng muốn chọn khách có chi tiêu lớn hơn 1,5 lần mức trung bình, chỉ cần sửa điều kiện:

Code hiện tại:

    if customer["spent"] > average:

Code mới:

    if customer["spent"] > 1.5 * average:

Số lần cộng không thay đổi vì vòng lặp tính tổng vẫn chỉ chạy n lần.

Độ phức tạp thời gian vẫn là:

    O(n)

## 9. Bảng tổng hợp Big-O

| Tiêu chí | Code cũ | Code mới |
|---|---|---|
| Số vòng lặp | Hai vòng lặp lồng nhau | Hai vòng lặp nối tiếp |
| Số lần cộng | n² | n |
| Độ phức tạp | O(n²) | O(n) |
| Tính tổng | Lặp lại nhiều lần | Một lần |
| Xử lý danh sách rỗng | Có nguy cơ lỗi | Đã xử lý |
| So sánh trung bình | Sai do dùng // và >= | Đúng do dùng / và > |

## 10. Kết luận

Sau khi sửa:

- Tổng chi tiêu chỉ được tính một lần.
- Mức trung bình giữ nguyên phần lẻ.
- Chỉ chọn khách có chi tiêu lớn hơn trung bình.
- Không chọn khách có chi tiêu bằng trung bình.
- Danh sách rỗng trả về ([], 0).
- Số lần cộng bằng đúng số lượng khách hàng.

Độ phức tạp thời gian:

    O(n)

Giải pháp mới phù hợp với gian hàng có hàng trăm nghìn khách hàng.
