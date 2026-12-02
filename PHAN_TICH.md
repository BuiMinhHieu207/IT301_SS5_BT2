# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp đặc biệt / dữ liệu sai |
|---|---|---|---|
| 1. Nhập tiền gửi và lãi suất | Tiền gửi là chuỗi số nguyên; lãi suất là chuỗi phần trăm, chấp nhận dấu phẩy hoặc dấu chấm | Lưu tiền gốc và lãi suất; in `Đã lưu: gửi <tiền>, lãi <x.xx>%/năm.` | Tiền gửi ngoài 1.000.000–10.000.000.000 hoặc không phải số nguyên: báo lỗi theo `parse_money`. Lãi suất ngoài 0–20% hoặc quá 2 chữ số thập phân: báo lỗi theo `parse_rate`. |
| 2. Số dư sau n tháng | Số tháng nguyên từ 1 đến 600 | Gọi `balance_after`, in `Sau <n> tháng: <số dư>đ` | Nếu chưa nhập chức năng 1: in `Chưa nhập tiền gửi và lãi suất (chức năng 1).`. Số tháng sai: `Lỗi: Số tháng phải là số nguyên từ 1 đến 600`. |
| 3. Số tháng để đạt mục tiêu | Mục tiêu là số tiền cần đạt | Gọi `months_to_reach`, in `Cần <k> tháng để đạt <mục tiêu>.` | Nếu đã đạt mục tiêu thì trả 0 tháng. Nếu lãi mỗi tháng bằng 0 trước khi đạt: `Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu`. Nếu cần hơn 600 tháng: `Lỗi: Cần hơn 600 tháng để đạt mục tiêu`. |
| 4. Bảng số dư cuối mỗi năm | Số năm nguyên từ 1 đến 50 | Mỗi năm in `Năm <i>: <số dư>đ` | Nếu chưa nhập chức năng 1 thì báo yêu cầu nhập trước. Số năm sai: `Lỗi: Số năm phải là số nguyên từ 1 đến 50`. |
| 5. Thoát | Chọn `5` | In `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` rồi kết thúc | Lựa chọn không thuộc 1–5: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu. |

**Công thức:** lãi một tháng = `số dư * lãi suất_điểm_cơ_bản // 120000`. Số dư tháng sau bằng số dư tháng này cộng lãi tháng này. Ví dụ 6,5%/năm được lưu là 650 điểm cơ bản.

## 2. Luồng chương trình

1. Khởi tạo `principal` và `rate_bp` là `None`, nghĩa là khách chưa nhập thông tin tiền gửi.
2. Hiển thị menu, nhận lựa chọn.
3. Chức năng 1: nhận tiền gửi và lãi suất, kiểm tra bằng `parse_money` và `parse_rate`. Chỉ lưu khi cả hai dữ liệu hợp lệ.
4. Chức năng 2–4: nếu chưa có thông tin tiền gửi thì in thông báo yêu cầu nhập chức năng 1. Nếu đã có, nhận dữ liệu riêng của chức năng và gọi hàm nghiệp vụ tương ứng.
5. Khi dữ liệu không hợp lệ hoặc nghiệp vụ phát sinh `ValueError`, in `Lỗi: <thông báo>` và quay lại menu.
6. Chức năng 5: in lời cảm ơn và kết thúc. Lựa chọn khác in thông báo menu sai rồi hỏi lại.

Mã giả:

```text
principal = None
rate_bp = None
lặp:
    hiển thị menu
    nhập choice
    nếu choice == 1:
        nhập tiền gửi và lãi suất
        kiểm tra cả hai; hợp lệ thì lưu
    nếu choice thuộc 2, 3, 4:
        nếu chưa có tiền gửi: thông báo cần làm chức năng 1
        nếu đã có:
            chức năng 2: nhập số tháng, tính số dư
            chức năng 3: nhập mục tiêu, tính số tháng cần
            chức năng 4: nhập số năm, in bảng số dư
    nếu choice == 5: in lời cảm ơn và dừng
    nếu lựa chọn khác: in lỗi lựa chọn
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `balance_after(principal, rate_bp, months)` | `months == 0` trả về số dư hiện tại. | Tính lãi tháng, cộng vào gốc rồi gọi lại với `months - 1`. | Số tháng giảm đúng 1 sau mỗi lần gọi và ban đầu không quá 600, nên chắc chắn về 0. |
| `months_to_reach(principal, rate_bp, target, months)` | Nếu `principal >= target`, trả về số tháng đã dùng. | Tính lãi tháng, cộng lãi vào gốc rồi gọi lại với `months + 1`. | Mỗi lần gọi tăng số tháng. Nếu không tăng được thì báo lỗi ngay; nếu quá 600 tháng thì báo lỗi, nên không đệ quy vô hạn. |
| `yearly_table(principal, rate_bp, years)` | `years == 0` trả về list rỗng. | Tính số dư sau 12 tháng, đặt kết quả vào đầu list và gọi lại với số dư mới, `years - 1`. | Số năm giảm 1 mỗi lần gọi; tối đa 50 năm nên kết thúc tại 0. |

### Ví dụ diễn tiến `balance_after(100.000.000, 650, 2)`

```text
balance_after(100000000, 650, 2)
    lãi tháng 1 = 100000000 * 650 // 120000 = 541666
    gọi balance_after(100541666, 650, 1)
        lãi tháng 2 = 100541666 * 650 // 120000 = 544? 
        gọi balance_after(số dư sau tháng 2, 0)
            trả về số dư hiện tại
```

Hàm tính lãi trên số dư mới sau mỗi tháng, không tính lãi đơn trên số tiền gốc ban đầu.

## 4. Độ sâu đệ quy và giới hạn 600 tháng

`months_to_reach` tăng biến `months` thêm 1 ở mỗi lần gọi. Hàm có thể gọi tối đa khoảng 601 tầng để xác định rằng mục tiêu cần hơn 600 tháng (tính cả lời gọi kiểm tra giới hạn). Với giới hạn này, số tầng thấp hơn giới hạn đệ quy mặc định thường gặp của Python (khoảng 1.000), tránh `RecursionError` trong bài kiểm tra.

Nếu lãi tháng bằng 0 và mục tiêu chưa đạt, hàm phải phát hiện ngay và ném `ValueError("Số dư không tăng, không bao giờ đạt mục tiêu")`; nếu không, số dư không đổi và lời gọi đệ quy sẽ không bao giờ tiến đến mục tiêu. Nếu số dư có tăng nhưng vẫn chưa đạt sau 600 tháng, hàm ném `ValueError("Cần hơn 600 tháng để đạt mục tiêu")`.

Lưu ý: `yearly_table` gọi `balance_after` 12 tháng cho mỗi năm. Độ sâu của `yearly_table` tối đa 50; độ sâu của `balance_after` trong mỗi lần tính năm tối đa 12. Các hàm đều giảm một đại lượng hữu hạn về trường hợp cơ sở.
