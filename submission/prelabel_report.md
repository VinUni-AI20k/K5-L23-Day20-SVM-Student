# Báo cáo Task 2 — Pre-label VN08 / N15

## Kết quả bản review mới nhất

- Người review: Nguyễn Gia Huy (`huy`). Phạm vi **37/37 track model**, theo xác nhận của lead trong chat; không suy ra phạm vi này chỉ từ thay đổi của XML.
- Clip VN08: **20 frame**, 1280 × 720. Model gốc **37 track / 321 track-frame có mặt**; bản sau review **26 track / 199 track-frame có mặt**.
- Đã đối chiếu bản ảnh trong ZIP người dùng với snapshot đang lưu: **20/20 frame và 199/199 nhãn khớp** về hình học, lớp, thuộc tính, occlusion, source và z-order. Từ snapshot đó xuất lại **CVAT for video 1.1**, giữ ID, làm sạch metadata và bổ sung kích thước đã xác minh; không sửa nhãn.
- Bản ZIP review cũ đã được thay bằng bản mới. SHA-256 của ZIP mới: `975ab3ad6b55f1603cf7809abae8d929915beb2484dfa3b0c70a090429dd2515`.

| Kết quả theo script | Số track | Tỷ lệ trên 37 track model |
| --- | ---: | ---: |
| Giữ / accept | 24 | 64.86% |
| Sửa / edit | 2 | 5.41% |
| Xoá / delete | 11 | 29.73% |
| Track bổ sung / missed | 0 | Không tính tỷ lệ trên track model |

Hai track được script phân loại sửa: **model ID 0 (`drivable`, hình học)** và **model ID 19 (`road_curb`, vòng đời)**. ID được nhắc ở đây là ID trong XML model gốc, không phải số thứ tự sau khi CVAT xoá và đánh lại ID export.

**Accept đo mức gần như giữ nguyên so với bản máy, không chứng minh nhãn đúng. Missed=0 ở đây nghĩa là chưa có track mới được bổ sung và ghép thành missed; không chứng minh model không bỏ sót đối tượng.**

Đối chiếu riêng **10 track đầu** theo yêu cầu bài (ID model 0–9): **5 giữ (50%), 1 sửa (10%), 4 xoá (40%), 0 track bổ sung**. Nhóm đã review vượt mẫu 10 track nên bảng chính dùng toàn bộ 37 track.

### Số track theo lớp

| Lớp | Model | Sau review |
| --- | ---: | ---: |
| `drivable` | 1 | 1 |
| `lane` | 12 | 8 |
| `road_curb` | 10 | 5 |
| `traffic_sign` | 9 | 9 |
| `traffic_light` | 5 | 3 |
| **Tổng** | **37** | **26** |

### ID switch của model so với bản review

`svmlab.matching.compare` (Hungarian; box/polygon IoU ≥ 0.5, polyline sai lệch trung bình ≤ 20 px) và `id_switches` cho kết quả **0 ID switch trên 198 cặp track-frame khớp**.

Bản review là tham chiếu cho phép so này, chưa phải team-gold; đối tượng không ghép được không được đánh giá ID switch. Đây không phải phép đo IAA giữa các annotator độc lập và không thay báo cáo Task 4.

## Model và cấu hình thực tế

- SAM 3, `SAM3VideoSemanticPredictor`, Ultralytics 8.4.215; checkpoint `sam3.pt` đã có sẵn, RTX 4050 Laptop GPU, FP16. Không tải model mới.
- `drivable`: prompt `road`, imgsz=504, confidence=0.25, tối đa 4 đối tượng; lần chạy 289.892 giây gồm khởi tạo.
- 4 lớp bổ sung: prompts `road lane marking`, `road curb`, `traffic sign`, `traffic light`; imgsz=700, confidence=0.25, tối đa 64 đối tượng; lần chạy được dùng 127.621 giây gồm khởi tạo.
- Kiểu hình theo taxonomy: drivable polygon; lane/road_curb polyline; traffic_sign/traffic_light rectangle. Hai polyline lấy từ skeleton của mask, hướng gần ra xa, không lấy đường bao mask làm polyline. Các native ID được ánh xạ nhất quán qua frame và không trùng giữa hai lần chạy.
- Video trung gian FFV1 phát 5 fps, giữ nguyên pixel giải mã của 20/20 ảnh. Chưa xác minh thời điểm trích từ video nguồn.
- Bản máy dùng giá trị unknown/other khi taxonomy cho phép, các thuộc tính còn lại dùng mặc định. Các thuộc tính này không được model suy luận.

## Phương án pre-label cho Round 1

**Nội dung do trợ lý soạn theo yêu cầu của lead, dựa trên lựa chọn SAM 3 đã nêu trong chat; không ghi nhận một cuộc họp hoặc phê duyệt chưa diễn ra.**

Dùng **SAM 3 làm nhãn khởi tạo cho 5 lớp Road**, sau đó annotator tự kiểm và sửa hình học, thuộc tính, ID và vòng đời trên task riêng. Các bản overlap phải được làm độc lập, không lấy bản đã review của người khác làm kết quả của mình.

Hai dòng lý do dựa trên số đo thực tế:

1. Có **24/37 track (64.86%)** được giữ gần như nguyên theo tiêu chí script, nên có dữ liệu khởi tạo để người gán kiểm tiếp; đây không phải độ chính xác của model.
2. Có **13/37 track (35.14%)** cần sửa hoặc xoá; các thuộc tính Road vẫn có giá trị mặc định, vì vậy output SAM 3 phải qua review trước khi dùng làm nhãn cuối.

## Ví dụ cụ thể đã chuẩn bị cho edge-case log

Giữ nguyên **6 dòng do nhóm cung cấp**, thêm **3 dòng gợi ý kiểm tra EC-07–EC-09** trong `submission/edge_cases.csv`. Cả 3 dòng mới để open, chưa điền triage hoặc CR phê duyệt thay nhóm, không sửa guideline.

| Ca | Clip/frame | Bằng chứng đối chiếu | Phân biệt lỗi |
| --- | --- | --- | --- |
| EC-07 | VN08 f000, f001, f002 | Biển tròn bên phải nhìn thấy trong ảnh; model track 16 và review track 9 chỉ bắt đầu từ f004. Kiểm ngưỡng 8 px và độ rõ trước khi kéo dài đầu track. | Nghi thiếu đầu vòng đời của **1 đối tượng**, chưa phải 3 track missed |
| EC-08 | VN08 f000 | Hộp model traffic_sign 6 / review 3 bao bảng MIA MIX, vùng x904–928 và y449–481. | Nhận nhầm bảng cửa hàng; đối chiếu R-SIGN-01 |
| EC-09 | VN08 f000 | Hộp model traffic_light 9 / review 5 nằm trên chữ LED đỏ của toà nhà xa, vùng x630–650 và y372–381. | Nhận nhầm đèn/chữ trang trí; đối chiếu R-LIGHT-01 |

### Ba frame minh hoạ nghi bỏ sót đầu track

| Ví dụ ảnh | Đối tượng cần kiểm | Trạng thái trong model và review |
| --- | --- | --- |
| VN08_f000.jpg | Biển tròn bên phải, cùng đối tượng với model track 16 xuất hiện về sau | Chưa có track 16 / review 9 tại frame này |
| VN08_f001.jpg | Cùng biển tròn đó | Chưa có track 16 / review 9 tại frame này |
| VN08_f002.jpg | Cùng biển tròn đó | Chưa có track 16 / review 9 tại frame này |

**Ba ảnh trên minh hoạ 1 nghi vấn, không được đếm thành 3 đối tượng missed độc lập.** Theo hai XML hiện có, missed vẫn là **0 track mới được bổ sung**. Nếu Coach yêu cầu 3 ca bỏ sót độc lập, phần đó chưa đủ bằng chứng; ghi đúng giới hạn này thay vì biến 2 lỗi nhận nhầm thành bỏ sót. Không tự sửa XML review hoặc thay số liệu để đủ ví dụ.

### Cách xem và xử lý các ca

- Mở VN08 f000–f002 và đối chiếu biển bên phải với track bắt đầu f004 cho EC-07.
- Kiểm hộp MIA MIX và hộp chữ LED ở f000 cho EC-08, EC-09; chọn hành động theo guideline hiện hành.
- Nếu thay đổi nhãn, Save rồi xuất lại **CVAT for video 1.1**; chạy lại phép đo trên file mới. Số liệu 24 giữ / 2 sửa / 11 xoá vẫn thuộc bản review đang lưu, không tự đổi theo nhận xét trong báo cáo.
- Còn **3 track traffic_light** đều color=unknown (36 track-frame), **9 traffic_sign** group=other (56 track-frame), **8 lane** style=solid, color=other, position=other (39 track-frame): cần xác nhận theo ảnh, không suy ra chúng đúng chỉ vì file dùng giá trị hợp lệ.

Phần hồ sơ và phương án Round 1 đã được soạn để lead sử dụng. Nhóm xác nhận ca thực tế trong log trước khi coi chúng là kết quả annotation; sau đó tiếp tục Task 3 trên 2 overlap clip, mỗi annotator dùng task riêng và gán độc lập trước khi trao đổi.

## Tệp và cách tái lập phép đo

- Model gốc: `prelabel/N15_VN08_model.xml`.
- Review mới nhất, CVAT for video 1.1 đã làm sạch: `prelabel/N15_VN08_huy.xml`.
- Code chuẩn hoá và kiểm tra VN08: `code/sam3_prelabel.py` (Python standard library; chạy từ thư mục gốc repo).
- Kết quả thô do script sinh: `out/prelabel_VN08_measured.md`; JSON và đối chiếu nguồn nằm trong `data/prelabel/VN08/` (không commit ảnh/video).

```powershell
py -m svmlab.prelabel_acceptance --prelabel submission/prelabel/N15_VN08_model.xml --corrected submission/prelabel/N15_VN08_huy.xml --model "SAM3 video; 5 Road classes; FP16; conf=0.25; drivable imgsz=504; other4 imgsz=700" --out out/prelabel_VN08_measured.md
```

Đã review toàn bộ 37 track nên không dùng --reviewed-ids. Đối chiếu chỉ 10 track đầu thì thêm `--reviewed-ids "0,1,2,3,4,5,6,7,8,9"`.

## Chi tiết theo track


| Trạng thái | Track model | Track đã sửa | Lớp | Lý do sửa |
|---|---|---|---|---|
| edit | 0 | 0 | drivable | hình |
| accept | 1 | 1 | lane | — |
| accept | 5 | 2 | road_curb | — |
| accept | 6 | 3 | traffic_sign | — |
| accept | 8 | 4 | traffic_light | — |
| accept | 9 | 5 | traffic_light | — |
| accept | 10 | 6 | road_curb | — |
| accept | 11 | 7 | lane | — |
| accept | 14 | 8 | lane | — |
| accept | 16 | 9 | traffic_sign | — |
| accept | 17 | 10 | lane | — |
| edit | 19 | 11 | road_curb | vòng đời |
| accept | 20 | 12 | lane | — |
| accept | 23 | 13 | traffic_sign | — |
| accept | 24 | 14 | traffic_light | — |
| accept | 25 | 15 | traffic_sign | — |
| accept | 26 | 16 | lane | — |
| accept | 27 | 17 | traffic_sign | — |
| accept | 28 | 18 | traffic_sign | — |
| accept | 29 | 19 | road_curb | — |
| accept | 30 | 20 | traffic_sign | — |
| accept | 31 | 21 | traffic_sign | — |
| accept | 32 | 22 | road_curb | — |
| accept | 33 | 23 | lane | — |
| accept | 34 | 24 | lane | — |
| accept | 36 | 25 | traffic_sign | — |
| delete | 2 | — | lane | — |
| delete | 3 | — | lane | — |
| delete | 4 | — | road_curb | — |
| delete | 7 | — | traffic_light | — |
| delete | 12 | — | road_curb | — |
| delete | 13 | — | traffic_light | — |
| delete | 15 | — | lane | — |
| delete | 18 | — | road_curb | — |
| delete | 21 | — | lane | — |
| delete | 22 | — | road_curb | — |
| delete | 35 | — | road_curb | — |

