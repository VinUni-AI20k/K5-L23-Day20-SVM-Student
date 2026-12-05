# Ghi chú thu thập và chuẩn bị dữ liệu · Nhóm N15 · `khai`

- **Thành viên:** Mai Quang Khải (`twilightzone2914`) · **Bí danh XML:** `khai`
- **Vai trò:** Annotator (`VN07`, `VN08` — 40 frame), Reviewer / QA (kiểm chéo `VN05`, `VN06` của Minh; tổng hợp QA toàn nhóm)
- **Người kiểm chéo clip của `khai`:** Nguyễn Gia Huy (`huy`)
- **Ngày cập nhật:** 2026-12-04

---

## 1. Nguồn video và thông số kỹ thuật (đo bằng `ffprobe`)

| Mã clip | Mã metadata gốc | Link video nguồn | Đoạn cắt trên video gốc `[start, end)` | Frame toàn nhóm | Điều kiện / gợi ý metadata |
|---|---|---|---|---|---|
| **VN07** | `clip_083` | https://youtu.be/qJgXIqXMUhc?t=2410 | `00:40:10 → 00:40:20` | F121–F140 | day; `traffic_sign` *(chưa chốt phạm vi lớp)* |
| **VN08** | `clip_086` | https://youtu.be/ESAeLT-WZdY?t=2264 | `00:37:44 → 00:37:54` | F141–F160 | night; `lane` *(chưa chốt phạm vi lớp)* |

### Thông số bản tải gốc (`data/self_collected/sources/khai/`, không commit)

| Clip | Tên tệp tải gốc | Thời lượng gốc | Độ phân giải | Codec / FPS | Âm thanh gốc |
|---|---|---|---|---|---|
| **VN07** | `Hanoi 4K Downtown Drive - Vietnam 🇻🇳.mp4` | `10.040 s` | `1280×720` | `h264`, `60 fps` cố định (`60/1`) | `aac` |
| **VN08** | `🇻🇳 Hanoi 4K - Night Drive - Vietnam Driving Tour.mp4` | `10.046 s` | `1280×720` | `h264`, `60 fps` cố định (`60/1`) | `aac` |

### Thông số clip đã xử lý (`data/self_collected/clips/`, không commit)

| Clip | Tệp clip | Thời lượng | Độ phân giải | Codec / FPS | Tổng frame video | Âm thanh |
|---|---|---|---|---|---|---|
| **VN07** | `data/self_collected/clips/VN07.mp4` | `10.000 s` | `1280×720` | `h264`, `60 fps` (`60/1`), `crf 20` | `600` | Đã bỏ (`-an`) |
| **VN08** | `data/self_collected/clips/VN08.mp4` | `10.000 s` | `1280×720` | `h264`, `60 fps` (`60/1`), `crf 20` | `600` | Đã bỏ (`-an`) |

---

## 2. Cách lấy mẫu 20 frame / clip

- **Phương pháp áp dụng:** **Cách A** (trích 20 ảnh rời theo mốc thời gian `start + NNN × 0,5 s`, `NNN = 000…019`, không lấy mốc `10,0 s`).
- **Lệnh trích từ clip `60 fps` cố định:**
  ```bash
  ffmpeg -y -i data/self_collected/clips/<CLIP>.mp4 \
    -vf "select='not(mod(n,30))'" -fps_mode passthrough -frames:v 20 -q:v 2 -start_number 0 \
    "data/self_collected/frames/<CLIP>/<CLIP>_f%03d.jpg"
  ```
- **Ánh xạ frame nguồn:** các chỉ số frame `0, 30, 60, …, 570` trên clip `60 fps` (tương ứng `0,0 s; 0,5 s; …; 9,5 s`).
  - `VN07_f000.jpg` = `00:40:10.0` … `VN07_f019.jpg` = `00:40:19.5`
  - `VN08_f000.jpg` = `00:37:44.0` … `VN08_f019.jpg` = `00:37:53.5`
- *(Dự phòng Cách B trên CVAT video task nếu nhóm chọn gán video: `Start frame = 0`, `Stop frame = 570`, `Frame step = 30` → 20 frame.)*

---

## 3. Xử lý quyền riêng tư và giấy phép

- **Âm thanh:** Đã loại bỏ hoàn toàn (`-an`) trên cả `VN07.mp4` và `VN08.mp4`.
- **Khuôn mặt và biển số xe:** Đã chạy làm mờ tự động bằng Gaussian blur trên toàn bộ 40 ảnh (`CenterFace`, ngưỡng `0,18` cho khuôn mặt + `yolo-v9-s-608-license-plate-end2end`, ngưỡng `0,18` cho biển số; mở rộng khung 18% mỗi cạnh), giữ bản gốc chưa làm mờ riêng tại `data/self_collected/frames_raw/` (không commit):
  - **VN07 (20 ảnh):** làm mờ `88` vùng khuôn mặt và `12` vùng biển số.
  - **VN08 (20 ảnh):** làm mờ `91` vùng khuôn mặt và `8` vùng biển số.
  - **Tổng (40 ảnh):** `179` vùng khuôn mặt và `20` vùng biển số; đã kiểm mẫu trực quan 5 ảnh (`VN07_f009`, `VN07_f019`, `VN08_f000`, `VN08_f009`, `VN08_f019`), không che mất biển báo hoặc vạch đường. *(Khuyến nghị kiểm nhanh thêm khi gán trên CVAT để xử lý nếu còn sót biển số/mặt mờ ở góc nghiêng hoặc số điện thoại in trên xe ba gác ở `VN08_f009`.)*
- **Giấy phép nguồn:** *Đang chờ đối chiếu ghi chú giấy phép từ CSV metadata của Coach / tổng hợp của Việt.*

---

## 4. Số lượng thực có hiện tại

| Hạng mục | Mục tiêu | Thực có | Trạng thái |
|---|---:|---:|---|
| Video nguồn (`data/self_collected/sources/khai/`) | 2 | 2 | Đã tải |
| Clip 10 s bỏ âm thanh (`data/self_collected/clips/`) | 2 | 2 | Đã xuất & kiểm `ffprobe` |
| Frame ảnh rời đã làm mờ (`data/self_collected/frames/VN07`, `VN08`) | 40 | 40 (20 + 20) | Đã trích & làm mờ mặt/biển số |
| Task CVAT (`N15_VN07_khai`, `N15_VN08_khai`) | 2 | 0 | Chờ nhóm chốt 4–5 lớp & tạo task |
| Export XML đã làm sạch (`submission/self_collected/khai/`) | 2 | 0 | Chưa gán |

---

## 5. Ca khó thực tế ghi nhận khi gán

*(Chỉ ghi các ca thật gặp khi xem/gán 40 frame; chưa có dữ liệu.)*

| Clip | Ảnh / Frame | Mô tả tình huống | Rule ID đang dùng | Ghi chú / đề xuất |
|---|---|---|---|---|
| — | — | — | — | — |
