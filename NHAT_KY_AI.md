
# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ                     | Dùng cho mục nào                                                                                                                                                       |
| --- | --------- | --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Gemini    | *(dán link chia sẻ nếu có)* | Kiểm tra `LinkedQueue` / `LinkedStack`, `LichSac`, tính tiền đệ quy `tien_sac`, điều phối `TramSac`, đo `do_goi_het`, đánh giá `ai_thong_ke.py` |
| 2   |           |                                   |                                                                                                                                                                           |
| 3   |           |                                   |                                                                                                                                                                           |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm             | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh                                                                                                                        | Lý do                                                                                                                                                                        |
| ---------------- | --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ai_tong_kwh      | giữ                                    | `[{"kwh": 10, "trang_thai": "xong"}, {"kwh": 25, "trang_thai": "dang_sac"}]` -> `35`; `[]` -> `0`                                         | Đúng yêu cầu, duyệt 1 lần $O(n)$, không làm thay đổi danh sách đầu vào.                                                                                       |
| ai_bo_phien_xong | sửa                                    | `[{"bien_so": "51K-111.11", "trang_thai": "xong"}, {"bien_so": "51K-222.22", "trang_thai": "xong"}]` -> bị mutate list gốc và sót phần tử | Xóa trực tiếp bằng `.remove()` khi đang duyệt làm đổi `ds_phien` và bỏ sót phần tử liền kề; thay bằng `bo_phien_xong()` dùng list comprehension.      |
| ai_dem_luot      | sửa                                    | `["51K-111.11", "51K-222.22", "51K-111.11"]` -> `[("51K-111.11", 2), ("51K-222.22", 1)]`                                                      | Kết quả đúng nhưng tạo list comprehension + gọi `.count()` trong vòng lặp nên tốn $O(n^2)$; nếu cần tối ưu hiệu năng thì dùng `dict` đếm $O(n)$. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Đoạn mã AI gợi ý (ban đầu)**: ở `TramSac.xe_den`, kiểm tra trùng biển số qua hàm phụ `_co_trong_hang` và ép kiểu `int(pin_text)` sau khi chặn `bool`, chưa chặn riêng trường hợp `float` như `20.5` nếu truyền thẳng số thực vào.
- **Lỗi / điểm chưa đủ**: `int(20.5)` tự cắt phần thập phân thành `20` thay vì báo lỗi `ValueError("Pin phải là số nguyên từ 0 đến 100")` nếu đầu vào là số thực.
- **Dữ liệu thử làm lộ lỗi**: `tram.xe_den("51K-123.45", 20.5)` hoặc `tram.xe_den("51K-123.45", True)`.
- **Cách phát hiện & sửa**: rà lại docstring (`Pin là số nguyên 0-100`), kiểm tra thêm `isinstance(pin_text, (bool, float))` trước khi ép `int` để ném `ValueError("Pin phải là số nguyên từ 0 đến 100")`.
