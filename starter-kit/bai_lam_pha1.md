# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 02
- **Họ tên:**
- **Lớp:**
- **Link repository:**
- **Hệ điều hành (Windows/macOS):**
- **Phiên bản Python (gõ `python --version`):**

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_benh_nhan |O(n) |Vì hàm cần phải duyệt n lần để tìm ra mã hồ sơ của bệnh nhân  |
| loc_trung |O(n**2) | Vòng lặp chạy n lần để duyệt phần tử bên trong vòng lặp có điều kiện if  |
| goi_het |O(n**2) |Vòng lặp while lặp đúng n lần cho đến khi danh sách rỗng ở mỗi bước lặp hàm gọi hàm ds.pop(0)  để lấy phần tử đầu tiên ra khỏi list sau đó xóa phần tử theo vị trí lặp lại thao tác này nên độ phức tạp là n**2  |

## 4.2. Hàng bệnh nhân chờ khám

> Chấm trực tiếp trên file smilecare/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch khám có nút Hoàn tác

> Chấm trực tiếp trên file smilecare/lich_kham.py.

- [x] huy_kham
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file smilecare/lich_kham.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_kham, huy_kham xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file smilecare/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
(Ghi mã đã thử vào đây – xoá dòng này)

```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)

```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
