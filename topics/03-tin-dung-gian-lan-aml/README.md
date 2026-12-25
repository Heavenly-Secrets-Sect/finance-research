# 03. Tín dụng, gian lận và chống rửa tiền

Phạm vi: chấm điểm tín dụng và dự báo vỡ nợ bằng ML, dữ liệu thay thế, fairness, explainability, reject inference, calibration, drift, gian lận giao dịch, GNN, AML, dữ liệu tổng hợp, federated learning và tabular foundation model (TFM).

Ngày khảo sát: 2026-12-25. Danh mục có 41 paper đã xuất bản ở tạp chí hoặc hội nghị có bình duyệt, xem `papers.json`. Khoảng trống nghiên cứu ở `gaps.md`.

## Đọc nhanh

1. **Cách đánh giá quan trọng ngang mô hình.** Nhiều paper 2025–2026 cho thấy cách chia dữ liệu, cách lấy nhãn và metric có thể đổi kết luận.
2. **GNN chưa thắng rõ.** Tree ensemble cộng gộp láng giềng vẫn là baseline bắt buộc (`tang-2023-gadbench`).
3. **Reject inference không phải phép màu.** Lợi ích khiêm tốn, và metric thường dùng có thể đánh lừa người cho vay (`kozodoi-2025-sampling-bias`, `scarone-2026-illusion`).
4. **TFM mạnh ở dữ liệu nhỏ và vừa,** nhưng chưa có bằng chứng đã xuất bản rằng mức xác suất vỡ nợ (PD) của chúng đáng tin theo thời gian.
5. **AML phụ thuộc dữ liệu tổng hợp.** Số bộ sinh tăng nhanh, còn kiểm chứng giữa các bộ sinh thì chưa thấy trong phạm vi đã tra.

## Bối cảnh

Ba bài toán trong chủ đề có chung cấu trúc:

| Đặc điểm | Tín dụng | Gian lận | AML |
|---|---|---|---|
| Nhãn dương | vỡ nợ | giao dịch gian lận | giao dịch hoặc tài khoản rửa tiền |
| Nhãn đến khi nào | sau thời gian đáo hạn | sau khi khách báo hoặc điều tra | sau khi điều tra |
| Ai có nhãn | người được duyệt | giao dịch không bị chặn, đã báo cáo | phần lớn là ca được điều tra |
| Hậu quả của sai số | mất vốn, từ chối nhầm | mất tiền, chặn nhầm | bỏ lọt, quá tải điều tra |
| Yêu cầu giải thích | cao | trung bình | cao |

Hai hệ quả:

- **Selective labels**: mô hình quyết định ai có nhãn, rồi học lại từ chính nhãn đó.
- **Label delay**: dữ liệu mới nhất luôn thiếu nhãn. Chia train/test theo ngày mà không chừa khoảng chờ nhãn là chưa đủ thực tế.

## Các dòng nghiên cứu

### 1. TFM và drift

TFM như TabPFN không huấn luyện lại cho từng bộ dữ liệu. Mô hình nhận tập train làm context rồi dự đoán.

- `helli-2024-drift-tabpfn` đưa drift vào prior. Trên 18 bộ dữ liệu, ROC-AUC tăng từ 0.786 lên 0.832 so với baseline mạnh nhất, calibration cũng tốt hơn.
- `lourenco-2026-stream-tabpfn` dùng bộ nhớ trượt làm context và vượt các ensemble cây cho luồng dữ liệu.
- `purucker-2026-beyondarena` so 11 mô hình trên 142 bộ. TFM mạnh tới khoảng 100 nghìn dòng; mô hình truyền thống vẫn thắng ở dữ liệu lớn hoặc theo nhóm. Bài này chấm phân loại nhị phân bằng ROC AUC, nên không cho biết PD đúng mức hay không.
- `peng-2026-drift-survival` xét drift trên khoản vay Freddie Mac và có báo cáo calibration, nhưng drift là mô phỏng.
- `gardner-2023-tableshift` cho thấy khoảng hụt do shift gắn chặt với thay đổi phân phối nhãn. Trong tín dụng, đó là thay đổi tỷ lệ vỡ nợ.

### 2. Reject inference và selective labels

- `kozodoi-2025-sampling-bias` có mẫu duyệt ngẫu nhiên thật, điều rất hiếm. Kết luận: suy nhãn cho hồ sơ bị từ chối giúp ít; sửa khâu đánh giá có ích hơn, lợi nhuận tăng khoảng 8%.
- `scarone-2026-illusion` mô phỏng vòng lặp huấn luyện lại. Accuracy tăng còn recall sụp. Duyệt thử 2–5% hồ sơ bị từ chối đủ để chẩn đoán.
- `valdrighi-2026-longterm-fairness` và `valdrighi-2026-performative` cho nền lý thuyết: học chỉ từ người được duyệt không bảo đảm fairness, cũng không bảo đảm hội tụ.
- `valdrighi-2025-best-practices` là tutorial tốt để nhập môn.

### 3. Fairness và less discriminatory alternative (LDA)

LDA là mô hình đạt cùng mục tiêu kinh doanh nhưng ít gây chênh lệch hơn. Khái niệm này đến từ luật Mỹ.

- `hurlin-2026-fairness-scoring` đưa ra kiểm định thống kê và cách tìm biến gây mất công bằng.
- `gillis-2024-lda` tìm hoặc bác bỏ sự tồn tại của LDA trong lớp mô hình tuyến tính.
- `laufer-2025-lda` chỉ ra định nghĩa LDA không thể thuần định lượng.
- `hays-2026-lda-stopping` cho biết khi nào có thể dừng tìm.
- `black-2026-fair-lending-practice` phỏng vấn 35 người và thấy cách làm giữa các tổ chức rất khác nhau.
- `kim-2026-intersectional` cho thấy công bằng ở mức tổng thể có thể che bất công ở nhóm giao thoa.

### 4. Explainability và dữ liệu thay thế

- `chen-2023-imbalance-xai`: SHAP và LIME kém ổn định hơn khi lớp vỡ nợ hiếm hơn.
- `ballegeer-2025-idcs-stability`: mô hình tối ưu chi phí theo từng hồ sơ làm giải thích bất ổn thêm.
- `chioda-2026-no-credit-history`: dữ liệu giao dịch từ ứng dụng giao hàng ở Mexico dự báo tốt cho người chưa có lịch sử tín dụng.

### 5. Gian lận giao dịch

- `xiang-2023-gtan` dùng đồ thị theo thời gian và học bán giám sát.
- `yang-2025-flag` thêm LLM để xử lý văn bản, đã triển khai ở Alipay.
- `lebichot-2024-forgetting` đo việc quên khi học liên tục trên hơn 50 triệu giao dịch có phản hồi trễ.
- `alves-2025-openl2d` nghiên cứu chuyển ca khó cho chuyên gia có năng lực giới hạn.
- `kamalaruban-2024-fraud-fairness` kiểm toán bias; bỏ biến giới tính không giải quyết được vấn đề.
- `lunghi-2026-fraud-rla` cho thấy kẻ tấn công có thể học cách né hệ thống.
- `elbadraoui-2026-leakage-controlled` nhắc rằng PaySim có đặc trưng nhân tạo chi phối thứ hạng.

### 6. AML

- Nền tảng: `jensen-2023-aml-review` (tổng quan) và `altman-2023-amlworld` (dữ liệu).
- Mô hình đồ thị: `egressy-2024-multignn`, `li-2023-diga`, `rico-2026-taml`.
- Dữ liệu ngân hàng thật: `johannessen-2025-hmpnn` (DNB) và `tian-2025-collaborative-aml` (Alipay-ECB). Cả hai không công khai.
- Benchmark mới: `chen-2026-transxion` khó hơn rõ so với các bộ phổ biến.
- Vận hành: `hong-2026-doit` cho thấy GNN xếp hạng giao dịch tốt hơn nhưng có thể làm hỏng hàng đợi rà soát tài khoản.
- Học liên tục và federated: `deprez-2025-continual-aml`, `bashir-2026-fc2l`.
- Fairness: `multerer-2026-aml-fairness`. Đây là paper duy nhất trong danh mục đo fairness của mô hình AML.

### 7. Dữ liệu tổng hợp

- `sattarov-2023-findiff` và `roy-2024-frauddiffuse` dùng diffusion. Cả hai báo cáo kết quả tốt, nhưng abstract không nói tới đánh giá theo thời gian.

## Điểm đồng thuận

- Chỉ nhìn accuracy hoặc ROC-AUC là không đủ (`scarone-2026-illusion`, `hong-2026-doit`, `elbadraoui-2026-leakage-controlled`).
- Bỏ thuộc tính nhạy cảm không làm mô hình công bằng (`kamalaruban-2024-fraud-fairness`).
- Lớp dương càng hiếm thì giải thích càng kém ổn định (`chen-2023-imbalance-xai`, `ballegeer-2025-idcs-stability`).
- Nhãn AML thật thiếu và không đầy đủ, nên cộng đồng dựa vào dữ liệu tổng hợp (`jensen-2023-aml-review`, `altman-2023-amlworld`).

## Điểm mâu thuẫn

| Câu hỏi | Bên này | Bên kia | Nhận xét |
|---|---|---|---|
| GNN có hơn cây không? | `egressy-2024-multignn`, `xiang-2023-gtan`: ngang hoặc hơn | `tang-2023-gadbench`: tree ensemble với đặc trưng láng giềng có thể hơn | Khác dữ liệu và khác thông tin được dùng |
| Reject inference có đáng làm? | `kozodoi-2025-sampling-bias`: có lợi, khiêm tốn | `scarone-2026-illusion`: không cách nào loại hết bias trong vòng lặp | Khác thiết kế: một bên có mẫu ngẫu nhiên thật, một bên là mô phỏng |
| TFM có hợp dữ liệu không dừng? | `helli-2024-drift-tabpfn`, `lourenco-2026-stream-tabpfn`: có | `purucker-2026-beyondarena`: kém mô hình truyền thống ở dữ liệu lớn | Kích thước dữ liệu là yếu tố gây nhiễu chính |
| Dữ liệu AML tổng hợp có đủ khó? | `altman-2023-amlworld`: đã hiệu chỉnh sát giao dịch thật | `chen-2026-transxion`: mẫu cài sẵn khiến kết quả lạc quan | Dẫn tới gap G3.2 |

## Dataset

"Công khai" nghĩa là nguồn đã đọc nói dữ liệu tải được. Hãy đọc giấy phép trước khi dùng.

| Dataset | Bài toán | Truy cập | Lưu ý |
|---|---|---|---|
| LendingClub | vỡ nợ P2P | công khai | chỉ có hồ sơ được duyệt; phải bỏ cột phát sinh sau giải ngân |
| Taiwan Default, PPDai | vỡ nợ | công khai | dùng trong `scarone-2026-illusion` |
| Home Credit | vỡ nợ | Kaggle | luật cuộc thi có thể hạn chế cách dùng |
| Freddie Mac loan-level | thế chấp | cần kiểm điều khoản | có ngày giải ngân, hợp với đánh giá theo vintage |
| HMDA | quyết định cho vay thế chấp | công khai (Mỹ) | nhãn là kết quả hồ sơ, không phải vỡ nợ |
| IEEE-CIS | gian lận | Kaggle | đặc trưng ẩn danh, khó diễn giải |
| Bank Account Fraud (BAF) | gian lận mở tài khoản | Kaggle | tổng hợp, có biến nhân khẩu |
| PaySim, Sparkov | gian lận | công khai | tổng hợp; PaySim có đặc trưng nhân tạo |
| AMLWorld (IBM AML) | AML | công khai | tổng hợp; xem cảnh báo ở G3.2 |
| SAML-D | AML | Kaggle | tổng hợp, khoảng 9.5 triệu giao dịch |
| TransXion | AML | GitHub | tổng hợp, có hồ sơ thực thể |
| Elliptic, Elliptic++ | Bitcoin bất hợp pháp | công khai | dữ liệu thật, nhưng là crypto, không phải ngân hàng |

## Xu hướng theo năm

- **2023**: đặt nền. Có AMLWorld, GADBench, TableShift, các mô hình diffusion đầu tiên.
- **2024**: fair lending được đưa vào thuật toán; bắt đầu kiểm toán bias trong gian lận.
- **2025**: chuyển từ "mô hình nào tốt hơn" sang "đánh giá có đúng không": sampling bias, độ ổn định của giải thích, benchmark có con người.
- **2026**: TFM được thử ngoài thiết lập IID; selective labels có lý thuyết mạnh hơn; benchmark AML khó hơn; AML được nhìn từ góc vận hành.

Đây là nhận xét trên danh mục đã chọn, không phải thống kê toàn ngành.

## Gợi ý đọc

1. `scarone-2026-illusion`: dễ đọc, dữ liệu công khai.
2. `kozodoi-2025-sampling-bias`: chuẩn mực về đánh giá.
3. `purucker-2026-beyondarena`: khung thực nghiệm TFM.
4. `tang-2023-gadbench` rồi `egressy-2024-multignn`: hai góc nhìn về GNN.
5. `chen-2026-transxion` và `hong-2026-doit`: AML hiện nay.

## Giới hạn của khảo sát

- `read_level: full-text` nghĩa là đã đọc các phần chính (phương pháp, thực nghiệm, hạn chế) trên bản mở, thường là bản arXiv. Bản xuất bản có thể khác nhỏ. Không phải mọi phụ lục đều đã đọc.
- Phần lớn paper còn lại mới đọc abstract. Cột `limitation` khi đó ghi rõ "abstract không đề cập", không phải "paper không làm".
- Năm paper không có DOI; việc xuất bản được kiểm qua trang PMLR hoặc trang poster chính thức của ICLR/NeurIPS.
- `hurlin-2026-fairness-scoring` lên online 11/2024 và vào số 01/2026; danh mục ghi năm theo số.
- Federated learning cho chấm điểm tín dụng và dữ liệu thay thế được phủ mỏng, do ít paper tìm được ở venue tốt.
