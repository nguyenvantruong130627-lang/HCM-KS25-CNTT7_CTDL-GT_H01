"""Mục 4.5: các hàm đệ quy. Không dùng vòng lặp for/while, comprehension, map(), reduce(), sum()."""


def tong_gio(ds_gio, _idx=0):
    """Tổng số giờ công trong list ds_gio, tính bằng đệ quy.
    Ví dụ: tong_gio([2, 5, 3]) trả 10; tong_gio([]) trả 0."""
    # Dừng khi chỉ số duyệt chạm cuối danh sách
    if _idx >= len(ds_gio):
        return 0
    # Cộng phần tử hiện tại và đệ quy sang phần tử kế tiếp
    return ds_gio[_idx] + tong_gio(ds_gio, _idx + 1)


def la_doi_xung(ma, _trai=0, _phai=None):
    """Mã khuyến mãi đối xứng: đọc xuôi và đọc ngược giống nhau thì trả True, ngược lại trả False.
    Ví dụ: la_doi_xung("AFA") trả True; la_doi_xung("AF") trả False."""
    if _phai is None:
        _phai = len(ma) - 1

    # Trường hợp cơ sở: chuỗi rỗng (""), độ dài 1 hoặc hai con trỏ đã gặp/vượt nhau
    if _trai >= _phai:
        return True
    # Lệch ký tự ở hai đầu thì không đối xứng
    if ma[_trai] != ma[_phai]:
        return False
    # Thu hẹp dần hai đầu vào trong
    return la_doi_xung(ma, _trai + 1, _phai - 1)
