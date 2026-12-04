# Guideline v0 · Nhóm VIP01 · Road v2.0 · Ngày 04/12/2026

> Tối đa 1 trang (`submission/guideline_v0.pdf`). Chỉ gán 5 lớp phần tử đường bên dưới cho cả hai vòng (v0 & v1) trên 7 clip bắt buộc (`clip_086`, `clip_002`, `clip_084`, `clip_092`, `clip_198`, `clip_226`, `clip_421`). **Tuyệt đối không gán** xe, người, biển quảng cáo thương mại hoặc bảng hiệu cửa hàng.

## 1. Năm lớp cốt lõi và lý do chọn

| Lớp | Hình học | Thuộc tính bắt buộc (in đậm = đổi theo frame) | Lý do chọn (theo 7 clip của nhóm VIP01) |
|---|---|---|---|
| `lane` | polyline | `position`, `style`, `color`, `kind` | Phần tử chính của overlap `clip_086` (ban đêm); đo Kappa/α cho `lane.style`, `lane.color`. |
| `traffic_light` | rectangle | **`color`** (`red/yellow/green/off/unknown`), `type` | Xuất hiện chính ở `clip_002`, `clip_084`, `clip_092`; đo Kappa/α & flicker cho `traffic_light.color`. |
| `traffic_sign` | rectangle | `group` (`prohibitory/mandatory/warning/information/supplementary/other`) | Xuất hiện chính ở `clip_084`, `clip_092`, `clip_421`; đo Kappa/α cho `traffic_sign.group`. |
| `road_curb` | polyline | — | Ranh giới vỉa hè–mặt đường rõ ở `clip_198`, `clip_226`, `clip_421` (bó vỉa đỏ–trắng). |
| `drivable` | polygon | `area_type` (`direct/alternative`) | Có mặt trên mọi clip đô thị, đảm bảo cả 7 clip bắt buộc đều có nhãn hợp lệ cho mẫu QC. |

*Ngoài phạm vi:* bỏ qua 4 lớp `stop_line`, `crosswalk`, `road_arrow`, `road_text`, mọi phương tiện/người và biển quảng cáo (ví dụ biển *NSG Ads*, *carek.vn* trong `clip_421`).

## 2. Năm quy tắc bắt buộc cho video (Road v2.0 · v0)

Khuôn: `[R-<NHÓM>-<số>] Khi <kịch bản>, thì <lớp | thuộc tính | hình học> phải <hành vi>, đạt <tiêu chí đo được>.`

1. **ID ổn định:** `[R-TRK-1]` Khi cùng một phần tử đường còn hiển thị liên tục giữa các frame, thì track phải dùng **Track mode** giữ nguyên 1 `track_id`, đạt `0` ID switch và lệch hình học giữa 2 frame liền kề `≤ 10 px` (polyline lệch chuẩn `≤ 5 px`, box/polygon IoU `≥ 0,5`). *(Dương: `clip_421 f0–f49` biển đỏ/xanh giữ 1 ID · Âm: vẽ bằng Shape mode tách ID từng frame · Road v2.0 · v0)*
2. **Khi bị che khuất:** `[R-TRK-2]` Khi phần tử bị xe, người hoặc vùng làm mờ che một phần hoặc che kín `< 5` frame liên tiếp, thì track phải bật `occluded="1"` và giữ nguyên `track_id`, đạt `0` lỗi QCV-21/QCV-24. *(Dương: `clip_421 f0` bó vỉa trái bị xe máy che nhẹ vẫn nối 1 track · Âm: tách 2 track ID trước/sau xe · Road v2.0 · v0)*
3. **Kết thúc track & ngưỡng tối thiểu:** `[R-TRK-3]` Khi phần tử ra khỏi khung hình, bị che kín `≥ 5` frame liên tiếp, hoặc hộp nhỏ hơn `12×12 px` không nhận diện được, thì phải bật `outside="1"` ở frame biến mất đầu tiên (hoặc bỏ qua nếu nhỏ `< 12×12 px` ngay từ đầu), đạt `0` nhãn thừa. *(Dương: `clip_421 f0` bỏ qua đèn giao thông xa `< 12×12 px` · Âm: vẽ hộp mờ không đọc được màu · Road v2.0 · v0)*
4. **Bắt đầu track mới & phạm vi hình học:** `[R-SIGN-1]` Khi biển báo giao thông hợp lệ (không phải biển quảng cáo/bảng hiệu) xuất hiện rõ `≥ 12×12 px` hoặc vạch làn/bó vỉa dài `≥ 30 px`, thì tạo track mới từ đúng frame đầu tiên thấy rõ, đạt `F1 ≥ 0,85` và `0` nhãn ngoài taxonomy. *(Dương: `clip_421 f0` biển cấm đỏ & biển chỉ dẫn xanh · Âm: gán biển quảng cáo *NSG Ads* · Road v2.0 · v0)*
5. **Thuộc tính đổi theo thời gian:** `[R-LIGHT-1]` Khi `traffic_light` đổi pha thực tế, thì chỉ cập nhật `color` khi trạng thái mới giữ ổn định `≥ 3` frame (chói/mờ ban đêm không xác định được thì gán `unknown`), đạt `0` lần flicker (QCV-22). *(Dương: `clip_002`, `clip_084` đổi pha giữ ≥ 3 frame · Âm: đổi `green→red→green` trong 1 frame · Road v2.0 · v0)*

## 3. Ca chưa rõ để ngỏ ở v0 (ghi nhận & đề xuất CR ở Task 5)

- `[R-AMB-1]` **Cụm nhiều biển chỉ dẫn ghép sát nhau trên cầu vượt (`clip_421 f0`, `clip_084`):** gộp 1 box `information` hay tách từng tấm biển riêng lẻ.
- `[R-AMB-2]` **Vạch làn mờ/chói đèn vào ban đêm (`clip_086`):** ranh giới phân loại `lane.style` (`solid` vs `dashed`) và `lane.color` khi vạch bị tróc sơn hoặc lóa đèn.
- `[R-AMB-3]` **Ranh giới `drivable` và `road_curb` khi xe đông che sát mép đường (`clip_421 f0`, `clip_226`):** cắt polygon `drivable` sát thân xe chắn trước hay vẽ xuyên dưới gầm xe.
