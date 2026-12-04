# CR-03 · bản nháp (Ngọc)

Điền sau Task 4, khi đã có `iaa_report.md` v0. Chỉ đề xuất cho ca triage **B** (quy tắc mơ hồ) hoặc **C** (khung hình quá khó, "không gán" cũng đúng). Ca **A** (một người gán sai) không cần CR.

Khi xong, Long chép dòng CSV cuối trang vào `submission/cr_form.csv` (hoặc một dòng `CR-03 - chờ duyệt - <nơi gửi>` vào `cr_ids.txt`). Rule ID phải giống hệt trong `edge_cases.csv`, `changelog.md`, `qc2_sheet.csv`.

| Trường | Nội dung |
|---|---|
| cr_id | CR-03 |
| team | … (mã nhóm Coach cấp) |
| proposer | ngoc |
| evidence | `<OVERLAP>` frame … – …; ví dụ: kappa `lane.style` v0 = … (iaa_report.md) |
| rule_id | R-…-… |
| current_rule | (chép nguyên câu quy tắc v0) |
| problem | Hai/ba cách hiểu: dat …, hung …, ngoc … (n frame lệch = …) |
| proposed_rule | `[R-<NHÓM>-<số>] Khi <kịch bản>, thì <lớp/thuộc tính/hình học> phải <hành vi>, đạt <tiêu chí đo được>.` |
| impact | Chỉ số kỳ vọng cải thiện (vd. kappa `traffic_light.color`, flicker, ID switch) |
| status | chờ duyệt → cập nhật `đã duyệt` / `từ chối` khi có phản hồi |
| coach_note | Người duyệt hoặc link phản hồi |

Ứng viên gợi ý (chọn theo bất đồng thật trên overlap clip): đèn giao thông đổi màu / nhấp nháy (`traffic_light.color`), vạch đứt bị che khuất (`lane.style`), track bị che rồi xuất hiện lại (ID switch), vạch mờ ở xa (có gán hay không).

```csv
cr_id,team,proposer,evidence,rule_id,current_rule,problem,proposed_rule,impact,status,coach_note
CR-03,…,ngoc,…,R-…-…,…,…,…,…,chờ duyệt,…
```
