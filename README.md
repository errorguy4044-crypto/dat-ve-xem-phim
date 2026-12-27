# Chương trình đặt vé xem phim

## 1. Mô tả bài toán
- **Mục tiêu:** Xây dựng chương trình giúp khách xem bảng giá vé xem phim, chọn loại vé, nhập số lượng, áp dụng giảm giá thẻ sinh viên (nếu có) và in hóa đơn.
- **Đầu vào (Input):**
  - Mã loại vé: `1` (Vé thường - 75.000 đồng), `2` (Vé VIP - 110.000 đồng), `3` (Vé đôi - 180.000 đồng).
  - Số lượng vé (số nguyên lớn hơn 0).
  - Có thẻ sinh viên hay không: `1` (Có - giảm 15% tổng hóa đơn), `2` (Không).
- **Đầu ra (Output):** Hóa đơn hiển thị loại vé, giá một vé, số lượng, ưu đãi sinh viên và tổng số tiền phải trả; nhắc nhập lại nếu người dùng nhập sai.

## 2. Sơ đồ gọi hàm
```text
main() (chương trình chính)
 ├── hien_thi_bang_gia()       -> in bảng giá 3 loại vé và mức giảm sinh viên
 │    └── lay_thong_tin_ve()   -> lấy tên và giá từng loại vé
 ├── chon_loai_ve()            -> hỏi khách chọn mã loại vé (1-3)
 ├── lay_thong_tin_ve()        -> lấy tên và giá của loại vé đã chọn
 ├── nhap_so_luong()           -> hỏi khách nhập số lượng vé (>= 1)
 ├── hoi_the_sinh_vien()       -> hỏi khách có thẻ sinh viên không (1: Có, 2: Không)
 ├── tinh_tong_tien()          -> tính tổng tiền sau giảm giá (nếu có thẻ SV)
 └── in_hoa_don()              -> in hóa đơn đặt vé ra màn hình
```

## 3. Cách chạy
```text
python dat_ve_xem_phim.py
```
(Hoặc trên JupyterHub / Linux: `python3 dat_ve_xem_phim.py`)

## 4. Thành viên và phần việc
- **Hoàng Hải Đăng** (MSV: `261021003747`): Thiết kế sơ đồ gọi hàm, viết docstring và hoàn thiện toàn bộ các hàm trong `dat_ve_xem_phim.py`.
