"""Nghiệp vụ tính tiết kiệm tích lũy (lãi nhập gốc hằng tháng) của Techcombank.

Tiền tính bằng đồng (số nguyên). Lãi suất lưu bằng điểm cơ bản một năm:
6,5%/năm là 650. Lãi một tháng = số dư * lãi suất // 120000.
Các hàm tính toán được viết bằng đệ quy, không dùng vòng lặp.
"""

MAX_MONTHS = 600


def money(amount):
    """Có sẵn. 100500000 -> "100.500.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_money(text):
    """Có sẵn. Số tiền gửi: số nguyên từ 1.000.000 đến 10.000.000.000; sai báo ValueError."""
    text = text.strip()
    if not text.isdigit() or not 1000000 <= int(text) <= 10000000000:
        raise ValueError("Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000")
    return int(text)


def parse_rate(text):
    """Có sẵn. "6,5" hoặc "6.5" -> 650 (điểm cơ bản); từ 0 đến 20, tối đa 2 chữ số thập phân; sai báo ValueError."""
    message = "Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân"
    text = text.strip().replace(",", ".")
    whole, _, frac = text.partition(".")
    if not whole.isdigit() or len(frac) > 2 or (frac and not frac.isdigit()):
        raise ValueError(message)
    value = int(whole) * 100 + int((frac + "00")[:2])
    if value > 2000:
        raise ValueError(message)
    return value


def balance_after(principal, rate_bp, months):
    """Tính số dư sau n tháng bằng đệ quy, lãi mỗi tháng nhập vào gốc."""
    # Trường hợp cơ sở: 0 tháng thì số dư vẫn là tiền gốc hiện tại.
    if months == 0:
        return principal

    # Tính lãi tháng này theo quy tắc làm tròn xuống.
    interest = principal * rate_bp // 120000
    new_balance = principal + interest

    # Tháng tiếp theo tính lãi trên số dư mới.
    return balance_after(new_balance, rate_bp, months - 1)


def months_to_reach(principal, rate_bp, target, months=0):
    """Tìm số tháng ít nhất để đạt mục tiêu; báo lỗi nếu không tăng hoặc quá 600 tháng."""
    # Đã đạt mục tiêu thì không cần thêm tháng nào.
    if principal >= target:
        return months

    # Đã xét đủ 600 tháng mà vẫn chưa đạt.
    if months >= MAX_MONTHS:
        raise ValueError("Cần hơn 600 tháng để đạt mục tiêu")

    # Nếu lãi tháng này bằng 0 thì số dư không thể tăng ở các tháng sau.
    interest = principal * rate_bp // 120000
    if interest == 0:
        raise ValueError("Số dư không tăng, không bao giờ đạt mục tiêu")

    # Nhập lãi vào gốc rồi kiểm tra tiếp tháng kế tiếp.
    return months_to_reach(principal + interest, rate_bp, target, months + 1)


def yearly_table(principal, rate_bp, years):
    """Trả về list số dư cuối mỗi năm bằng đệ quy, năm 1 đứng trước."""
    # Trường hợp cơ sở: không yêu cầu năm nào.
    if years == 0:
        return []

    # Tính số dư cuối năm hiện tại (12 tháng).
    year_end_balance = balance_after(principal, rate_bp, 12)

    # Ghép kết quả năm hiện tại với các năm còn lại.
    return [year_end_balance] + yearly_table(year_end_balance, rate_bp, years - 1)
