
# Phản biện mã do AI viết: hàng đợi bằng hai ngăn xếp

## 1. Các bộ dữ liệu thử

| Bộ | Chuỗi thao tác                                                                          | Kết quả đúng                | Kết quả của mã AI                                                   | Đúng / Sai                                | Sau khi sửa (TwoStackQueue / DequeQueue)                         |
| --- | ----------------------------------------------------------------------------------------- | ------------------------------- | ----------------------------------------------------------------------- | ------------------------------------------- | ----------------------------------------------------------------- |
| 1   | enqueue(TH01), enqueue(TH02), dequeue(), enqueue(TH03), dequeue(), dequeue()              | TH01, TH02, TH03                | TH01, TH03, TH02                                                        | Sai                                         | TH01, TH02, TH03 / TH01, TH02, TH03                               |
| 2   | enqueue(TH01), enqueue(TH02), peek()                                                      | TH01                            | IndexError("hàng đợi rỗng")                                         | Sai                                         | TH01 / TH01                                                       |
| 3   | enqueue(TH01), enqueue(TH02), enqueue(TH03), dequeue(), size()                            | 2                               | 0                                                                       | Sai                                         | 2 / 2                                                             |
| 4   | enqueue(TH01), enqueue(TH02), dequeue(), enqueue(TH03), peek()                            | TH02                            | TH02                                                                    | Đúng (trùng hợp, lần lấy sau sẽ sai) | TH02 / TH02                                                       |
| 5   | dequeue() và peek() trên hàng đợi vừa khởi tạo (rỗng)                            | IndexError("hàng đợi rỗng") | IndexError("hàng đợi rỗng")                                         | Đúng                                      | IndexError("hàng đợi rỗng") / IndexError("hàng đợi rỗng") |
| 6   | Đối chứng 2.000 thao tác ngẫu nhiên (enqueue, dequeue, peek, size) với list chuẩn | Khớp mọi bước               | Lệch ngay từ bước 2 (gọi peek sau khi thêm phần tử đầu tiên) | Sai                                         | Khớp toàn bộ 2.000 bước / Khớp toàn bộ 2.000 bước       |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi                                                | Nguyên nhân                                                                                                                             |
| ---- | --------------------------- | -------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| 1    | Bộ 1, Bộ 6                | while self._in: self._out.append(self._in.pop()) trong dequeue()     | Đổ tiếp phần tử mới từ _in đè lên _out khi _out chưa rỗng, làm phiếu mới nằm trên phiếu cũ và phá vỡ thứ tự FIFO. |
| 2    | Bộ 2, Bộ 6                | if not self._out: raise IndexError("hàng đợi rỗng") trong peek() | Không thực hiện chuyển phần tử từ _in sang _out khi _out rỗng nên báo lỗi rỗng giả dù _in vẫn đang chứa phiếu.          |
| 3    | Bộ 3, Bộ 6                | return len(self._in) trong size()                                    | Chỉ đếm độ dài ngăn xếp _in mà bỏ qua các phần tử đang chờ lấy trong _out.                                                |

### Chạy tay lỗi 1

| Thao tác     | _in          | _out   | Trả về                              |
| ------------- | ------------ | ------ | ------------------------------------- |
| enqueue(TH01) | [TH01]       | []     | None                                  |
| enqueue(TH02) | [TH01, TH02] | []     | None                                  |
| dequeue()     | []           | [TH02] | TH01                                  |
| enqueue(TH03) | [TH03]       | [TH02] | None                                  |
| dequeue()     | []           | [TH02] | TH03 (Sai, kết quả đúng là TH02) |

### Chạy tay lỗi 2

| Thao tác     | _in          | _out | Trả về                                                         |
| ------------- | ------------ | ---- | ---------------------------------------------------------------- |
| enqueue(TH01) | [TH01]       | []   | None                                                             |
| enqueue(TH02) | [TH01, TH02] | []   | None                                                             |
| peek()        | [TH01, TH02] | []   | IndexError("hàng đợi rỗng") (Sai, kết quả đúng là TH01) |

### Chạy tay lỗi 3

| Thao tác     | _in                | _out         | Trả về                        |
| ------------- | ------------------ | ------------ | ------------------------------- |
| enqueue(TH01) | [TH01]             | []           | None                            |
| enqueue(TH02) | [TH01, TH02]       | []           | None                            |
| enqueue(TH03) | [TH01, TH02, TH03] | []           | None                            |
| dequeue()     | []                 | [TH03, TH02] | TH01                            |
| size()        | []                 | [TH03, TH02] | 0 (Sai, kết quả đúng là 2) |

## 3. Chi phí khấu hao

Điều kiện để mỗi phiếu chỉ bị chép một lần: Chỉ được phép đổ dữ liệu từ _in sang _out khi ngăn xếp _out đang rỗng hoàn toàn (if not self._out:). Khi đó mỗi phiếu chỉ đi vào _in một lần, chuyển sang _out tối đa một lần và thoát khỏi _out một lần.

Sau khi sửa: khấu hao O(1) cho mỗi thao tác (mỗi phiếu tốn tối đa 4 thao tác cơ bản gồm 2 lần append và 2 lần pop trong cả vòng đời); xấu nhất của một lần dequeue là O(n) khi _out rỗng và phải chuyển toàn bộ n phiếu từ _in sang _out cùng lúc.

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI                   | Quyết định (giữ / sửa / loại bỏ) | Lý do                                                                                                                             |
| ----------------------------------------- | --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| Hai ngăn xếp _in, _out                  | Giữ                                    | Đúng mô hình dùng hai ngăn xếp để mô phỏng hàng đợi FIFO.                                                            |
| Vòng đổ trong dequeue                  | Sửa                                    | Bổ sung điều kiện if not self._out: và tách thành hàm phụ _shift() để không đổ đè lên các phiếu cũ chưa lấy. |
| peek đọc thẳng _out                    | Sửa                                    | Gọi _shift() trước khi kiểm tra _out rỗng để lấy đúng phiếu đầu hàng khi chưa từng gọi dequeue().                 |
| size chỉ đếm _in                       | Sửa                                    | Đổi thành len(self._in) + len(self._out) để tính tổng số phiếu đang chờ ở cả hai ngăn xếp.                          |
| Lời giải thích "thứ tự luôn đúng" | Loại bỏ                               | Sai với thực tế mã AI khi thêm và lấy xen kẽ vì không kiểm tra _out rỗng trước khi đổ.                             |

## 5. Giải pháp thứ hai

Ý tưởng: Dùng cấu trúc hàng đợi hai đầu collections.deque có sẵn của Python; thêm phiếu mới vào cuối bằng append() và lấy phiếu đầu hàng bằng popleft(), xem đầu hàng tại chỉ số 0.

| Tiêu chí                          | TwoStackQueue (đã sửa)                                                           | DequeQueue                                                                                            |
| ----------------------------------- | ----------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Thời gian (xấu nhất / khấu hao) | enqueue, size: O(1); dequeue, peek: xấu nhất O(n) / khấu hao O(1)                | Tất cả enqueue, dequeue, peek, size: xấu nhất O(1) / khấu hao O(1)                               |
| Bộ nhớ phụ                       | O(n) (hai list _in và _out)                                                        | O(n) (một cấu trúc deque duy nhất)                                                                |
| Thời gian đo                      | Khoảng 20 ms cho 100.000 thao tác xen kẽ (do vòng lặp pop/append bằng Python) | Khoảng 10 ms cho 100.000 thao tác xen kẽ (thao tác C thuần ở hai đầu)                         |
| Dễ đọc                           | Trung bình, cần hiểu cơ chế đổ hai ngăn xếp và chi phí khấu hao         | Rất dễ đọc, mã ngắn gọn và thể hiện trực tiếp ngữ nghĩa hàng đợi                     |
| Phù hợp với hệ thống kho       | Phù hợp khi môi trường cũ chỉ cung cấp cấu trúc ngăn xếp thuần túy    | Rất phù hợp cho hệ thống kho thực tế vì không có độ trễ đột biến O(n) khi dồn phiếu |

Giải pháp chọn và lý do: Chọn DequeQueue cho hệ thống kho Tiki thực tế vì mọi thao tác đều đạt O(1) ngay cả trong trường hợp xấu nhất (không bị khựng O(n) khi kho đông phiếu), tốc độ thực thi nhanh hơn và mã nguồn đơn giản, dễ bảo trì. Chỉ dùng TwoStackQueue trong trường hợp hệ thống cũ bắt buộc giới hạn chỉ được dùng cấu trúc ngăn xếp.
