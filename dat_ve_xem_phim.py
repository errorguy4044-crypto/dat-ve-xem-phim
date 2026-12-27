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
    if ma_ve == "1":
        return "Vé thường", 75000
    elif ma_ve == "2":
        return "Vé VIP", 110000
    else:
        return "Vé đôi", 180000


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
    print("===== BẢNG GIÁ VÉ XEM PHIM =====")
    for ma in ["1", "2", "3"]:
        ten_ve, gia_ve = lay_thong_tin_ve(ma)
        print(f"{ma}. {ten_ve}: {gia_ve:,} đồng")
    print("Ưu đãi: Có thẻ sinh viên được giảm 15% tổng hóa đơn.")


# ----- Hàm 3: Chọn loại vé -----
def chon_loai_ve():
    """Hỏi khách chọn mã loại vé ("1", "2" hoặc "3"), nhập sai thì nhập lại.

    Args:
        Không có.

    Returns:
        str: Mã loại vé hợp lệ ("1", "2" hoặc "3").
    """
    while True:
        ma_ve = input("Chọn loại vé (1-3): ")
        if ma_ve in ["1", "2", "3"]:
            return ma_ve
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")


# ----- Hàm 4: Nhập số lượng vé -----
def nhap_so_luong():
    """Hỏi khách nhập số lượng vé cần mua, phải lớn hơn hoặc bằng 1.

    Nếu khách nhập số nhỏ hơn 1 thì báo lỗi và yêu cầu nhập lại.

    Args:
        Không có.

    Returns:
        int: Số lượng vé hợp lệ (lớn hơn hoặc bằng 1).
    """
    so_luong = int(input("Nhập số lượng vé: "))
    while so_luong < 1:
        print("Số lượng vé phải lớn hơn hoặc bằng 1!")
        so_luong = int(input("Nhập số lượng vé: "))
    return so_luong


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
    while True:
        tra_loi = input("Bạn có thẻ sinh viên không? (1: Có, 2: Không): ")
        if tra_loi == "1":
            return True
        elif tra_loi == "2":
            return False
        print("Vui lòng chỉ nhập 1 hoặc 2!")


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
    tam_tinh = gia_ve * so_luong
    if co_the_sv:
        return round(tam_tinh * 0.85)
    else:
        return tam_tinh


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
    print()
    print("===== HÓA ĐƠN ĐẶT VÉ =====")
    print(f"Loại vé   : {ten_ve}")
    print(f"Giá một vé: {gia_ve:,} đồng")
    print(f"Số lượng  : {so_luong}")
    if co_the_sv:
        print("Ưu đãi    : Giảm 15% (Thẻ sinh viên)")
    else:
        print("Ưu đãi    : Không")
    print(f"Tổng tiền : {tong_tien:,} đồng")
    print("Cảm ơn quý khách và chúc bạn xem phim vui vẻ!")


# ----- Hàm chính: điều phối chương trình -----
def main():
    """Gọi lần lượt các hàm để chạy chương trình đặt vé xem phim.

    Args:
        Không có.

    Returns:
        None: Hàm chỉ điều khiển luồng chạy của chương trình.
    """
    hien_thi_bang_gia()
    ma_ve = chon_loai_ve()
    ten_ve, gia_ve = lay_thong_tin_ve(ma_ve)
    so_luong = nhap_so_luong()
    co_the_sv = hoi_the_sinh_vien()
    tong_tien = tinh_tong_tien(gia_ve, so_luong, co_the_sv)
    in_hoa_don(ten_ve, gia_ve, so_luong, co_the_sv, tong_tien)


main()
