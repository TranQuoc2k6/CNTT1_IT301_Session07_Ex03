# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách đơn | Không cần nhập | In từng dòng `<i>. <mã> \| <trạng thái> \| <tiền>` | Danh sách rỗng: `Chưa có đơn nào.` |
| 2. Nhận đơn | `code: str`, `amount: str` | `Đã nhận đơn <MÃ> (<tiền>).` (thêm trạng thái `MOI` vào cuối) | - Mã sai: `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`<br>- Tiền sai (`<= 0`, chữ): `Lỗi: Số tiền phải là số nguyên dương` |
| 3. Hủy đơn | `code: str` | `Đã hủy <k> đơn.` (đổi mọi đơn `MOI` mã đó sang `HUY`) | Không có hoặc đã `HUY`: `Lỗi: Không có đơn <MÃ> đang chờ` |
| 4. Dọn danh sách | Menu phụ (`1`, `2`, `3`) | - `1`: `Đã bỏ <k> đơn hủy. Còn <n> đơn.`<br>- `2`: `Đã gộp <k> đơn trùng. Còn <n> đơn.` (chỉ gộp liền nhau)<br>- `3`: `Đã đảo thứ tự danh sách.` (1 đơn/rỗng giữ nguyên) | Menu phụ sai: `Lựa chọn không hợp lệ.` |
| Menu chính (`5` thoát) | `choice: str` (`1`–`5`) | Chức năng tương ứng; chọn `5` in `Đã chốt danh sách đơn. Tạm biệt!` | Ngoài `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `orders = make_orders()` (9 đơn mẫu).
2. Lặp vô hạn: in menu (`show_menu()`) và đọc `choice`.
3. Rẽ nhánh theo `choice`: `1` xem đơn, `2` nhận đơn, `3` hủy đơn, `4` vào menu phụ dọn danh sách, `5` in lời chào và thoát, khác `1..5` báo lỗi và lặp lại.
4. Mọi thao tác nhận/hủy đều dùng `try/except ValueError` để in `Lỗi: ...` mà không dừng chương trình.

## 3. Chạy tay `compact`

Chạy tay trên 9 đơn mẫu (`PC1001(MOI), PC1002(HUY), PC1003(MOI), PC1003(MOI), PC1004(HUY), PC1005(MOI), PC1005(MOI), PC1005(MOI), PC1006(MOI)`):

| Chỉ số đọc (`read`) | Chỉ số ghi (`write` sau bước) | Danh sách mã sau bước | Số lần gán (tích lũy) |
|---|---|---|---|
| 0 (`PC1001`, MOI) | 1 | `[1001, 1002, 1003, 1003, 1004, 1005, 1005, 1005, 1006]` | 0 |
| 1 (`PC1002`, HUY) | 1 | `[1001, 1002, 1003, 1003, 1004, 1005, 1005, 1005, 1006]` | 0 |
| 2 (`PC1003`, MOI) | 2 | `[1001, 1003, 1002, 1003, 1004, 1005, 1005, 1005, 1006]` | 2 |
| 3 (`PC1003`, MOI) | 3 | `[1001, 1003, 1003, 1002, 1004, 1005, 1005, 1005, 1006]` | 4 |
| 4 (`PC1004`, HUY) | 3 | `[1001, 1003, 1003, 1002, 1004, 1005, 1005, 1005, 1006]` | 4 |
| 5 (`PC1005`, MOI) | 4 | `[1001, 1003, 1003, 1005, 1004, 1002, 1005, 1005, 1006]` | 6 |
| 6 (`PC1005`, MOI) | 5 | `[1001, 1003, 1003, 1005, 1005, 1002, 1004, 1005, 1006]` | 8 |
| 7 (`PC1005`, MOI) | 6 | `[1001, 1003, 1003, 1005, 1005, 1005, 1004, 1002, 1006]` | 10 |
| 8 (`PC1006`, MOI) | 7 | `[1001, 1003, 1003, 1005, 1005, 1005, 1006, 1002, 1004]` | 12 |

Kết quả trả về: `(7, 12)` (`7` đơn `"MOI"` giữ nguyên thứ tự ở đầu, `2` đơn `"HUY"` ở cuối).

## 4. `remove` trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| `remove` trong vòng lặp | Mỗi lần xóa 1 đơn hủy phải dịch toàn bộ phần sau (tối đa `O(n²)` phần tử khi bỏ `n/2` đơn) | `O(n²)` |
| Dồn tại chỗ (`compact` + `del`) | Chỉ hoán đổi trong 1 lượt duyệt (tối đa `2n` lần gán), không dịch từng phần tử mỗi khi xóa | `O(n)` |

- **Vì sao `del orders[k:]` ở cuối chỉ chạy một lần là chấp nhận được:** Vì lệnh này cắt bỏ phần tử ở **đuôi** list (không có phần tử nào phía sau phải dịch sang trái), tốn tối đa `O(n)` một lần duy nhất sau vòng lặp `O(n)`, nên tổng thời gian vẫn là `O(n)` và rất nhanh với 200.000 đơn.
