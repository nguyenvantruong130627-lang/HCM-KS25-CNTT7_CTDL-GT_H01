"""Mục 4.1: các hàm có sẵn của hệ thống gara AutoFix. Không sửa file này.

Mỗi ô tô là một dict, ví dụ {"ma_phieu": "PS-305", "loi": "Phanh", "gio": 2}.
n là số ô tô trong danh sách.
"""

## Big-0: O(n) -> tại dòng thứ 10 có 1 vòng lặp duyệt các phân tử của ds_o_to
def tim_o_to(ds_o_to, ma_phieu):
    """Trả về chỉ số của ô tô có mã phiếu sửa ma_phieu, không có thì trả None."""
    for i in range(len(ds_o_to)):
        if ds_o_to[i]["ma_phieu"] == ma_phieu:
            return i
    return None

## Big-O: O(m nhân n) -> tại dòng thứ 19 và 20 có 2 vòng lặp lòng nhau nhưng phần tử không đều là n hoặc m 
def loc_trung(ds_o_to):
    """Trả về list mã phiếu sửa, bỏ các mã phiếu sửa bị ghi trùng, giữ thứ tự lần xuất hiện đầu tiên."""
    ket_qua = []
    for o_to in ds_o_to:
        if o_to["ma_phieu"] not in ket_qua:
            ket_qua.append(o_to["ma_phieu"])
    return ket_qua

## Big-O: O(n) -> tại dòng thứ 28 chỉ có 1 vòng lặp  gọi từng ô tô
def goi_het(ds_cho):
    """Gọi lần lượt từng ô tô ở đầu danh sách chờ vào khoang sửa cho đến khi hết ô tô."""
    da_goi = []
    while len(ds_cho) > 0:
        o_to = ds_cho.pop(0)
        da_goi.append(o_to["ma_phieu"])
    return da_goi
