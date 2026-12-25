# Định giá tài sản, dự báo và giao dịch

Chủ đề này xét machine learning (ML) trong định giá tài sản, dự báo lợi nhuận và biến động, tối ưu danh mục, hedging quyền chọn và giao dịch. Danh mục có 43 paper đã qua bình duyệt, từ 2023 đến 2026. Ngày tra cứu: 2026-12-25.

Các chủ đề liền kề nằm ở thư mục khác: LLM và văn bản tài chính (01), tín dụng và gian lận (03), tài chính doanh nghiệp (04), ngân hàng và crypto (05), Việt Nam và hành vi (06).

## Kết luận nhanh

1. ML phi tuyến thường dự báo tốt hơn mô hình tuyến tính trên cross-section cổ phiếu. Phần lợi nhuận còn lại sau chi phí nhỏ hơn nhiều.
2. Baseline mạnh thay đổi kết luận. HAR ước lượng cẩn thận không thua ML. Luật hedging đơn giản vẫn cạnh tranh.
3. Lựa chọn thiết kế nghiên cứu tạo ra sai số có thể lớn hơn standard error thông thường.
4. Dự báo đúng không đồng nghĩa với có lãi. Điều này thấy rõ ở limit order book (LOB) và reinforcement learning (RL).
5. Hướng dễ làm nhất cho học viên là kiểm chứng nghiêm túc mô hình đã có, trên dữ liệu công khai. Xem [gaps.md](gaps.md).

## Cách đọc danh mục

- Tên trong dấu `...` là `key` trong `papers.json`.
- `read_level` là `abstract` nghĩa là chỉ đọc tóm tắt, đôi khi có dò toàn văn theo từ khóa.
- `full-text` nghĩa là đã đọc các phần liên quan của toàn văn. Với bài có bản mở, phần đọc thường là bản arXiv, có thể khác nhẹ bản in.
- Trường `data` ghi "không rõ" khi abstract không nêu.
- Danh mục được chọn theo mức liên quan, không phải systematic review. Số paper theo năm không phản ánh quy mô của lĩnh vực.

## Bối cảnh

Ba vấn đề cũ vẫn chi phối lĩnh vực này.

- **Tín hiệu yếu.** Lợi nhuận tài sản rất nhiễu, nên dễ nhầm may mắn với kỹ năng.
- **Dò quá nhiều.** Hàng trăm factor và hàng nghìn cấu hình mô hình được thử trên cùng một bộ dữ liệu.
- **Chi phí.** Tín hiệu mạnh thường nằm ở cổ phiếu khó giao dịch, hoặc đòi hỏi turnover cao.

Vì vậy câu hỏi chính đã dịch chuyển. Trước đây là "mô hình nào dự báo tốt hơn". Hiện nay là "lợi thế đó có còn sau chi phí, sau baseline mạnh và sau khi đổi thiết kế không".

## Các dòng nghiên cứu

### 1. Factor zoo và khả năng tái lập

`jensen-2023-replication` cho kết quả lạc quan. Đa số factor tái lập được, gom thành 13 nhóm, và hoạt động ngoài mẫu ở 93 quốc gia.

Các bài về non-standard error cho góc nhìn thận trọng hơn:

- `soebhag-2024-sorts`: chỉ đổi cách chọn breakpoint đã nâng Sharpe trung bình từ 0,46 lên 0,63.
- `fieberg-2024-crypto`: thử 20.736 thiết kế trên crypto. Non-standard error lớn hơn cả standard error lẫn mức ở cổ phiếu.
- `lalwani-2025-design`: thử 5.376 danh mục ML. Non-standard error có thể gấp tới 5 lần standard error.

Hai nhóm này không phủ định nhau. Factor có thể có thật, trong khi độ lớn của nó vẫn phụ thuộc nhiều vào thiết kế.

### 2. ML cho định giá tài sản

`chen-2024-deep` đưa điều kiện không arbitrage vào mạng nơ-ron và vượt các baseline ngoài mẫu. `cong-2025-ptree` đạt Sharpe gần bằng mô hình lớn, nhưng thưa và dễ diễn giải hơn.

Kết quả ngoài nước Mỹ khá tích cực. `hanauer-2023-emerging` thấy lợi nhuận ròng còn ý nghĩa ở thị trường mới nổi. `choi-2025-alphago` thấy mô hình riêng từng thị trường tốt hơn mô hình huấn luyện trên Mỹ.

`avramov-2023-restrictions` đưa ra cảnh báo quan trọng. Lợi nhuận của deep learning tập trung ở cổ phiếu khó arbitrage, và giảm khi loại nhóm này.

### 3. Virtue of complexity

`kelly-2024-virtue` lập luận rằng mô hình có số tham số lớn hơn số quan sát vẫn dự báo tốt, nếu được điều chuẩn đúng.

Hai bài năm 2026 phản biện:

- `elmore-2026-complexity`: dự báo của mô hình phức tạp gần như trùng với trung bình trượt 12 tháng, với tương quan 97,5% ở mức phạt lớn.
- `tasitsiomi-2026-effective`: số đặc trưng không đo đúng độ phức tạp. Mô hình tuyến tính có điều chuẩn vẫn cạnh tranh.

`goyal-2024-comprehensive` cho thêm bối cảnh. Nhiều biến dự báo equity premium mất ý nghĩa khi kéo dài mẫu.

### 4. Dự báo biến động

`christensen-2023-volatility` thấy ML vượt họ HAR, nhất là ở kỳ dài. `zhang-2024-commonality` thấy mạng nơ-ron hưởng lợi khi gộp nhiều cổ phiếu.

`chassot-2026-hard` cho kết quả ngược lại trên 1.455 cổ phiếu. HAR với rolling window phù hợp không thua ML. Khác biệt có thể đến từ cách ước lượng baseline, nhưng các bài cũng dùng mẫu khác nhau.

### 5. Foundation model cho chuỗi thời gian

Có hai loại mô hình:

- **Tổng quát**, như Chronos và TimesFM. `laniewski-2025-chronos` thấy Chronos zero-shot ngang phương pháp truyền thống, nhưng giao dịch kém hơn. `suarez-2026-tsfm` thấy không mô hình nào vượt HAR hiệu chỉnh bias trên hai mặt hàng.
- **Chuyên tài chính**, như Kronos (`shi-2026-kronos`) và FinCast (`zhu-2025-fincast`). Cả hai báo cáo kết quả tốt, nhưng do chính tác giả đánh giá. Phần đã đọc không có so sánh với HAR.

Đánh giá độc lập cho kết quả ngược lại. `zhong-2026-kronos-volatility` thử Kronos trên khoảng 5.000 cổ phiếu Trung Quốc: sai số zero-shot gấp 2,4–2,6 lần HAR-RV, và fine-tune còn làm kém hơn.

Mốc cắt dữ liệu huấn luyện là điểm cần kiểm tra trước tiên. Kronos huấn luyện trước đến 6/2024, nên dữ liệu cũ hơn không phải ngoài mẫu.

### 6. Chi phí giao dịch và tối ưu danh mục

Chi phí thay đổi kết luận một cách có hệ thống:

- `chen-2023-zeroing`: anomaly trung bình chỉ còn khoảng 4 bps/tháng, chưa tính price impact.
- `detzel-2023-costs`: xếp hạng mô hình factor đảo lại khi tính chi phí.
- `jensen-2026-implementable`: đưa chi phí vào mục tiêu học tốt hơn hẳn việc bỏ qua khi học.

Decision-focused learning (DFL) là hướng học dự báo theo chất lượng quyết định. `lee-2025-return` giải thích cơ chế của nó. `kim-2025-covariance` giảm được biến động danh mục. `jeon-2026-tangent` nâng Sharpe nhưng drawdown thường lớn hơn. Các bài này chưa xử lý đầy đủ turnover và chi phí.

`li-2026-smart` đi hướng khác. Bài tách danh mục lý tưởng khỏi luật thực thi.

### 7. Quyền chọn và deep hedging

`bali-2023-option` cho thấy ML phi tuyến dự báo được lợi nhuận quyền chọn, và danh mục vẫn có lãi sau chi phí.

Deep hedging học trực tiếp chính sách phòng hộ:

- `mikkila-2023-empirical`: huấn luyện trên dữ liệu thật tốt hơn trên mô phỏng.
- `imaki-2023-notransaction` và `braganca-2026-band`: cho mạng xuất ra dải không giao dịch thì giao dịch hiệu quả hơn.
- `he-2025-adversarial`: chính sách dễ hỏng khi phân phối lệch nhẹ.
- `egebjerg-2026-0dte`: rủi ro giảm ở quyền chọn trong ngày, nhưng PnL trung bình thấp hơn trong cấu hình đã xem.

Điểm yếu chung là baseline. Delta Black-Scholes không tính chi phí, nên là mốc dễ vượt.

### 8. Limit order book

`lucchese-2024-shortterm` thấy khả năng dự báo ngắn hạn xuất hiện rộng khắp. `prata-2024-lobcast` và `briola-2025-deep` cho thấy hai giới hạn. Mô hình giảm mạnh trên dữ liệu mới, và F1 cao không bảo đảm tín hiệu dùng được.

Mô hình sinh LOB đã có thước đo chung là `nagy-2025-lobbench`. `carr-2026-interventional` chỉ ra rằng giống về thống kê chưa đủ. Mô hình có thể không phản ứng với lệnh nhỏ.

### 9. RL giao dịch

`mohl-2025-jaxmarl` tăng tốc môi trường tới 240 lần, nhưng market maker học được vẫn lỗ khoảng 0,2 tick. `guo-2026-training` thấy huấn luyện thêm làm tăng reward mà không tăng hiệu quả ròng.

Hai kết quả này gợi ý rằng sức tính toán không phải nút thắt duy nhất. Đánh giá và thiết kế reward cũng quan trọng.

### 10. Backtest overfitting

`arian-2024-backtest` thấy combinatorial purged cross-validation (CPCV) ít overfit hơn walk-forward trên dữ liệu mô phỏng. `lopezdeprado-2026-dsr` mở rộng deflated Sharpe ratio (DSR), và cho thấy đuôi phân phối ảnh hưởng cả chiều lẫn độ lớn của sai lệch.

## Đồng thuận và mâu thuẫn

**Khá đồng thuận trong danh mục này**

- Hiệu quả gộp cao hơn nhiều so với hiệu quả ròng.
- Thiết kế nghiên cứu là nguồn bất định lớn, cần báo cáo.
- Điểm dự báo tốt không đủ để kết luận về lợi nhuận.

**Còn mâu thuẫn**

| Câu hỏi | Bên ủng hộ | Bên nghi ngờ |
|---|---|---|
| Mô hình rất phức tạp có dự báo thị trường tốt hơn không? | `kelly-2024-virtue` | `elmore-2026-complexity`, `tasitsiomi-2026-effective` |
| ML có vượt HAR khi dự báo biến động không? | `christensen-2023-volatility`, `zhang-2024-commonality` | `chassot-2026-hard` |
| Foundation model có hơn mô hình truyền thống không? | `shi-2026-kronos`, `zhu-2025-fincast` | `zhong-2026-kronos-volatility`, `suarez-2026-tsfm`, `laniewski-2025-chronos` |
| Lợi nhuận ML có còn sau chi phí không? | `hanauer-2023-emerging`, `bali-2023-option` | `avramov-2023-restrictions`, một phần `lalwani-2025-design` |

Các bài trong cùng một hàng thường khác thị trường, giai đoạn và baseline. Vì vậy chưa thể coi đó là phản bác trực tiếp.

## Dữ liệu

| Dữ liệu | Dùng cho | Truy cập |
|---|---|---|
| Factor của Jensen, Kelly và Pedersen (jkpfactors.com) | Factor quốc tế | Trang mở được; chưa thử tải bộ đầy đủ |
| Thư viện Kenneth French | Danh mục ngành, factor | Công khai |
| Biến Goyal-Welch | Equity premium của Mỹ | Công khai theo mô tả; chưa thử tải |
| Nến Binance (data.binance.vision) | Realized volatility của crypto | Công khai; đã kiểm tra một file |
| Tardis.dev, ngày đầu mỗi tháng | Quyền chọn Deribit, LOB crypto | Miễn phí cho các ngày này; đã kiểm tra một file mỗi loại |
| FI-2010 | Benchmark LOB | Công khai theo tài liệu; chưa thử tải |
| LOBSTER | LOB của NASDAQ | Bản đầy đủ trả phí |
| CRSP, CBOE LiveVol | Cổ phiếu Mỹ, quyền chọn SPX | Trả phí hoặc qua trường |

Trọng số của Kronos-small và FinCast có trên Hugging Face. Mới kiểm tra trang thông tin, chưa tải mô hình.

## Xu hướng theo năm

| Năm | Số paper | Điểm nổi bật trong danh mục |
|---|---|---|
| 2023 | 9 | Tái lập factor, chi phí giao dịch, ML cho quyền chọn và biến động |
| 2024 | 9 | Virtue of complexity, non-standard error, benchmark LOB |
| 2025 | 11 | DFL, foundation model tài chính, mô hình sinh LOB, thiết kế nghiên cứu ML |
| 2026 | 14 | Phản biện và đánh giá lại: HAR, độ phức tạp, DSR, hedging, RL |

Trong danh mục này, trọng tâm chuyển từ đề xuất mô hình sang kiểm tra lại mô hình. Nhận xét này phụ thuộc cách chọn paper.

## Gợi ý khi làm thực nghiệm

1. Chọn baseline mạnh trước khi chọn mô hình: HAR, Whalley-Wilmott, ridge, hai bước cộng no-trade band.
2. Báo cáo cả kết quả gộp và ròng, ở nhiều mức chi phí.
3. Chạy nhiều seed và báo cáo khoảng tin cậy.
4. Ghi lại số cấu hình đã thử để tính DSR.
5. Với foundation model, chỉ kiểm tra sau mốc cắt dữ liệu huấn luyện.

## Giới hạn của bản tổng quan

- Phần lớn paper chỉ đọc ở mức abstract. Chi tiết về mẫu và baseline cần xem lại trong toàn văn trước khi trích dẫn.
- Hai paper ICML không có DOI. Bằng chứng xuất bản là trang chính thức của PMLR (tập 267 và 306).
