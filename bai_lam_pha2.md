# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 04
- **Họ tên:** Nguyễn Vân Trường
- **Lớp:** HCM-KS25-CNTT7
- **Link repository:** https://github.com/nguyenvantruong130627-lang/HCM-KS25-CNTT7_CTDL-GT_H01.git
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**
https://share.gemini.google/4yWZFAt1hwmp

## 4.6. Ô tô rời hàng chờ

> Chấm trực tiếp trên file autofix/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file autofix/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
PS C:\IT301\starter-kit> cd .\autofix\
PS C:\IT301\starter-kit\autofix> python -m pytest -q test_roi_hang.py
..                                                                                                                            [100%]
2 passed in 0.02s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
PS C:\IT301\starter-kit\autofix> python kiem_chung.py
TH1. Hàng rỗng, gọi roi_hang("PS-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có PS-111, ô tô đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng PS-111, PS-222, PS-333; ô tô cuối rời hàng, sau đó thêm PS-444
   roi_hang trả True; to_list() = ['PS-111', 'PS-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm PS-444: to_list() = ['PS-111', 'PS-222', 'PS-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng PS-111, PS-222; gọi roi_hang("PS-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['PS-111', 'PS-222']; size() = 2; head is None: False; tail is None: False
PS C:\IT301\starter-kit\autofix> 
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | |
| TH2. Hàng chỉ có 1 ô tô, ô tô đó rời hàng | Đúng | |
| TH3. Ô tô cuối rời hàng, sau đó thêm 1 ô tô mới | Đúng | |
| TH4. Mã phiếu sửa không có trong hàng | Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Trong trường hợp xấu nhất phải duyệt qua `n` node từ `head` đến cuối hàng để tìm `value` hoặc xác nhận không có. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần cập nhật một vài con trỏ liên kết, `head`, `tail` và giảm `_size` trong thời gian hằng số. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp của cả `roi_hang` vẫn là `O(n)` vì bước tìm kiếm node theo giá trị vẫn phải duyệt tuần tự tối đa `n` phần tử. Danh sách liên kết đôi chỉ giúp thao tác gỡ node thuận tiện hơn khi đã biết node đó chứ không rút ngắn được bước tìm kiếm.