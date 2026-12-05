# ✨ Face Composer

Ứng dụng Streamlit ghép khuôn mặt từ **ảnh 1** (chân dung) vào một người trong **ảnh 2** (bối cảnh), tạo **ảnh 3**
mà vẫn giữ nguyên bố cục, trang phục và nền của ảnh 2. Có kiểm soát đồng ý và nhãn **AI-EDITED** bắt buộc.

## Chạy nhanh
```bash
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/download_models.py                    # tuỳ chọn; nếu bỏ qua, model tự tải ở lần dùng đầu
streamlit run app.py
```
Khuyến nghị Python 3.10–3.12 (mediapipe chưa chắc có sẵn cho mọi phiên bản mới hơn).

## Cách hoạt động
| Bước | Thành phần | Việc làm |
|---|---|---|
| Nhận diện | `core/detection.py` | MediaPipe Face Landmarker lấy 468 điểm mốc từng khuôn mặt (dự phòng: OpenCV Haar) |
| Phân vùng | `core/segmentation.py` | Selfie Multiclass Segmenter tách nền, tóc, da mặt, da cơ thể, quần áo, phụ kiện |
| Ghép | `core/compositor.py` | Biến dạng lưới tam giác → mặt nạ tinh chỉnh theo phân vùng → khớp màu LAB → hòa trộn Poisson + alpha |
| An toàn | `core/safety.py` | Nhãn AI-EDITED (không tắt được), siêu dữ liệu PNG, văn bản cam kết |

Phân vùng được dùng để: chỉ lấy **vùng da** của ảnh 1, **giữ lại tóc/vật che** của ảnh 2 ở mép mặt, và lấy **màu da chuẩn**
từ da mặt + da cổ của ảnh 2 (để mặt mới không khác màu với cổ). Mọi pixel ngoài mặt nạ giữ nguyên ảnh 2.

## Cấu trúc
```
app.py                 điều hướng nhiều trang
core/                  lõi xử lý (không phụ thuộc Streamlit): detection, segmentation, compositor, safety, ...
ui/                    CSS và thành phần giao diện
views/                 studio (ghép), analysis (xem nhận diện), guide (hướng dẫn, trạng thái model)
tests/                 kiểm thử lõi bằng dữ liệu tổng hợp
scripts/               tải model
```

## Kiểm thử
```bash
python tests/test_compositor.py      # hoặc: python -m pytest -q
```

## Triển khai
- **Streamlit Cloud:** giữ `packages.txt` (cài libGL cho OpenCV do mediapipe kéo theo). Model tự tải ở lần chạy đầu.
- **Docker:** `docker build -t face-composer . && docker run -p 8501:8501 face-composer`
- Nếu gặp lỗi `libGL.so.1`: cài `libgl1`. Nếu không cần độ chính xác cao, có thể bỏ `mediapipe` khỏi requirements để chạy chế độ cơ bản.

## Giới hạn
Đây là ghép dựa trên điểm mốc, không tái tạo biểu cảm hay góc quay. Mặt nghiêng mạnh, bị che nhiều hoặc ánh sáng chênh lệch lớn
cho kết quả kém tự nhiên. Ảnh lớn được thu nhỏ cạnh dài về 2048 px.

## Sử dụng có trách nhiệm
Chỉ dùng ảnh của bạn hoặc của người đã đồng ý rõ ràng; không dùng để mạo danh, lừa đảo, quấy rối hay tạo nội dung nhạy cảm.
Ảnh tải lên chỉ được xử lý trong bộ nhớ của phiên; nếu triển khai công khai hãy bổ sung chính sách quyền riêng tư và xoá dữ liệu.
