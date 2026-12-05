# Ghi chú thu thập và chuẩn bị dữ liệu · Nhóm N15 · `khanh`

- **Thành viên:** Nguyễn Quốc Khánh (`kanzh24`) · **Bí danh XML:** `khanh`
- **Vai trò:** Annotator A (thu thập `VN01`, `VN02` — 40 frame; gán độc lập overlap `VN02` + `VN07` ở cả 2 vòng; gán riêng `VN01`; sau khi lưu v1 kiểm chéo clip riêng của Việt)
- **Người kiểm chéo clip riêng của `khanh`:** Đoàn Quang Minh (`minh`)
- **Ngày cập nhật:** 2026-12-05

---

## 1. Nguồn video và thông số kỹ thuật

| Mã clip | Mã metadata gốc | Link video nguồn | Mốc bắt đầu (`start`) | Frame toàn nhóm | Địa điểm / điều kiện / gợi ý metadata |
|---|---|---|---|---|---|
| **VN01** | `clip_023` | https://youtu.be/mLbwXWPyGmc?t=1276 | `00:21:16` | F001–F020 | Nha Trang; đường đô thị, `day`; gợi ý: `traffic_light`; ngày quay: *(để trống — chưa công bố)* |
| **VN02** | `clip_084` | https://youtu.be/Gb8T3j2H890?t=867 | `00:14:27` | F021–F040 | Đường Lê Văn Lương, Hà Nội; đường đô thị, `night`, `overlap=yes`; gợi ý: `traffic_light / traffic_sign`; ngày quay: `2024-12` |

### Thông số file clip cục bộ (`Downloads\VN01.mp4`, `Downloads\VN02.mp4`, không commit)

*(Đo bằng OpenCV `cv2.VideoCapture`; máy chưa cài `ffprobe` nên chưa probe riêng stream âm thanh bằng `ffprobe`.)*

| Clip | Tệp clip | Dung lượng | Thời lượng | Độ phân giải | Codec / FPS | Tổng frame |
|---|---|---:|---:|---|---|---:|
| **VN01** | `VN01.mp4` | `3,646,631` bytes | `10.033 s` | `1280×720` | `h264`, `30.000 fps` | `301` |
| **VN02** | `VN02.mp4` | `5,157,214` bytes | `10.017 s` | `1280×720` | `h264`, `60.000 fps` | `601` |

### Thông số bộ frame ảnh rời (`data/VN01/`, `data/VN02/`, không commit)

| Clip | Tên tệp ảnh | Số ảnh | Độ phân giải | SHA-256 duy nhất |
|---|---|---:|---|---:|
| **VN01** | `VN01_f000.jpg` … `VN01_f019.jpg` | `20` | `1280×720` | `20 / 20` |
| **VN02** | `VN02_f000.jpg` … `VN02_f019.jpg` | `20` | `1280×720` | `20 / 20` |

---

## 2. Cách lấy mẫu 20 frame / clip

- **Phương pháp áp dụng:** **Cách A** — chuẩn bị 20 ảnh rời (`VN01_f000.jpg`–`VN01_f019.jpg`, `VN02_f000.jpg`–`VN02_f019.jpg`), tạo contact sheet (`data/contact_sheet_VN01.jpg` và `data/contact_sheet_VN02.jpg`, kích thước `1648×796` px, lưới `5×4`), sau đó nạp đúng 20 ảnh/task lên CVAT (20 frame/task).
- **Lưu ý đối chiếu kế hoạch đề mới (`TEAM.md` / `submission/sources.csv`):** Kế hoạch đề mới quy định đoạn cắt `[start, start + 4 s)` ở `5 fps` (`0,0; 0,2; …; 3,8 s`); hiện chưa đối chiếu timestamp từng ảnh với video nguồn.

---

## 3. Xử lý quyền riêng tư và giấy phép

- **Quyền riêng tư:** Đã che khuôn mặt và biển số theo xác nhận của nhóm trong `TEAM.md` và `submission/sources.csv` *(chưa có biên bản kiểm đếm số vùng làm mờ tự động trên từng ảnh)*. Ảnh, clip và contact sheet lưu cục bộ trong `data/` (được `.gitignore` bỏ qua) và Drive lớp, không đưa lên GitHub public.
- **Làm sạch metadata XML:** Tất cả 5 file export CVAT trong `submission/cvat_export/` đã được chạy `py -m svmlab.cvat_video scrub` để xóa thông tin tài khoản, người được giao và link task nội bộ.
- **Giấy phép nguồn (đối chiếu `submission/sources.csv`, kiểm ngày `2026-12-04`):**
  - **VN01 (`clip_023`):** `CC BY 3.0` (metadata Coach); YouTube xác nhận `Creative Commons Attribution` (nguồn: Cao Duy Phong, ngày đăng YouTube `2026-06-18`).
  - **VN02 (`clip_084`):** `CC BY 3.0` (metadata Coach); YouTube xác nhận `Creative Commons Attribution` (nguồn: Vietnam Silent Routes, ngày đăng YouTube `2024-12-22`).

---

## 4. Số lượng thực có hiện tại

| Hạng mục | Mục tiêu | Thực có | Trạng thái |
|---|---:|---:|---|
| Clip nguồn cục bộ (`VN01.mp4`, `VN02.mp4`) | 2 | 2 | Đã tải & đo bằng OpenCV |
| Frame ảnh rời (`data/VN01/`, `data/VN02/`) | 40 | 40 (20 + 20) | Đủ 20 ảnh/clip, `1280×720`, 40 SHA-256 duy nhất |
| Contact sheet cục bộ (`data/contact_sheet_VN01.jpg`, `VN02`) | 2 | 2 | `1648×796` px, lưới `5×4` |
| Export XML vòng 1 (`submission/cvat_export/v0/`) | 2 | 2 | `N15_VN02_khanh.xml` (20 track, 241 tf), `N15_VN07_khanh.xml` (12 track, 146 tf); đã scrub |
| Export XML vòng 2 (`submission/cvat_export/v1/`) | 3 | 3 | `N15_VN01_khanh.xml` (4 track, 70 tf), `N15_VN02_khanh.xml` (20 track, 241 tf), `N15_VN07_khanh.xml` (13 track, 155 tf); đã scrub |

---

## 5. Ca khó thực tế ghi nhận (đối chiếu `submission/edge_cases.csv`)

| Mã EC | Clip | Frame | Mô tả tình huống | Rule ID | Mã CR / Trạng thái |
|---|---|---|---|---|---|
| `EC-06` | `VN02` / `VN07` | `f000-f019` | Xe chắn lòng đường; bất đồng chia 1 polygon `direct` vs nhiều polygon `direct`/`alternative` hoặc vẽ amodal (overlap `VN07` `drivable` F1=`0.00/0.13/0.49`, `VN02` F1=`0.37/0.52/0.61`) | `R-TRK-02` | `CR-N15-02` (`submitted`) |
| `EC-10` | `VN02` / `VN07` | `f000-f004` | Bất đồng vạch làn mờ/ngữ cảnh: `VN02` `lane.style` κ=`0.00`, α=`-0.222` (`khanh` gán `solid` 4 tf, `viet` gán `dashed` 4 tf); `VN07` `lane` F1=`0.00` với `khanh` (0 tf) | `R-SIGN-01` | `CR-N15-04` (`submitted`) |
