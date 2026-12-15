# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 04
- **Họ tên:**Nguyễn Vân Trường
- **Lớp:**HCM-KS25-CNTT7
- **Link repository:**https://github.com/nguyenvantruong130627-lang/HCM-KS25-CNTT7_CTDL-GT_H01.git
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):**Python 3.14.5

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_o_to | O(n) |tại dòng thứ 10 có 1 vòng lặp duyệt 
các phân tử của ds_o_to |
| loc_trung |O(n mu 2) | tại dòng thứ 19 và 20 có 2 vòng lặp lòng nhau |
| goi_het | O(n mũ 2) | Vòng while chạy n lần và mỗi lần ds_cho.pop(0) dịch chuyển phần tử tốn O(n), nên độ phức tạp xấu nhất là O(n^2)|

## 4.2. Hàng ô tô chờ sửa

> Chấm trực tiếp trên file autofix/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch sửa chữa có nút Hoàn tác

> Chấm trực tiếp trên file autofix/lich_sua.py.

- [x] huy_sua
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file autofix/lich_sua.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_sua, huy_sua xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file autofix/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

Mã làm hàm la_doi_xung lỗi: la_doi_xung("") hoặc la_doi_xung("AA") với bản gốc (chỉ kiểm tra if len(ma) == 1: rồi truy cập ma[0] và ma[-1]).    

### b) Tên lỗi Python báo

```text
 Tên lỗi Python báo: IndexError: string index out of range. 

```

### b) Nguyên nhân

Nguyên nhân: Chuỗi rỗng "" (hoặc chuỗi sau khi cắt lát còn rỗng với mã đối xứng độ dài chẵn) có độ dài 0, không thỏa len(ma) == 1 nên vẫn chạy tiếp vào ma[0] và gây lỗi vượt chỉ số. 