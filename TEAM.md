# Nhóm N15 — 10 clip, 200 frame

- **Lớp:** K5-L2 · **nhóm:** N15 · **lead:** Nguyễn Gia Huy.
- **Kho dữ liệu chung:** [Drive của nhóm — clips, frames và contact sheet](https://drive.google.com/drive/folders/1CVltVVV4pBVxTrL8GH3D4MXzkRJ3Ei2o). Pull GitHub không tải ảnh hoặc task CVAT về máy thành viên.
- Theo đề `Lab_Day_20.html` Coach cung cấp: **10 video nguồn khác nhau → 10 clip × 4 giây × 5 fps = 200 frame**, rộng 1280 px, giữ tỷ lệ hình.
- Đã tải từ Drive và kiểm **200 ảnh, 20 ảnh/clip, 200 SHA-256 khác nhau**. Bản Drive VN03 rộng 1920 px, VN04 rộng 3840 px; bộ chuẩn hóa ở `data/submission_upload/frames/` rộng 1280 px. Bản tải gốc giữ tại `data/self_collected/frames/`.
- Lead xác nhận cả 5 thành viên đã che mặt và biển số. Đây là xác nhận của nhóm; chưa phải kết quả kiểm riêng tư chi tiết 200 ảnh. Chưa đối chiếu timestamp ảnh với video nguồn.
- `submission/sources.csv` ghi đủ 10 nguồn; **10/10 nguồn hiện có Creative Commons Attribution** theo metadata YouTube kiểm ngày 04/12/2026. Phiên bản CC BY 3.0 lấy từ CSV Coach. Tên 10 file clip đã đối chiếu trực tiếp trên Drive: VN01–VN08 là `VNxx.mp4`, VN09/VN10 là `VNxx_4s.mp4`. Chưa đo duration/timestamp video Drive.
- **Ngày quay khác ngày đăng:** VN02/VN08 công bố tháng 12/2024; VN05 ghi tháng 8/2025 nhưng mâu thuẫn ngày đăng 13/01/2025, cần xác minh. 7 nguồn khác chưa công bố ngày quay trong mô tả đã đọc; để trống đúng mục 7 “Ngày quay (nếu biết)”. CSV giữ ngày đăng trong `note`, không dùng thay ngày quay. Không tự thêm ngày 01 khi chỉ biết tháng/năm.
- Dữ liệu ảnh/clip và contact sheet lưu trong **Drive lớp**, không đưa lên GitHub public theo mục 3 “An toàn và quyền riêng tư” của đề. Gói để upload: `data/submission_upload/` gồm `sources.csv`, `contact_sheet.jpg`, `frames/`; Git bỏ qua `data/`. GitHub giữ TEAM.md, sources.csv và các hồ sơ/XML đã làm sạch.
- **Cần đồng bộ trước khi mọi người tạo thêm task:** Huy đưa bản chuẩn hóa VN03/VN04 trong `data/submission_upload/frames/` lên kho chung, kèm `sources.csv` và contact sheet mới. Chưa thực hiện upload này; ảnh VN03/VN04 tải từ Drive vẫn là bản 1920/3840 px. Cả nhóm dùng cùng bản 1280 px khi gán; nếu đã gán trên ảnh kích thước cũ, không nhập XML sang ảnh mới mà chưa chuyển tọa độ đúng tỷ lệ và kiểm lại.

Đề mới dùng dữ liệu tự thu thập, không cần tạo `pool.txt` hoặc phân lại bằng mã phiên. README/SUBMISSION và script kiểm phiên vẫn có thông số bài cũ; không dùng kết quả đó để khẳng định bộ 10 × 20 đã đạt toàn bộ yêu cầu mới.

## 1. Thành viên và trách nhiệm

| **Thành viên** | **Tài khoản GitHub** | **Bí danh XML** | **Vai vòng 1 → vòng 2** | **Phần việc chịu trách nhiệm** |
| -------------- | -------------------- | --------------- | ----------------------- | ------------------------------ |
| Nguyễn Quốc Khánh | `kanzh24` | `khanh` | Annotator A → Annotator A, sau đó kiểm chéo | Thu thập VN01/VN02; gán độc lập VN02 + VN07 ở cả 2 vòng, gán riêng VN01/VN10; sau khi lưu v1 kiểm chéo clip riêng của Việt. |
| Nguyễn Quốc Việt | `nguyenquocviet1002` | `viet` | Annotator B → Annotator B, sau đó kiểm chéo | Thu thập VN03/VN04; gán độc lập VN02 + VN07 ở cả 2 vòng, gán riêng VN03/VN04; tổng hợp nguồn, sau khi lưu v1 kiểm chéo clip riêng của Minh. |
| Đoàn Quang Minh | `doanquangminh14` | `minh` | Annotator C → Annotator C, sau đó kiểm chéo | Thu thập VN05/VN06; gán độc lập VN02 + VN07 ở cả 2 vòng, gán riêng VN05/VN06; tổng hợp ca khó, sau khi lưu v1 kiểm chéo clip riêng của Khánh. |
| Mai Quang Khải | `twilightzone2914` | `khai` | Reviewer / QA, Annotator → Reviewer / QA, Annotator | Thu thập VN07/VN08; gán riêng VN08; sau khi có đủ v1 độc lập, phân xử 2 overlap thành team-gold, kiểm clip VN09 và tổng hợp QC ít nhất 60 nhãn clip riêng. |
| Nguyễn Gia Huy | `VamosHuiJia` | `huy` | Lead, Guideline owner, Annotator → Lead, kiểm chéo | Thu thập VN09/VN10; gán riêng VN09; quản lý guideline/CR, kiểm VN08, tổng hợp số liệu, gói nộp và 5 slide. Bản VN08 đã review là thử nghiệm pre-label; chưa coi là bản độc lập của Khải. |

**Thu thập vẫn là 2 video/người.** Phân gán nhãn khác phân thu thập để đúng 3 annotator × (2 overlap + 2 riêng), Reviewer và lead mỗi người 1 clip riêng. Không chia 20 frame của 1 clip cho nhiều người; trên overlap, mỗi annotator làm **đủ cả 20 frame** trong task riêng.

## 2. Phụ trách thu thập clip và nguồn

Giữ đúng 10 nguồn đã phân. Khoảng cắt là `[start, start + 4 s)`; 20 ảnh dự kiến tại 0,0; 0,2; …; 3,8 giây. Đây là kế hoạch thời gian, chưa phải phép kiểm từ video gốc.

| Người làm | Clip mới / mã metadata | Link video nguồn | Đoạn 4 giây trên video gốc | Frame toàn nhóm | Cảnh / phần tử được metadata gợi ý |
|---|---|---|---|---|---|
| Nguyễn Quốc Khánh | **VN01** / `clip_023` | [Mở video](https://youtu.be/mLbwXWPyGmc?t=1276) | 00:21:16 → 00:21:20 | F001–F020 | day; `traffic_light` |
| Nguyễn Quốc Khánh | **VN02** / `clip_084` | [Mở video](https://youtu.be/Gb8T3j2H890?t=867) | 00:14:27 → 00:14:31 | F021–F040 | night; `traffic_light / traffic_sign` |
| Nguyễn Quốc Việt | **VN03** / `clip_126` | [Mở video](https://youtu.be/jQInS_5SpD8?t=332) | 00:05:32 → 00:05:36 | F041–F060 | dusk; `road_curb` |
| Nguyễn Quốc Việt | **VN04** / `clip_226` | [Mở video](https://youtu.be/5blZbTi2DfM?t=812) | 00:13:32 → 00:13:36 | F061–F080 | day; `road_curb` |
| Đoàn Quang Minh | **VN05** / `clip_011` | [Mở video](https://youtu.be/6JuxWcAf-wM?t=2113) | 00:35:13 → 00:35:17 | F081–F100 | day; `road_arrow / traffic_light` |
| Đoàn Quang Minh | **VN06** / `clip_406` | [Mở video](https://youtu.be/Cm6lvWc9c8E?t=476) | 00:07:56 → 00:08:00 | F101–F120 | day; `road_curb` |
| Mai Quang Khải | **VN07** / `clip_083` | [Mở video](https://youtu.be/qJgXIqXMUhc?t=2410) | 00:40:10 → 00:40:14 | F121–F140 | day; `traffic_sign` |
| Mai Quang Khải | **VN08** / `clip_086` | [Mở video](https://youtu.be/ESAeLT-WZdY?t=2264) | 00:37:44 → 00:37:48 | F141–F160 | night; `lane` |
| Nguyễn Gia Huy | **VN09** / `clip_024` | [Mở video](https://youtu.be/_z6S_QwVaqw?t=679) | 00:11:19 → 00:11:23 | F161–F180 | day; `road_curb` |
| Nguyễn Gia Huy | **VN10** / `clip_233` | [Mở video](https://youtu.be/4CFpQ8JSOAk?t=332) | 00:05:32 → 00:05:36 | F181–F200 | day; `crosswalk` |

Metadata mô tả 7 clip ban ngày, 1 chạng vạng, 2 ban đêm. Không gán `road_arrow`/`crosswalk` chỉ vì metadata có gợi ý: phạm vi guideline v0 gồm **lane, road_curb, drivable, traffic_sign, traffic_light**.

## 3. Dẫn chứng phân công nằm ở đâu trong đề?

Đối chiếu **`Lab_Day_20.html` bản Coach gửi** (đề 10 clip × 20 frame). Các dòng dưới là vị trí trong bản HTML Huy đang có; nếu bản khác đổi dòng, tìm đúng tên mục hoặc câu trích. README/SUBMISSION và `lab/AGENTS.md` của repo còn thông số bài cũ 7 clip × 50 frame, không dùng số clip/frame cũ để chia bộ này.

| Nội dung phải làm | Vị trí trong đề Coach | Dẫn chứng / cách áp dụng cho N15 |
|---|---|---|
| 2 overlap + 8 clip riêng | **Mục 3 → Chia 10 clip trong nhóm**, dòng 423–428 | Bảng ghi overlap **2 clip / 40 frame**, clip riêng **8 clip / 160 frame**. N15 chọn VN02 và VN07 làm overlap; 8 clip còn lại là riêng. |
| Nhóm 5 người phân 8 clip riêng thế nào? | **Mục 3 → Chia 10 clip trong nhóm → Clip riêng**, dòng 428 | “mỗi người gán nhãn 2 clip, Reviewer 1, Guideline owner 1”. N15 có 3 annotator Khánh/Việt/Minh: 2 + 2 + 2; Khải và Huy: 1 + 1, tổng 8. |
| Không chia đôi frame của overlap | **Mục 6 → Task 0, ý 4**, dòng 523 | “mỗi người gán nhãn một task”. Mỗi annotator gán cả 20 frame của từng overlap trên task riêng; không phải Khánh làm 7 frame, Việt 7, Minh 6. |
| Overlap xong có phải làm riêng? | **Mục 6 → Task 3, ý 1**, dòng 572 | “Mỗi người gán nhãn làm 2 overlap clip trước ... xong mới làm clip riêng.” **Có: 3 annotator làm 2 overlap trước, sau đó vẫn làm 2 clip riêng/người.** |
| Không trao đổi đáp án overlap trước Task 5 | **Mục 6 → Kickoff → Annotator**, dòng 490–500; **Task 3, ý 1** | Mỗi annotator tự kiểm và sửa trên bản của mình. Dùng cùng model gốc được, không chép bản human-review của nhau. |
| Gán track xuyên suốt 20 frame | **Mục 2 → Vì sao gán nhãn video**; **Task 3, ý 2–5** | Giữ ID, đổi thuộc tính đúng thời điểm, nội suy rồi kiểm các frame giữa. 20 frame là 1 chuỗi; không coi mỗi ảnh là 1 bộ ID mới. |
| Phải xuất định dạng nào? | **Mục 6 → Task 3, ý 6**, dòng 577; **Mục 7 → Gói nộp**, dòng 660 | “CVAT for video 1.1”, tên `nhom_clip_nguoigan.xml`; overlap mỗi annotator 1 XML/clip và thêm team-gold sau phân xử. |
| Clip riêng vẫn phải có nhãn để QC | **Mục 6 → Task 6, ý 4**, dòng 632 | “lấy ít nhất 60 nhãn từ các clip riêng”. QC 60 **nhãn**, không phải 60 ảnh hoặc 60 track tùy ý. |
| Ảnh/clip không đăng công khai | **Mục 3 → An toàn và quyền riêng tư**, dòng 445 | “Dữ liệu chỉ lưu trong thư mục Drive của lớp; không đăng công khai.” Contact sheet giữ trong gói Drive; không stage ảnh cùng hồ sơ GitHub public. |

Các **mã VNxx, tên người phụ trách cụ thể và cặp VN02/VN07** là phân công của N15 theo yêu cầu của lead, không phải Coach chỉ định đích danh. VN02 có giao lộ đêm/đèn; VN07 có đường hẹp/vạch mờ và nhiều che khuất. Đây là cặp đề xuất theo mục 3 (1 giao lộ có đèn + 1 đoạn vạch mờ/bị che); không khẳng định có phép xếp hạng độ khó định lượng cả 10 clip.

## 4. Chính xác từng người gán clip và frame nào?

**Mỗi clip trong bảng là toàn bộ thư mục `frames/VNxx/`, đủ `VNxx_f000.jpg` đến `VNxx_f019.jpg` (20 ảnh).** Các ảnh đã chia ban đầu là phân công **thu thập**, không tự động là phân công **label**. Ví dụ VN10 do Huy thu thập, nhưng Khánh gán riêng; VN02 do Khánh thu thập, nhưng cả 3 annotator gán độc lập.

| Thành viên | Gán overlap trước — đủ 40 frame/người | Sau đó gán clip riêng | Tổng frame phải kiểm/gán vòng 1 | XML vòng 1 cần bàn giao |
|---|---|---|---:|---|
| **Khánh** (`khanh`) | VN02: `VN02_f000.jpg` → `VN02_f019.jpg`; VN07: `VN07_f000.jpg` → `VN07_f019.jpg` | VN01: `VN01_f000.jpg` → `VN01_f019.jpg`; VN10: `VN10_f000.jpg` → `VN10_f019.jpg` | **80** | `N15_VN02_khanh.xml`, `N15_VN07_khanh.xml`, `N15_VN01_khanh.xml`, `N15_VN10_khanh.xml` |
| **Việt** (`viet`) | VN02: `VN02_f000.jpg` → `VN02_f019.jpg`; VN07: `VN07_f000.jpg` → `VN07_f019.jpg` | VN03: `VN03_f000.jpg` → `VN03_f019.jpg`; VN04: `VN04_f000.jpg` → `VN04_f019.jpg` | **80** | `N15_VN02_viet.xml`, `N15_VN07_viet.xml`, `N15_VN03_viet.xml`, `N15_VN04_viet.xml` |
| **Minh** (`minh`) | VN02: `VN02_f000.jpg` → `VN02_f019.jpg`; VN07: `VN07_f000.jpg` → `VN07_f019.jpg` | VN05: `VN05_f000.jpg` → `VN05_f019.jpg`; VN06: `VN06_f000.jpg` → `VN06_f019.jpg` | **80** | `N15_VN02_minh.xml`, `N15_VN07_minh.xml`, `N15_VN05_minh.xml`, `N15_VN06_minh.xml` |
| **Khải** (`khai`) | Không nhận bản overlap độc lập vòng 1; chờ đủ bản để review/phân xử đúng bước | VN08: `VN08_f000.jpg` → `VN08_f019.jpg` | **20** | `N15_VN08_khai.xml` |
| **Huy** (`huy`) | Không nhận bản overlap độc lập vòng 1; giữ guideline và tổng hợp | VN09: `VN09_f000.jpg` → `VN09_f019.jpg` | **20** | `N15_VN09_huy.xml` |

**Kiểm phép chia:** 2 overlap × 3 annotator × 20 = 120 lượt frame; 8 clip riêng × 20 = 160 lượt frame; tổng **280 lượt frame / 14 bản XML vòng 1**, nhưng chỉ **200 ảnh nguồn khác nhau**. Overlap được 3 người gán lặp có chủ đích để đo IAA, không phải dữ liệu bị trùng sai. Khải/Huy kiêm gán 1 clip riêng theo đúng bảng vai của đề, không phải 2 annotator overlap bổ sung.

Mỗi người gán **mọi đối tượng xuất hiện thuộc 5 lớp đã chốt**: `lane`, `road_curb`, `drivable`, `traffic_sign`, `traffic_light`; không chia lớp kiểu “Khánh chỉ gán lane”. Không ép một ảnh phải có đủ cả 5 lớp nếu không xuất hiện. Dùng thuộc tính và vùng không gán trong guideline v0; không gán xe/người. Phải kiểm **20/20 frame**, được vẽ keyframe rồi nội suy, không phải chỉ sửa 10 frame đầu. “10 track đầu” là phạm vi thử nghiệm ở Task 2, không giới hạn Task 3.

## 5. Round 1 — thao tác và bàn giao

1. Đọc `submission/guideline_v0.pdf`. Giữ nguyên 5 Rule ID hiện có; thay đổi quy tắc phải có CR được duyệt.
2. **Hai overlap: VN02 và VN07.** Ba annotator Khánh, Việt, Minh mỗi người nhận 2 task riêng, cùng bộ ảnh chuẩn và cùng guideline. Không xem/chép bản đã sửa của người khác; chưa trao đổi bất đồng trước Task 5.
3. Theo phương án trong `submission/prelabel_report.md`, có thể dùng cùng bản SAM 3 gốc làm khởi tạo rồi mỗi người tự sửa. Task trống mới tạo chưa có nghĩa đã chạy SAM 3. Không lấy bản human-review của người khác làm kết quả độc lập.
4. Trong CVAT dùng **Track**, gán toàn bộ 20 frame (f000–f019) cho cả 5 lớp trong phạm vi; giữ ID, `outside`/occlusion và thay đổi màu đèn đúng frame. Chỉ có 20 ảnh nhưng có thể có nhiều track/nhãn hơn 20.
5. Xuất **CVAT for video 1.1** vào `submission/cvat_export/v0/`: `N15_VN02_khanh.xml`, `N15_VN07_khanh.xml`; tương tự `viet`, `minh` (**6 XML độc lập**). Giữ nguyên bản v0 trước khi sửa vòng 2.
6. Sau khi lưu 2 XML overlap, 3 annotator làm 2 clip riêng/người theo bảng mục 4. Khải làm VN08 và Huy làm VN09 song song. Lưu bản vòng 1 ban đầu vào `submission/cvat_export/v0/` (**6 overlap + 8 riêng = 14 XML**); khi đo IAA chỉ chọn 3 XML **cùng một overlap**, không đem các clip khác nhau so với nhau. Ghi ca khó thực tế vào `submission/edge_cases.csv`.
7. Bản VN08 Huy đã review nằm trong `submission/prelabel/` là bằng chứng thử model Task 2. Khải có thể dùng bản model gốc để tự review, nhưng không đổi tên bản Huy đã sửa thành `N15_VN08_khai.xml` rồi coi là Khải tự làm. Chỉ bàn giao XML thực tế của đúng người gán.

Đã kiểm **14 task trống (6 overlap + 8 riêng)**, mỗi task có 20 ảnh 1280 × 720, 5 lớp đúng taxonomy, **0 track và 0 shape** tại thời điểm bàn giao. Chưa chạy SAM 3 trên các task mới này. Link dưới trỏ tới CVAT trên **máy Huy**; mở `localhost` trên máy khác sẽ trỏ tới CVAT của máy đó, không tự truy cập được máy Huy. Các task chưa gán tài khoản CVAT cho từng thành viên; bí danh trong tên chỉ phân công công việc.

| Annotator | VN02 — overlap ban đêm | VN07 — overlap ban ngày |
|---|---|---|
| Khánh (`khanh`) | [Task 63 / Job 139](http://localhost:8080/tasks/63/jobs/139) | [Task 64 / Job 138](http://localhost:8080/tasks/64/jobs/138) |
| Việt (`viet`) | [Task 65 / Job 140](http://localhost:8080/tasks/65/jobs/140) | [Task 66 / Job 141](http://localhost:8080/tasks/66/jobs/141) |
| Minh (`minh`) | [Task 67 / Job 142](http://localhost:8080/tasks/67/jobs/142) | [Task 68 / Job 143](http://localhost:8080/tasks/68/jobs/143) |

**8 task clip riêng — mỗi task đủ 20 frame:**

| Người làm | Clip riêng 1 | Clip riêng 2 |
|---|---|---|
| Khánh | [VN01 — Task 69 / Job 144](http://localhost:8080/tasks/69/jobs/144) | [VN10 — Task 70 / Job 145](http://localhost:8080/tasks/70/jobs/145) |
| Việt | [VN03 — Task 71 / Job 147](http://localhost:8080/tasks/71/jobs/147) | [VN04 — Task 72 / Job 146](http://localhost:8080/tasks/72/jobs/146) |
| Minh | [VN05 — Task 73 / Job 148](http://localhost:8080/tasks/73/jobs/148) | [VN06 — Task 74 / Job 149](http://localhost:8080/tasks/74/jobs/149) |
| Khải | [VN08 — Task 75 / Job 150](http://localhost:8080/tasks/75/jobs/150) | — |
| Huy | [VN09 — Task 76 / Job 151](http://localhost:8080/tasks/76/jobs/151) | — |

VN08 Task 62 / Job 137 cũ vẫn giữ **26 track** Huy đã review, không bị thay bằng task mới. Nếu thành viên dùng CVAT riêng, tải **đúng cùng 20 ảnh 1280 px/clip**, tạo task tên theo mẫu N15 và dùng 5 lớp/thuộc tính từ guideline + taxonomy; không nhập đường dẫn `D:` của máy Huy vào máy mình. Các bản cùng overlap phải có tên ảnh, thứ tự f000–f019 và kích thước trùng nhau. Pull GitHub chỉ nhận hồ sơ, không nhận task, tài khoản CVAT hay ảnh.

Tên ảnh chuẩn `VNxx_f000.jpg` … `VNxx_f019.jpg`. Mỗi task chứa đúng 20 ảnh theo thứ tự tên, không lấy mẫu lại hoặc nhân bản ảnh. XML frame là 0–19; mã F001–F200 trong bảng thu thập chỉ để kiểm đếm.

## 6. Sau khi có 6 XML overlap v0 và phần clip riêng

1. Chạy IAA từ các bản thật: F1, độ lệch polyline, kappa/alpha, ID switch/flicker; chọn 3 bất đồng để đối chiếu, ghi đúng số thực tìm thấy.
2. Triage ít nhất 5 ca A/B/C/D; chuẩn bị ít nhất 3 CR và lưu phản hồi Coach. Chỉ CR đã duyệt được đưa vào guideline v1/changelog; mục tiêu ít nhất 1 CR được duyệt.
3. Cùng 3 annotator sửa độc lập cả 2 overlap theo v1, xuất **6 XML v1**, đo lại trước khi kiểm chéo. Sau đó Reviewer tạo **2 team-gold** trong task mới; giữ các bản v1 độc lập.
4. QC ít nhất **60 nhãn phân biệt** trên clip riêng; kiểm nguồn/giấy phép, riêng tư và định dạng dữ liệu, ghi lỗi thật. Tính số liệu rồi viết `✓ Release` / `⏸ Hold` / `↻ Rework` theo quy tắc.
5. Hoàn thiện `guideline_v1.pdf`, `changelog.md`, `iaa_report.md`, `gold_report.md`, `qc2_sheet.csv`, `decision.md`, `present.pdf` 5 slide và hồ sơ CR. Đóng gói cùng hồ sơ pre-label đã có và dữ liệu Drive.

Giữ cùng 3 bí danh trên 2 overlap đến khi xuất đủ bản v1 để so v0 → v1 công bằng, rồi đổi vai kiểm chéo/phân xử (hướng dẫn repo `lab/AGENTS.md`, phần “Task 4 và Task 6”, cùng mục “Vai” của đề Coach). Clip riêng sửa các nhãn bị ảnh hưởng bởi CR đã duyệt rồi lưu bản cuối vào `submission/cvat_export/v1/` đúng người gán. Bộ cuối v1 có **8 XML riêng + 6 XML overlap độc lập + 2 XML team-gold = 16 XML**. Không thay bản độc lập bằng team-gold để làm đẹp IAA.

## 7. Ngày quay và ngày đăng — bằng chứng nguồn

Đã đọc metadata và mô tả của **10/10 video YouTube** ngày 04/12/2026, không tải lại video dài. Cả 10 nguồn hiện trả về giấy phép Creative Commons Attribution; bản CSV Coach ghi CC BY 3.0. `recorded_date` giữ **đúng mức tháng/năm** được tác giả công bố, hoặc để trống nếu chưa biết theo **mục 7 → Các cột sources.csv** (dòng 676: “Ngày quay (nếu biết)”). Ngày dưới tiêu đề YouTube là ngày đăng; không tự dùng làm ngày quay.

| Clip / nguồn | Ngày đăng YouTube | Ngày quay công bố trong mô tả | Cách ghi trong CSV |
|---|---|---|---|
| [VN01](https://www.youtube.com/watch?v=mLbwXWPyGmc) | 2026-06-18 | Chưa thấy công bố | `recorded_date` trống; ngày đăng trong note |
| [VN02](https://www.youtube.com/watch?v=Gb8T3j2H890) | 2024-12-22 | December 2024 | `2024-12`; không tự thêm ngày |
| [VN03](https://www.youtube.com/watch?v=jQInS_5SpD8) | 2026-11-10 | Chưa thấy công bố | Trống; không suy từ “Chủ nhật” trong tiêu đề |
| [VN04](https://www.youtube.com/watch?v=5blZbTi2DfM) | 2024-10-27 | Chưa thấy công bố ngày/tháng/năm | Trống; không suy từ “autumn” |
| [VN05](https://www.youtube.com/watch?v=6JuxWcAf-wM) | 2025-01-13 | August 2025 | `2025-08` **theo lời nguồn, có mâu thuẫn**: tháng quay sau ngày đăng; note ghi rõ cần xác minh, không coi là ngày đã xác nhận |
| [VN06](https://www.youtube.com/watch?v=Cm6lvWc9c8E) | 2024-11-20 | Chưa thấy công bố ngày/tháng/năm | Trống; không suy từ “fall” |
| [VN07](https://www.youtube.com/watch?v=qJgXIqXMUhc) | 2024-12-11 | Chưa thấy công bố ngày/tháng/năm | Trống; không suy từ “late autumn” |
| [VN08](https://www.youtube.com/watch?v=ESAeLT-WZdY) | 2024-12-26 | December 2024 | `2024-12`; không tự thêm ngày |
| [VN09](https://www.youtube.com/watch?v=_z6S_QwVaqw) | 2026-11-18 | Chưa thấy công bố | Trống; không lấy ngày đăng thay ngày quay |
| [VN10](https://www.youtube.com/watch?v=4CFpQ8JSOAk) | 2026-08-11 | Chưa thấy công bố | Trống; ngày đăng trong note |

## 8. Phần nào đã có, phần nào chưa thể coi là xong?

| Hạng mục | Trạng thái thực tế |
|---|---|
| Nguồn | 10/10 nguồn có metadata CC; tên 10/10 clip đã kiểm trên Drive; ngày quay công bố ở mức tháng/năm cho 3 nguồn, trong đó VN05 có mâu thuẫn đã ghi note. 7 nguồn không biết ngày quay, không tự điền ngày đăng thay thế. |
| Ảnh và contact sheet | Đã kiểm 200/200 ảnh, đủ 20/clip; bản chuẩn hóa 200 ảnh 1280 × 720 tại `data/submission_upload/frames/`; contact sheet tại `data/submission_upload/contact_sheet.jpg`. Bản VN03/VN04 chuẩn hóa chưa được upload lại Drive. |
| 4 loại cảnh bắt buộc | Đã xem ảnh đầu/cuối 10 clip (20 ảnh) và contact sheet. Có bằng chứng rõ cho vạch làn VN05 f019 / VN10 f019; không vạch/vạch mờ VN06 f000 / VN07 f000; nhiều biển giao thông VN02 f019 / VN05 f000. Giao lộ có đèn xác nhận rõ ở VN02; **chưa xác nhận được clip thứ 2** đạt tiêu chí này qua mẫu đã xem. Metadata gợi ý traffic_light ở VN01/VN05 không tự chứng minh có giao lộ có đèn. Cần rà đủ chuỗi/Coach xác nhận, không đánh dấu đủ 4 nhóm cảnh hoặc tự đổi clip sau mốc khóa dữ liệu. |
| Hình học/thời gian và riêng tư | Đã kiểm kích thước, số lượng và hash ảnh. Chưa đo duration/fps của mọi clip Drive, chưa đối chiếu timestamp từng ảnh với video gốc, chưa kiểm riêng tư chi tiết 200 ảnh; không coi 200 file khác hash là bằng chứng 200 thời điểm đúng 5 fps. |
| Task 1/2 | Đã có guideline v0 PDF, prelabel_report và 2 XML VN08. Edge log có 9 dòng, gồm ca cần nhóm xác nhận; chưa coi 3 ca gợi ý là 3 đối tượng missed đã được chứng minh. |
| Task CVAT | 14/14 task đã xử lý xong, đủ 20 ảnh/task, đúng 5 lớp; tất cả đang trống tại thời điểm bàn giao. 6 overlap và 8 riêng đã có link ở mục 5; task VN08 thử nghiệm cũ vẫn giữ 26 track. |
| Task 3 trở đi | Chưa có 14 XML v0 thực tế, báo cáo IAA v0/v1, CR đã gửi/được duyệt, guideline v1/changelog, 16 XML cuối, QC ≥60 nhãn, quyết định hoặc slide. Chỉ tạo khi có công việc và số liệu thật. |

Chốt **phân công label** theo mục 4 là đúng phép chia trong đề. Chưa tuyên bố **toàn bộ bài lab** đã đủ chỉ vì sources.csv/TEAM.md đã điền; các kết quả gán nhãn, đo đồng thuận, CR và QC vẫn phải thực hiện theo trình tự trên.

Không tự điền số đồng thuận/QC, ký duyệt CR hoặc coi bản model là bản gán độc lập. Lead kiểm diff và tệp thật trước khi tự commit/push/merge.
