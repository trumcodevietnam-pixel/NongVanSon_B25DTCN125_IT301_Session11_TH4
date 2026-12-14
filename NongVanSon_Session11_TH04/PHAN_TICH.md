# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Xem bài đang đọc | Chọn menu `1` | In `Đang đọc: <current>` | Không thay đổi `current`, `back`, `forward`. |
| 2. Mở bài | Chọn `2`, nhập mã bài | Chuẩn hóa mã thành chữ hoa, lưu bài hiện tại vào `back`, mở bài mới và xóa `forward`; in mã đang đọc | Mã sai: `Lỗi: Mã bài phải có dạng A và 3 chữ số`. Nhập lại đúng bài hiện tại: `Lỗi: Bạn đang đọc bài <mã>`. |
| 3. Quay lại | Chọn menu `3` | Lấy bài gần nhất trong `back` làm `current`; bài vừa rời đi được đưa vào `forward` | Nếu `back` rỗng: `Lỗi: Không có bài để quay lại`. |
| 4. Tiến tới | Chọn menu `4` | Lấy bài trên đỉnh `forward` làm `current`; bài vừa rời đi được đưa vào `back` | Nếu `forward` rỗng: `Lỗi: Không có bài để tiến tới`. |
| 5. Xem lịch sử | Chọn `5`, menu phụ chọn `1` hoặc `2` | In danh sách theo thứ tự sẽ được mở tiếp theo; danh sách rỗng in `(trống)` | Lựa chọn menu phụ sai in `Lựa chọn không hợp lệ.`. Chỉ xem, không thay đổi hai danh sách. |
| 6. Thoát | Chọn menu `6` | In `Cảm ơn bạn đã đọc VnExpress!` và kết thúc | Lựa chọn menu chính sai in `Lựa chọn không hợp lệ.`; bỏ trống in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`. |

Mã bài hợp lệ có dạng `A` và ba chữ số. Hàm `check_code` bỏ khoảng trắng ở hai đầu và chuyển chữ thường thành chữ hoa trước khi kiểm tra.

## 2. Luồng chương trình

1. Tạo `Reader`: `current = "A100"`, `back = deque(maxlen=5)`, `forward = []`.
2. In menu chính và nhận lựa chọn trong vòng lặp.
3. Nếu mở bài, kiểm tra mã trước. Nếu mã trùng bài hiện tại thì báo lỗi, không đổi trạng thái. Nếu hợp lệ, thêm `current` vào cuối `back`, cập nhật `current`, sau đó xóa `forward`.
4. Nếu quay lại, kiểm tra `back` có phần tử. Đưa `current` vào cuối `forward`, rồi lấy phần tử cuối `back` làm `current`.
5. Nếu tiến tới, kiểm tra `forward` có phần tử. Đưa `current` vào cuối `back`, rồi lấy phần tử cuối `forward` làm `current`.
6. Nếu xem lịch sử, duyệt từ cuối về đầu để bài sẽ mở trước nằm đầu danh sách. Không dùng `pop` nên dữ liệu không đổi.
7. Nếu chọn thoát thì kết thúc; các lựa chọn khác báo lỗi và quay lại menu.

## 3. Trạng thái sau từng thao tác của màn hình mẫu

Quy ước: `back` hiển thị từ cũ đến mới (cuối deque là bài gần nhất); `forward` hiển thị từ đáy đến đỉnh stack (cuối list là bài sẽ tiến tới trước).

| Thao tác | current | back (cũ → mới) | forward (đáy → đỉnh) |
|---|---|---|---|
| Khởi tạo | A100 | [] | [] |
| Quay lại khi rỗng | A100 | [] | [] |
| Mở A201 | A201 | [A100] | [] |
| Mở A202 | A202 | [A100, A201] | [] |
| Mở lại A202 (báo lỗi) | A202 | [A100, A201] | [] |
| Nhập mã sai B12 (báo lỗi) | A202 | [A100, A201] | [] |
| Quay lại | A201 | [A100] | [A202] |
| Quay lại | A100 | [] | [A202, A201] |
| Xem lịch sử tiến tới | A100 | [] | [A202, A201] |
| Tiến tới | A201 | [A100] | [A202] |
| Mở A305 (xóa forward) | A305 | [A100, A201] | [] |
| Tiến tới khi rỗng | A305 | [A100, A201] | [] |
| Mở A306 | A306 | [A100, A201, A305] | [] |
| Mở A307 | A307 | [A100, A201, A305, A306] | [] |
| Mở A308 | A308 | [A100, A201, A305, A306, A307] | [] |
| Mở A309 (deque tự bỏ A100) | A309 | [A201, A305, A306, A307, A308] | [] |

Khi xem lịch sử quay lại ở trạng thái cuối, thứ tự hiển thị là `A308, A307, A306, A305, A201`. Khi xem lịch sử tiến tới ở trạng thái rỗng, hiển thị `(trống)`.

## 4. Vì sao dùng deque(maxlen=5) và Big-O

Nếu dùng list và xóa phần tử đầu bằng `pop(0)`, Python phải dịch chuyển các phần tử còn lại sang trái. Chi phí là O(n) cho mỗi lần xóa. Việc tự quản lý giới hạn bằng list cũng dễ xóa nhầm phần tử nếu nhầm thứ tự cũ/mới.

Với `deque(maxlen=5)`, khi gọi `append(x)` lúc deque đã đủ 5 phần tử, Python tự loại phần tử ở đầu deque (cũ nhất), sau đó thêm phần tử mới vào cuối. Vì vậy bài vừa đọc luôn được giữ lại và lịch sử chỉ có tối đa 5 bài.

| Thao tác | Cấu trúc | Độ phức tạp |
|---|---|---|
| Thêm bài vào `back` bằng `append` | deque | O(1) |
| Lấy bài gần nhất bằng `pop` | deque | O(1) |
| Thêm bài vào `forward` bằng `append` | list | O(1) trung bình |
| Lấy bài trên đỉnh bằng `pop` | list | O(1) |
| Xóa toàn bộ `forward` bằng `clear` | list | O(n), với n là số bài đang lưu |
| Xem lịch sử | tạo danh sách đảo ngược | O(k), với k là số bài trong lịch sử |
| Kiểm tra mã bài | chuỗi có độ dài cố định 4 | O(1) |

Tổng bộ nhớ của `back` tối đa 5 bài; `forward` lưu các bài có thể tiến tới, số lượng phụ thuộc số lần quay lại liên tiếp.
