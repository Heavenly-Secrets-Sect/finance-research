# Việt Nam, tài chính hành vi và tài chính hộ gia đình

Cập nhật: 2026-12-25. Danh mục có 41 paper đã xuất bản: 10 (2023), 9 (2024), 11 (2025), 11 (2026). Trong đó 27 paper về Việt Nam và 14 paper quốc tế dùng để đối chiếu.

Dữ liệu gốc ở [papers.json](papers.json), khoảng trống ở [gaps.md](gaps.md). Mã trong dấu `...` là `key` của paper.

## Đọc nhanh

1. **Thị trường Việt Nam đang đổi luật chơi.** FTSE thêm Việt Nam theo bốn đợt từ 9/2026. Ngày 28/12/2026, 299 mã HNX sang HOSE và biên độ của chúng giảm từ ±10% xuống ±7%. Đây là cơ hội hiếm để đo tác động nhân quả.
2. **Dự báo giá bằng ML đã nhiều, bằng chứng sinh lời còn yếu.** Các bài đã đọc toàn văn bỏ qua chi phí, T+2 và phiên trần/sàn, hoặc kiểm tra theo cách dễ rò rỉ thời gian.
3. **Nhiều kết quả về Việt Nam trái dấu nhau.** Rõ nhất là herding, và quan hệ giữa thanh khoản với rủi ro sụp giá.
4. **NLP tài chính tiếng Việt đã có benchmark** cho tính toán số, chủ đề tin và Text2SQL. Mảng lời khuyên cho cá nhân còn trống.

## Bối cảnh thể chế

Nguồn và mức độ kiểm chứng của từng chi tiết nằm ở bảng đầu [gaps.md](gaps.md).

| Yếu tố | Hiện trạng | Ý nghĩa với nghiên cứu |
|---|---|---|
| Biên độ giá ngày | HOSE ±7%, HNX ±10%, UPCoM ±15% | Lợi suất bị chặn; phản ứng dồn sang phiên sau |
| Thanh toán | T+2 | Không bán ngay được mã vừa mua |
| Bán khống | Bị cấm theo tài liệu năm 2023 | Khó sửa giá quá cao; chiến lược long-short không thực hiện được |
| Sở hữu nước ngoài | Có giới hạn theo ngành và công ty | Mã hết room không mua thêm được |
| Nhà đầu tư | Cá nhân chiếm khoảng 80–95% giá trị giao dịch, tùy nguồn | Phù hợp để nghiên cứu hành vi |
| Hệ thống | KRX chạy từ 5/5/2025 | Đổi loại lệnh; là điểm gãy trong dữ liệu |
| Nâng hạng | FTSE: hiệu lực từ 21/9/2026, bốn đợt 10/20/35/35% | Cú sốc cầu biết trước |

Ba mốc cần đánh dấu khi chia dữ liệu: **5/5/2025** (KRX), **21/9/2026** (FTSE đợt 1), **28/12/2026** (HNX sang HOSE).

## Các dòng nghiên cứu

### 1. Định giá và vi cấu trúc ở Việt Nam

- `huang-2023-vn4` là điểm xuất phát tốt nhất. Mô hình VN-4 gồm thị trường, quy mô, EP và turnover. Nó giải thích gần hết 21 anomaly, trừ turnover bất thường một tháng và reversal.
- Tác giả cho rằng nhân tố turnover phản ánh đầu cơ và chú ý hơn là phần bù thanh khoản.
- `duong-2026-bank-default` thêm rủi ro vỡ nợ ngân hàng. Nhân tố này có phần bù dương, hợp với nền kinh tế dựa vào tín dụng ngân hàng.
- `dinh-2023-liquidity-crash` và `nguyen-2024-blockholders` trái dấu nhau về thanh khoản và rủi ro sụp giá (xem mục mâu thuẫn).

### 2. Dự báo bằng ML

| Paper | Dữ liệu | Kết quả | Điểm cần thận trọng |
|---|---|---|---|
| `phuoc-2024-lstm` | VN30, VN-Index | Accuracy 93% | Abstract không có baseline ngây thơ |
| `nhon-2025-dea-ml` | 26 mã bất động sản | MAE 0,122 | MAPE 103,19; mẫu nhỏ |
| `nguyen-2025-vn100-dl` | 59 mã VN-100 | Tổng lợi suất 52,459% | Không tính chi phí; loại 41 mã |
| `nguyen-2026-vn100-rf` | VN-100 | RF-MVF tốt nhất | Mới đọc abstract |
| `phong-2026-sentiment-vnindex` | VN-Index và tin | AUC tối đa 0,62 | 10-fold trên chuỗi thời gian |
| `nguyen-2025-tprr-crash` | Tin tài chính, 1/1–7/4/2025 | AUROC 0,781 | Chỉ hơn ba tháng; mới đọc abstract |
| `tran-2026-crash-ml` | 553 công ty | Decision tree tốt ở ngắn hạn | Mới đọc abstract |

Không nên so trực tiếp các con số này. Mục tiêu dự báo, mẫu và cách chia dữ liệu đều khác nhau.

Đối chiếu quốc tế: `hanauer-2023-em-ml` thấy mô hình phi tuyến vượt tuyến tính ở thị trường mới nổi. Bài cũng thấy mô hình học từ thị trường phát triển dự báo gần tốt bằng mô hình riêng. Điều này gợi ý một baseline rẻ: transfer từ dữ liệu quốc tế.

### 3. Hành vi nhà đầu tư

- **Herding**: ba bài 2023 cùng dùng dữ liệu giá nhưng kết luận khác nhau về sàn và trạng thái thị trường.
- **Khảo sát**: `phung-2026-literacy-speculation` thấy người hiểu biết tài chính cao lại đầu cơ ngắn hạn hơn. `nguyen-2025-advice-seeking` thấy người tìm lời khuyên hài lòng hơn với kết quả đầu tư, nhưng đó là tự đánh giá.
- **Thiếu dữ liệu giao dịch cấp tài khoản.** Các bài dùng dữ liệu tài khoản tìm được đều từ trước 2023.
- **Quốc tế**: `chapkovski-2026-gamification` dùng thí nghiệm ngẫu nhiên. Phần lớn chênh lệch giao dịch (70%) là do người dùng tự chọn nền tảng. Vì vậy so sánh người dùng hai app mà không xử lý tự chọn sẽ phóng đại tác động của thiết kế.
- **Mạng xã hội**: `bradley-2024-wsb` thấy khuyến nghị trên WSB mất giá trị dự báo sau GameStop. `cookson-2024-social-signal` thấy sentiment khác nhau giữa các nền tảng. Không nên suy từ một diễn đàn ra cả thị trường.

### 4. Biên độ giá và thanh toán

- `qi-2023-chinext`: biên độ hẹp làm giá phản ánh chậm và biến động lan sang phiên sau; không ủng hộ magnet effect.
- `tang-2023-chinext`: nới biên độ làm tăng thanh khoản và biến động, mạnh hơn ở mã được cá nhân quan tâm.
- `liang-2025-limit-hit`: phiên chạm biên độ dự báo được phần nào, balanced accuracy khoảng 66%.
- `bhanu-2024-t1-india`: rút từ T+2 xuống T+1 làm tăng thanh khoản, nhất là vốn hóa nhỏ.

Chưa có paper Việt Nam tương ứng trong danh mục. Đây là nền cho G6.1.

### 5. Ngân hàng, trái phiếu và distress

- `nam-2026-distress` là mẫu tốt về đánh giá: chia theo thời gian, có calibration, kiểm tra trên 2022–2024. Nhóm 10% rủi ro cao nhất bắt được 48,3% số ca.
- `nghiem-2026-bond-em`: doanh nghiệp làm đẹp lợi nhuận quanh lúc phát hành trái phiếu, và nhà đầu tư đòi coupon cao hơn.
- `nguyen-2024-realestate-bond`: cảm xúc đo bằng Google Trends liên quan tới phát hành trái phiếu bất động sản; mẫu chỉ 54 quý.
- `dong-2026-fintech-stability`: quan hệ chữ U ngược giữa fintech và ổn định ngân hàng. Chỉ số cũng dựa trên Google Trends.

### 6. Tài chính toàn diện và Mobile Money

- `vo-2025-fi-wealth`: tài chính toàn diện đi cùng tài sản hộ cao hơn, mạnh hơn ở hộ do nữ làm chủ.
- `amonhaemanon-2026-th-vn`: ở Việt Nam, người trẻ và phụ nữ dẫn dắt việc dùng mobile money.
- `nguyen-2025-mobile-money`: người đã có tài khoản ở tổ chức tài chính dễ dùng mobile money hơn. Kết quả này nghiêng về bổ sung hơn là thay thế ngân hàng, nhưng chỉ là tương quan.

### 7. NLP tài chính tiếng Việt

| Tài nguyên | Nhiệm vụ | Quy mô | Kết quả tốt nhất |
|---|---|---|---|
| `toan-2025-vinumqa` | Suy luận số | Hơn 4.000 bộ | PA 76,6%; EA 84,0% |
| `nguyen-2026-vifinclass` | Phân loại chủ đề tin | Hơn 30.000 bài | PhoBERT đứng đầu |
| `nguyen-2025-finstat2sql` | Text2SQL theo VAS | Dữ liệu tổng hợp | 61,33% với mô hình 7B |
| `vu-2023-phobert-news` | Cảm xúc tin | Gần 40.000 bài | Accuracy trên 81% |

Ở ViNumQA, hệ thống có đáp số đúng nhất không phải hệ thống có chương trình suy luận đúng nhất. Khi dùng cho tài chính nên báo cáo cả hai.

### 8. Tài chính hộ gia đình và lời khuyên từ AI

- `lusardi-2023-literacy` là tổng quan nền về hiểu biết tài chính.
- `reher-2024-robo`: hạ mức đầu tư tối thiểu giúp tầng lớp trung lưu tham gia robo-advisor, không giúp người nghèo.
- `winder-2025-biased-echoes`: LLM dồn hơn 93% danh mục vào cổ phiếu Mỹ, và sửa prompt chỉ giảm một phần thiên lệch.
- `dehaan-2024-bnpl` và `berg-2025-bnpl-merchant` cho hai mặt của BNPL: người bán tăng doanh số khoảng 20%, còn người mua mới chịu nhiều phí thấu chi và lãi thẻ hơn.
- Hưu trí chưa có paper trong danh mục. Chưa tìm được bản đã xuất bản phù hợp ở lần tra này.

## Đồng thuận

Phần lớn điểm dưới đây dựa trên một đến ba paper trong danh mục, nên coi là xuất phát điểm chứ chưa phải kết luận chắc.

- Quy mô, định giá theo EP và turnover đều quan trọng với lợi suất cổ phiếu Việt Nam.
- Mô hình cây (random forest, boosting) thường là baseline mạnh trong distress và danh mục Việt Nam.
- PhoBERT là baseline hợp lý cho phân loại tin tài chính tiếng Việt.
- Hai bài ChiNext cùng cho thấy biên độ giá ảnh hưởng tới biến động và cách giá phản ánh thông tin, nhưng đo biến động theo hai cách khác nhau.

## Mâu thuẫn

| Câu hỏi | Bên này | Bên kia | Hướng giải |
|---|---|---|---|
| Herding có ở trạng thái nào, sàn nào? | `nguyen-2023-herding-425`: có ở cả lúc tăng và giảm | `phan-2023-herd-three-boards`: không có ở biến động cực đoan; `nguyen-2023-herd-frontier`: HNX không có trong đợt dịch thứ tư | G6.3 |
| Thanh khoản làm tăng hay giảm crash risk? | `nguyen-2024-blockholders`: tăng | `dinh-2023-liquidity-crash`: giảm; `tran-2026-crash-ml`: thanh khoản kém là yếu tố hàng đầu | G6.7 |
| Tin tức có làm giá thay đổi? | `phong-2026-sentiment-vnindex`: giúp dự báo | `vu-2023-phobert-news`: lợi suất trung bình không đổi | G6.6 |
| Hiểu biết tài chính có giúp đầu tư thận trọng? | `nguyen-2025-advice-seeking`: đi cùng hiệu quả tự đánh giá cao | `phung-2026-literacy-speculation`: đi cùng đầu cơ nhiều hơn | Hai thước đo khác nhau; cần dữ liệu giao dịch |

## Dữ liệu dùng được

| Nguồn | Nội dung | Truy cập | Lưu ý |
|---|---|---|---|
| vnstock và thư viện tương tự | OHLCV, chỉ số | Công khai | Chưa kiểm độ đầy đủ, mã hủy niêm yết và điều khoản |
| FiinGroup, Datastream | Giá, báo cáo tài chính, sở hữu | Trả phí | Dùng trong `duong-2026-bank-default`, `huang-2023-vn4` |
| Kaggle của `nhon-2025-dea-ml` | 26 mã bất động sản | Công khai | Mẫu nhỏ, chỉ nên dùng để tái lập |
| ViNumQA | Hỏi đáp số | Theo điều kiện VLSP | Chưa kiểm giấy phép |
| Global Findex | Khảo sát người dùng dịch vụ tài chính | Công khai | Cắt ngang; có Việt Nam 2024 |
| VHLSS | Khảo sát mức sống hộ | Chưa kiểm cách xin | Dùng trong `vo-2025-fi-wealth` |
| FAQ của FTSE Russell | 27 mã và lịch bốn đợt | Công khai | Danh sách có thể đổi ở kỳ sau |

## Xu hướng theo năm

- **2023**: herding và COVID-19, mô hình nhân tố, PhoBERT cho tin tức.
- **2024**: LSTM cho VN30, trái phiếu bất động sản, crash risk. Quốc tế có robo-advisor, BNPL và mạng xã hội.
- **2025**: danh mục bằng deep learning, ViNumQA và Text2SQL. LLM bắt đầu bị kiểm tra như người tư vấn.
- **2026**: đánh giá chặt hơn trong distress (chia theo thời gian, calibration), dữ liệu Findex 2024, nhân tố ngân hàng. Nghiên cứu về nâng hạng mới ở mức luận văn và preprint.

Đây là xu hướng trong danh mục đã chọn, không phải thống kê toàn ngành.

## Thứ tự đọc gợi ý

1. `huang-2023-vn4`: thể chế, dữ liệu và baseline nhân tố.
2. `nguyen-2025-vn100-dl`: ví dụ rõ về các giả định cần sửa.
3. `qi-2023-chinext`: khung giả thuyết về biên độ giá.
4. `nam-2026-distress`: cách chia dữ liệu và báo cáo kết quả.
5. `winder-2025-biased-echoes`: thiết kế kiểm toán lời khuyên của LLM.

## Giới hạn của khảo sát

- 31 trên 41 paper mới đọc ở mức abstract. Với các bài ghi `full-text`, trọng tâm là phần dữ liệu, phương pháp, kết quả chính và hạn chế.
- Một số tạp chí Việt Nam không được chỉ mục tốt nên có thể còn sót.
- Phần kỳ vọng nhà đầu tư, hưu trí và ASEAN còn mỏng.
- `nguyen-2025-finstat2sql` không có DOI. Bằng chứng xuất bản là trang ACL Anthology của kỷ yếu INLG 2025.
