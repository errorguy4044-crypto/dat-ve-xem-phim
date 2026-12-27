# ----- Hàm 1: Lấy thông tin loại vé -----
def lay_thong_tin_ve(ma_ve):
    """Lấy tên loại vé và giá một vé theo mã đã chọn.

    Quy định giá vé:
        - "1": Vé thường, giá 75.000 đồng.
        - "2": Vé VIP, giá 110.000 đồng.
        - "3": Vé đôi, giá 180.000 đồng.

    Args:
        ma_ve (str): Mã loại vé, nhận giá trị "1", "2" hoặc "3".

    Returns:
        ten_ve (str): Tên loại vé tương ứng.
        gia_ve (int): Giá một vé, đơn vị đồng.
    """
    pass


# ----- Hàm 2: Hiển thị bảng giá -----
def hien_thi_bang_gia():
    """Hiển thị bảng giá 3 loại vé và ưu đãi giảm 15% cho sinh viên.

    Gọi lay_thong_tin_ve() để lấy tên và giá từng loại vé:
    Vé thường (75.000 đồng), Vé VIP (110.000 đồng), Vé đôi (180.000 đồng).

    Args:
        Không có.

    Returns:
        None: Hàm chỉ in bảng giá ra màn hình.
    """
    pass


# ----- Hàm 3: Chọn loại vé -----
def chon_loai_ve():
    """Hỏi khách chọn mã loại vé ("1", "2" hoặc "3"), nhập sai thì nhập lại.

    Args:
        Không có.

    Returns:
        str: Mã loại vé hợp lệ ("1", "2" hoặc "3").
    """
    pass


# ----- Hàm 4: Nhập số lượng vé -----
def nhap_so_luong():
    """Hỏi khách nhập số lượng vé cần mua, phải lớn hơn hoặc bằng 1.

    Nếu khách nhập số nhỏ hơn 1 thì báo lỗi và yêu cầu nhập lại.

    Args:
        Không có.

    Returns:
        int: Số lượng vé hợp lệ (lớn hơn hoặc bằng 1).
    """
    pass


# ----- Hàm 5: Hỏi thẻ sinh viên -----
def hoi_the_sinh_vien():
    """Hỏi khách có thẻ sinh viên không để áp dụng giảm giá 15%.

    Khách nhập "1" nếu có thẻ sinh viên, "2" nếu không có.
    Nhập khác "1" và "2" thì yêu cầu nhập lại.

    Args:
        Không có.

    Returns:
        bool: True nếu có thẻ sinh viên (giảm 15%), False nếu không có.
    """
    pass


# ----- Hàm 6: Tính tổng tiền -----
def tinh_tong_tien(gia_ve, so_luong, co_the_sv):
    """Tính tổng số tiền phải trả sau khi áp dụng giảm giá sinh viên (nếu có).

    Nếu co_the_sv là True thì giảm 15% tổng tiền, ngược lại không giảm (0%).

    Args:
        gia_ve (int): Giá một vé, đơn vị đồng.
        so_luong (int): Số lượng vé cần mua (lớn hơn hoặc bằng 1).
        co_the_sv (bool): True nếu có thẻ sinh viên (giảm 15%), False nếu không.

    Returns:
        int: Tổng tiền phải trả sau giảm giá, làm tròn đến đồng.
    """
    pass


# ----- Hàm 7: In hóa đơn -----
def in_hoa_don(ten_ve, gia_ve, so_luong, co_the_sv, tong_tien):
    """In hóa đơn đặt vé xem phim ra màn hình.

    Args:
        ten_ve (str): Tên loại vé đã chọn.
        gia_ve (int): Giá một vé, đơn vị đồng.
        so_luong (int): Số lượng vé đã mua.
        co_the_sv (bool): True nếu được giảm 15% thẻ sinh viên, False nếu không.
        tong_tien (int): Tổng số tiền phải trả, đơn vị đồng.

    Returns:
        None: Hàm chỉ in hóa đơn ra màn hình.
    """
    pass


# ----- Hàm chính: điều phối chương trình -----
def main():
    """Gọi lần lượt các hàm để chạy chương trình đặt vé xem phim.

    Args:
        Không có.

    Returns:
        None: Hàm chỉ điều khiển luồng chạy của chương trình.
    """
    pass
