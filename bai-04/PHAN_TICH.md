# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Nhập | Kết quả hợp lệ | Bẫy / lỗi |
|---|---|---|---|
| 1. Xem bài đang đọc | – | `Đang đọc: A202` | – |
| 2. Mở bài | Mã bài (chuỗi; gõ thường được) | `Đang đọc: A201`; bài cũ vào `back`, `forward` bị xóa sạch (Bẫy 1) | Sai dạng (`B12`, `A12`, `A1234`, rỗng, `Aabc`): `Lỗi: Mã bài phải có dạng A và 3 chữ số`. Mở lại bài đang đọc: `Lỗi: Bạn đang đọc bài <mã>`. Lỗi thì không đổi gì |
| 3. Quay lại | – | `Đang đọc: <bài gần nhất của back>`; bài đang đọc vào `forward` | `back` trống: `Lỗi: Không có bài để quay lại` |
| 4. Tiến tới | – | `Đang đọc: <đỉnh forward>`; bài đang đọc vào `back` | `forward` trống: `Lỗi: Không có bài để tiến tới` |
| 5. Xem lịch sử | Menu phụ: `1` quay lại, `2` tiến tới | Mã bài cách nhau `, `, bài sẽ tới trước đứng trước (Bẫy 3); không làm đổi `back`, `forward` (Bẫy 4) | Danh sách rỗng: `(trống)`. Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 6. Thoát | – | `Cảm ơn bạn đã đọc VnExpress!` | – |
| Menu chính sai | Ngoài 1-6 | – | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

```text
reader = Reader()                       # current = A100, back rỗng, forward rỗng
lặp: in menu, đọc lựa chọn
  1: in current
  2: visit(): check_code; trùng current -> ValueError;
     back.append(current); forward.clear(); current = mã mới
  3: go_back(): back rỗng -> ValueError;
     forward.append(current); current = back.pop()
  4: go_forward(): forward rỗng -> ValueError;
     back.append(current); current = forward.pop()
  5: hỏi menu phụ; history() trả list đảo ngược (không sửa dữ liệu); rỗng in "(trống)"
  6: in lời chào, thoát
  khác: in thông báo lựa chọn không hợp lệ
ValueError -> in "Lỗi: <thông báo>"; chương trình không dừng.
```

## 3. Trạng thái sau từng thao tác (màn hình mẫu và các lượt sau)

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
|---|---|---|---|
| Bắt đầu | A100 | [] | [] |
| 3 Quay lại (lỗi) | A100 | [] | [] |
| 2 `a201` | A201 | [A100] | [] |
| 2 `A202` | A202 | [A100, A201] | [] |
| 2 `A202` (lỗi) | A202 | [A100, A201] | [] |
| 2 `B12` (lỗi) | A202 | [A100, A201] | [] |
| 3 Quay lại | A201 | [A100] | [A202] |
| 3 Quay lại | A100 | [] | [A202, A201] |
| 4 Tiến tới | A201 | [A100] | [A202] |
| 2 `A305` (Bẫy 1) | A305 | [A100, A201] | [] |
| 4 Tiến tới (lỗi) | A305 | [A100, A201] | [] |
| 2 `A306`, `A307`, `A308` | A308 | [A100, A201, A305, A306, A307] | [] |
| 2 `A309` (Bẫy 2) | A309 | [A201, A305, A306, A307, A308] | [] |

Ở dòng cuối `back` đã đủ 5, A100 rơi ra, bài vừa đọc (A308) vẫn được giữ.

## 4. deque(maxlen) và Big-O

- **Xóa đầu list mỗi lần đầy** (`pop(0)`): dồn n-1 phần tử, tốn O(n); lại phải tự kiểm tra độ dài, nên quên hoặc sai điều kiện thì xóa nhầm bài vừa đọc.
- **`deque(maxlen=5).append` khi đã đủ**: tự bỏ phần tử ở đầu đối diện (bài cũ nhất) rồi thêm bài mới vào cuối, O(1), không bao giờ vượt 5 và không xóa nhầm bài mới.

| Thao tác | Big-O |
|---|---|
| `back.append`, `back.pop` (deque) | O(1) |
| `forward.append`, `forward.pop` (list, cuối) | O(1) |
| `forward.clear()` (mở bài mới) | O(k), k là số bài trong `forward` |
| `visit`, `go_back`, `go_forward` | O(1), riêng `visit` thêm O(k) do `clear` |
| `history` | O(m), m ≤ 5 với `back` |
