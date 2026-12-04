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

*Ngoài phạm vi:* bỏ qua 4 lớp `stop_line`, `crosswalk`, `road_arrow`, `road_text`, mọi xe/người và biển quảng cáo (ví dụ *NSG Ads*, *carek.vn* ở `clip_421`).

## 2. Năm quy tắc bắt buộc cho video (Road v2.0 · v0)

Khuôn: `[R-<NHÓM>-<số>] Khi <kịch bản>, thì <lớp | thuộc tính | hình học> phải <hành vi>, đạt <tiêu chí đo được>.`

1. **ID ổn định & độ mượt:** `[R-TRK-1]` Khi cùng một phần tử đường hiển thị liên tục giữa các frame, thì track phải dùng **Track mode** giữ nguyên 1 `track_id`, đạt (a) **trên 1 bản gán:** `0` ID switch (QCV-21) và lệch hình học giữa 2 frame liền kề `≤ 10 px` (QCV-23); (b) **khi so 2 bản gán (IAA/gold):** polyline lệch trung bình `≤ 5 px`, box/polygon `IoU ≥ 0,5`. *(Dương: `clip_421 f0–f49` biển đỏ/xanh giữ 1 ID · Âm: vẽ bằng Shape mode tách ID · Road v2.0 · v0)*
2. **Khi bị che khuất:** `[R-TRK-2]` Khi phần tử bị xe, người hoặc vùng làm mờ che một phần hoặc che kín `< 5` frame liên tiếp, thì track phải bật `occluded="1"` và giữ nguyên `track_id`, đạt `0` lỗi QCV-21/QCV-24. *(Dương: `clip_421 f0` bó vỉa trái bị xe máy che nhẹ vẫn giữ 1 track · Âm: tách 2 track ID · Road v2.0 · v0)*
3. **Kết thúc track & tái xuất hiện:** `[R-TRK-3]` Khi phần tử ra khỏi khung hình, bị che kín `≥ 5` frame liên tiếp, hoặc hộp có **cạnh ngắn `< 12 px`**, thì bật `outside="1"` ở frame đầu tiên biến mất/nhỏ dưới ngưỡng (hoặc bỏ qua nếu cạnh ngắn `< 12 px` ngay từ đầu); nếu xuất hiện lại sau khi bị che kín `≥ 5` frame thì **tạo `track_id` mới**, đạt `0` nhãn thừa và `0` ID switch do lệch quy ước. *(Dương: `clip_092 f28` đèn `10×18 px` bỏ qua, `f42` đạt `12×25 px` mới gán · Âm: vẽ hộp cạnh ngắn `< 12 px` · Road v2.0 · v0)*
4. **Bắt đầu track mới & phạm vi:** `[R-TRK-4]` Khi phần tử đường hợp lệ (không phải biển quảng cáo/bảng hiệu) xuất hiện rõ với hộp có **cạnh ngắn `≥ 12 px`** hoặc vạch làn/bó vỉa dài `≥ 30 px`, thì tạo track mới từ đúng frame đầu tiên đạt ngưỡng, đạt `F1 ≥ 0,85` và `0` nhãn ngoài taxonomy. *(Dương: `clip_421 f0` biển cấm đỏ & biển chỉ dẫn xanh · Âm: gán biển quảng cáo *NSG Ads* · Road v2.0 · v0)*
5. **Thuộc tính đổi theo thời gian:** `[R-LIGHT-1]` Khi `traffic_light` đổi pha thật, thì đổi `color` **ngay tại frame đầu tiên** của pha mới; nếu pha mới kéo dài `< 3` frame (chói, nhấp nháy) thì giữ màu cũ hoặc gán `unknown`, đạt `0` flicker (QCV-22) và khớp frame đổi màu với `team-gold`. *(Dương: `clip_002`, `clip_084` đổi pha đúng frame đầu · Âm: đổi `green→red→green` trong 1 frame · Road v2.0 · v0)*

## 3. Ca chưa rõ để ngỏ ở v0 (ghi vào `edge_cases.csv` & đề xuất CR ở Task 5)

- `[R-AMB-1]` **Cụm nhiều biển chỉ dẫn ghép sát nhau trên cầu vượt (`clip_421 f0`, `clip_084`):** gộp 1 box `information` hay tách từng tấm biển riêng lẻ.
- `[R-AMB-2]` **Vạch làn mờ/chói đèn vào ban đêm (`clip_086`):** ranh giới phân loại `lane.style` (`solid` vs `dashed`) và `lane.color` khi vạch bị tróc sơn hoặc lóa đèn.
- `[R-AMB-3]` **Ranh giới `drivable` và `road_curb` khi xe đông che sát mép đường (`clip_421 f0`, `clip_226`):** cắt polygon `drivable` sát thân xe chắn trước hay vẽ xuyên dưới gầm xe.
