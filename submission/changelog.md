# Changelog guideline v0 → v1

Chưa áp dụng thay đổi

*(Theo quy tắc nộp bài khi CR còn chờ duyệt: cả 4 đề xuất `CR-N15-01` đến `CR-N15-04` trong `submission/cr_form.csv` đang ở trạng thái `chờ duyệt` từ Coach, nên `submission/guideline_v1.pdf` tạm giữ nguyên toàn bộ 5 quy tắc của `guideline_v0.pdf` và chưa sửa quy tắc nào chưa được duyệt. Khi Coach phản hồi duyệt, chỉ áp dụng các CR có trạng thái `đã duyệt` vào `guideline_v1.pdf` và điền bảng thay đổi tương ứng.)*

## Nhật ký đề xuất đang chờ duyệt (`submission/cr_form.csv`)

| Rule ID | Đề xuất (CR) | Trạng thái | Tóm tắt căn cứ số liệu (IAA v0) |
|---|---|---|---|
| `R-LIGHT-01` | `CR-N15-01` | chờ duyệt | `VN02` `traffic_light` F1 = `0,01` / `0,02` / `0,11`; `viet` có `4` flicker (`#11`, `#12`) |
| `R-TRK-02` | `CR-N15-02` | chờ duyệt | `VN07` `drivable` F1 = `0,00` / `0,13` / `0,49`; `VN02` `drivable` F1 = `0,37` / `0,52` / `0,61` |
| `R-SIGN-01` | `CR-N15-03` | chờ duyệt | `VN07` `traffic_sign.group` κ = `0,35` / `0,36`, α = `0,711`; `VN02` κ `minh↔viet` = `0,56`, α = `0,793` |
| `R-SIGN-01` | `CR-N15-04` | chờ duyệt | `VN02` `lane.style` κ = `0,00`, α = `-0,222` (< `0,667`); `VN07` `lane` F1 `khanh` = `0,00` vs `minh↔viet` = `0,80` |
