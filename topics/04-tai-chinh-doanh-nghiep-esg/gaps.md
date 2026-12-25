# Khoảng trống nghiên cứu: tài chính doanh nghiệp và ESG

Mọi truy vấn được chạy ngày 2026-12-25. Gap được xếp theo mức ưu tiên cho nhóm sinh viên cao học CS dùng dữ liệu công khai và GPU Colab/Kaggle.

"Chưa tìm thấy" chỉ có nghĩa là chưa thấy trong các truy vấn đã ghi. Cần tra lại Google Scholar và SSRN trước khi viết đề cương.

| Mã | Gap | Loại | Dữ liệu | Độ tin cậy |
|---|---|---|---|---|
| G4.1 | LLM phát hiện gian lận hay chỉ nhớ vụ án đã nổi tiếng | chưa thực nghiệm | Công khai | Trung bình–cao |
| G4.2 | Phần bù carbon khi dùng số phát thải công bố lần đầu | chưa thực nghiệm | Phần lớn công khai | Trung bình–cao |
| G4.3 | Bộ phát hiện greenwashing có khớp vi phạm thật không | chưa thực nghiệm | Công khai | Trung bình |
| G4.4 | Bất đồng định giá cùng khoản vay có báo trước vỡ nợ không | chưa thực nghiệm | Công khai | Trung bình |
| G4.5 | Các thước đo AI washing có đo cùng một thứ không | chưa nghiên cứu | Một phần trả phí | Trung bình |
| G4.6 | Doanh nghiệp có viết lại báo cáo để hợp với LLM không | chưa thực nghiệm | Công khai | Trung bình |
| G4.7 | Im lặng về thiên nhiên: không trọng yếu hay bỏ sót | chưa thực nghiệm | Công khai | Trung bình–thấp |
| G4.8 | Phân rã bất đồng giữa các LLM chấm ESG | chưa nghiên cứu | Một phần trả phí | Trung bình–thấp |

## G4.1. LLM phát hiện gian lận, hay chỉ nhớ vụ án đã nổi tiếng?

- **Khoảng trống**: chưa thấy đánh giá LLM trên gian lận 10-K của Mỹ kiểm soát đồng thời ba yếu tố: nhãn chỉ dùng khi đã công khai, trí nhớ của mô hình về vụ án, và nhãn âm có lẫn gian lận chưa phát hiện.
- **Loại**: chưa thực nghiệm.
- **Bằng chứng**:
  - `amin-2025-fraud` đã tách train và test ba năm để tránh độ trễ phát hiện. Bài này chưa xử lý positive-unlabeled và chưa kiểm trí nhớ. ModernBERT được huấn luyện sau khi các vụ này đã công khai.
  - `sugiura-2026-edinet` kiểm nhiễm dữ liệu cho báo cáo Nhật bằng đoán tên công ty và hiệu năng theo năm. Tác giả viết rằng không thể khẳng định bộ dữ liệu hoàn toàn sạch.
  - `dyck-2023-pervasive` ước tính chỉ một phần ba gian lận bị phát hiện.
  - `cai-2026-fraudreview` cho thấy các vấn đề này được thừa nhận nhưng ít được sửa.
  - Truy vấn: "financial statement fraud detection large language model MD&A leakage look-ahead bias AAER benchmark 2025 2026"; "accounting fraud prediction LLM memorization training data contamination anonymize firm names restatement detection lag 2026"; "real-time fraud prediction label availability detection lag serial fraud … LLM text embeddings out-of-time evaluation 2025"; "AuditFraudBench … temporal split memorization entity masking".
- **Công trình gần nhất**:
  - AuditFraudBench (preprint, arXiv 2606.08345) dùng AAER và 10-K của 84 công ty. Mọi mẫu ở Task 1 và Task 2 đều là dương tính, nên benchmark không đo được báo động giả.
  - Gao, Jiang và Yan (preprint, arXiv 2512.23847) có phép thử nhìn trước tương lai, áp dụng cho lợi suất và chi đầu tư, chưa áp dụng cho gian lận.
  - Lopez-Lira và cộng sự (preprint, arXiv 2504.14765) cho thấy che tên công ty không đủ để chặn trí nhớ.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: năng lực của LLM còn lại bao nhiêu sau khi loại phần nhờ trí nhớ?
  - *Dữ liệu*: bộ Zenodo của Amin và Aßenmacher, 10-K trên EDGAR, ngày công bố AAER. Tất cả công khai.
  - *Thiết kế*: (a) hỏi thẳng mô hình về vụ án để chấm điểm trí nhớ; (b) so văn bản gốc, bản che tên và bản diễn đạt lại; (c) tách vụ có AAER trước và sau mốc cắt tri thức của mô hình; (d) chỉ dùng nhãn đã công khai tại thời điểm dự báo.
  - *Baseline*: logistic regression và Random Forest trên dữ liệu bảng, TF-IDF, ModernBERT.
  - *Metric*: PR-AUC, precision trong top 1%, khoảng tin cậy bootstrap theo công ty; kèm phân tích độ nhạy với tỷ lệ gian lận ẩn.
  - *Bác bỏ*: nếu hiệu năng không khác giữa nhóm trí nhớ cao và thấp, và không giảm sau mốc cắt, giả thuyết "LLM nhờ trí nhớ" bị bác.
- **Khả thi**: cao. Mô hình mở 7–14B lượng tử hóa chạy được trên Colab/Kaggle nếu lấy mẫu nhóm âm. Rủi ro chính là ít vụ: tập test văn bản của Amin và Aßenmacher chỉ có 64 vụ, nhóm sau mốc cắt còn ít hơn. Nên gộp nhiều năm và báo cáo độ rộng khoảng tin cậy.
- **Độ tin cậy của gap**: trung bình–cao. Bốn truy vấn không thấy công trình trùng, nhưng hướng này đang đông và một preprint mới có thể lấp nhanh.

## G4.2. Phần bù carbon khi dùng đúng số phát thải mà nhà đầu tư thấy lúc đó

- **Khoảng trống**: chưa thấy kiểm định phần bù carbon so sánh *số công bố lần đầu* với *số đã sửa*, trên bộ dữ liệu mở có ngày công bố và trang bằng chứng.
- **Loại**: chưa thực nghiệm; nằm trong một vùng kết quả mâu thuẫn.
- **Bằng chứng**:
  - `bolton-2023-global`, `aswani-2023-carbon` và `zhang-2024-carbon` cho kết luận khác nhau vì lựa chọn dữ liệu.
  - `cohen-2026-revisions` cho thấy sửa số là phổ biến và lệch về phía khai thấp.
  - `zheng-2026-scope3trace` có cờ `restated`, nhưng chỉ 36 cặp doanh nghiệp-năm và không nối với thị trường.
  - Truy vấn: "carbon premium replication … 2025 2026"; "corporate emissions restatements vintage revised GHG disclosures … dataset"; "LLM extract GHG emissions multiple report years detect restatements"; "point-in-time carbon emissions dataset publication lag … 2026"; "emissions restatement carbon premium stock returns originally reported vs restated".
- **Công trình gần nhất**:
  - Aobdia và cộng sự (working paper, CFR 25-11) nghiên cứu động cơ sửa số Scope 1 quanh yêu cầu của SEC năm 2021, dùng dữ liệu CDP. Abstract không nói tới phần bù carbon.
  - Crosignani, Osambela và Pritsker (working paper, NY Fed SR 1161) lý giải mâu thuẫn bằng sai số đo và nhóm "super emitter", không bằng phiên bản dữ liệu.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: hệ số phần bù carbon đổi bao nhiêu khi chỉ thay phiên bản số liệu?
  - *Dữ liệu*: báo cáo bền vững của doanh nghiệp S&P 500, bộ gold của Beck et al. và Scope3Trace để kiểm trích xuất, GHGRP của EPA để đối chiếu. Giá cổ phiếu miễn phí đủ cho bản thử; bản để công bố nên dùng CRSP (trả phí).
  - *Baseline*: hồi quy theo mức, tăng trưởng và cường độ phát thải; có và không có độ trễ công bố như Zhang.
  - *Metric*: F1 trích xuất có kiểm trang; chênh lệch hệ số giữa hai phiên bản, sai số chuẩn cụm hai chiều.
  - *Bác bỏ*: nếu khoảng tin cậy của chênh lệch hệ số nằm trọn trong biên không đáng kể đã đặt trước, việc sửa số không giải thích được mâu thuẫn.
- **Khả thi**: trung bình–cao. Phần khó là thu thập báo cáo cũ đã bị thay trên web; có thể cần Wayback Machine. Mẫu vài trăm doanh nghiệp có thể không đủ lực thống kê để kết luận về lợi suất. Bộ dữ liệu nhiều phiên bản tự nó đã là một đóng góp.
- **Độ tin cậy của gap**: trung bình–cao cho phần nối phiên bản với phần bù. Phần "trích phát thải bằng LLM" thì đã có người làm, không nên coi là mới.

## G4.3. Bộ phát hiện greenwashing có khớp với vi phạm được xác minh không?

- **Khoảng trống**: chưa thấy benchmark tiếng Anh ghép *từng tuyên bố* môi trường của doanh nghiệp với hồ sơ thực thi *theo cơ sở* của EPA, rồi dùng nó để so các bộ phát hiện hiện có.
- **Loại**: chưa thực nghiệm. Khảo sát của Calamai và cộng sự (preprint, arXiv 2502.07541) đã đề xuất dùng hồ sơ quản lý làm nguồn nhãn.
- **Bằng chứng**:
  - Cùng khảo sát này nói chưa có bộ dữ liệu ca greenwashing đã xác minh.
  - `bingler-2024-cheap`, `schimanski-2023-netzero` và `chuang-2025-judging` đo đại lượng thay thế như mức cụ thể hoặc có mục tiêu hay không.
  - `gorovaia-2024-csr` dùng hồ sơ vi phạm, nhưng chỉ so văn bản giữa hai nhóm doanh nghiệp.
  - Truy vấn: "LLM greenwashing detection … verified emissions violations 2026"; "LLM verify corporate environmental claims against EPA enforcement ECHO toxic release inventory facility-level"; "greenwashing detection models validity benchmark ground truth labels 2025 2026".
- **Công trình gần nhất**:
  - DeepGreen (preprint, arXiv 2504.07733) nối tín hiệu greenwashing với xử phạt môi trường ở Trung Quốc, mức doanh nghiệp.
  - "Strategic Environmental Deception" (working paper, 2026) nối ngôn ngữ earnings call với phát thải TRI, dùng LLM để kiểm chứng phụ.
  - EmeraldMind (preprint, arXiv 2512.11506) có 620 tuyên bố nhưng là bán tổng hợp.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: điểm greenwashing của các công cụ hiện có dự báo vi phạm tốt hơn quy mô và ngành không?
  - *Dữ liệu*: báo cáo bền vững và 10-K; ECHO, TRI, GHGRP. Tất cả công khai. Liên kết cơ sở với công ty mẹ phải tự làm.
  - *Baseline*: quy mô và ngành; từ điển; ClimateBERT CTI; LLM zero-shot; LLM có truy xuất hồ sơ EPA.
  - *Metric*: PR-AUC dự báo vi phạm năm sau; độ đồng thuận của người gán nhãn trên từng cặp tuyên bố–hồ sơ.
  - *Bác bỏ*: nếu không công cụ nào hơn baseline quy mô và ngành, các điểm này không có giá trị dự báo trong bối cảnh Mỹ.
- **Khả thi**: trung bình. GPU không phải trở ngại; ghép thực thể và gán nhãn mới tốn công. Vi phạm không đồng nghĩa với greenwashing, nên nhãn phải là "tuyên bố mâu thuẫn với hồ sơ", tránh kết tội doanh nghiệp.
- **Độ tin cậy của gap**: trung bình. Các mảnh rời đã có; phần còn thiếu là mức tuyên bố, mức cơ sở và so sánh công cụ.

## G4.4. Bất đồng định giá cùng một khoản vay có báo trước vỡ nợ không?

- **Khoảng trống**: chưa thấy nghiên cứu học thuật kiểm định ngoài mẫu việc *độ phân tán định giá* của cùng khoản vay giữa các BDC có thêm thông tin dự báo non-accrual, so với chính mức giá đó và cờ PIK.
- **Loại**: chưa thực nghiệm.
- **Bằng chứng**:
  - `haque-2026-pe` và `jang-2026-direct` nghiên cứu giám sát và điều khoản, không nghiên cứu định giá của quỹ.
  - Truy vấn: "business development companies schedule of investments LLM extraction … valuation dispersion PIK 2026"; "predict default nonaccrual BDC loans payment-in-kind XBRL … machine learning"; "same loan different marks across BDCs dispersion predicts non-accrual"; "text entity resolution private credit borrowers BDC filings dataset open source".
- **Công trình gần nhất**:
  - Anadu và Wasner (working paper, Boston Fed SRA 26-03) so cùng khoản vay giữa các BDC, nhưng hỏi về đòn bẩy và dòng tiền.
  - Fillat, Shen và Wang (báo cáo chính sách, Boston Fed CPP 26-6) dùng khoảng 890.000 quan sát để dự báo lợi suất cổ phiếu BDC, không phải vỡ nợ từng khoản vay.
  - Octus (báo cáo ngành) có bài với tiêu đề nói một phần năm khoản vay bị định giá dưới 90 rơi vào non-accrual trong 15 tháng. Chỉ đọc được tiêu đề và đoạn trích. Vì vậy *mức giá* phải là baseline, không phải phát hiện mới.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: độ phân tán giá có cải thiện dự báo non-accrual trong 4 quý tới không?
  - *Dữ liệu*: SEC BDC Data Sets và 10-K/10-Q, công khai; nên bắt đầu từ 2022 khi báo cáo nhất quán hơn.
  - *Baseline*: mức giá thấp nhất và trung bình, cờ PIK, spread, ngành; logistic và gradient boosting.
  - *Metric*: PR-AUC và Brier score theo thời gian; F1 của bước ghép tên người vay.
  - *Bác bỏ*: nếu thêm độ phân tán không cải thiện PR-AUC ngoài mẫu so với mô hình có mức giá và PIK, giả thuyết bị bác.
- **Khả thi**: cao về dữ liệu và tính toán. Khó nhất là ghép tên người vay và loại khoản vay. Chỉ dùng được cho khoản vay có từ hai BDC nắm giữ, nên mẫu bị chọn lọc.
- **Độ tin cậy của gap**: trung bình. Chủ đề rất nóng năm 2026 và khu vực tư nhân có thể đã làm mà không công bố.

## G4.5. Các thước đo AI washing có đo cùng một thứ không?

- **Khoảng trống**: chưa thấy so sánh trực tiếp các thước đo "nói về AI" và "làm AI" trên cùng mẫu doanh nghiệp, kèm kiểm tra kết luận có đổi khi đổi thước đo không.
- **Loại**: chưa nghiên cứu.
- **Bằng chứng**:
  - `babina-2024-ai` đo nhân sự AI đã có; `eisfeldt-2026-genai` đo mức tiếp xúc của công việc. Đây là hai khái niệm khác nhau.
  - Truy vấn: "AI washing firms disclosure 10-K text versus actual AI investment … 2025 2026"; "AI washing measure firms AI talk vs AI hiring patents stock returns"; "comparison of AI washing measures construct validity correlation between measures".
- **Công trình gần nhất**:
  - Li (working paper, 2025) dùng earnings call và hồ sơ nhân viên của doanh nghiệp Mỹ 2016–2024.
  - Wen và Guo (preprint, arXiv 2604.16367) dùng mô hình đa phương thức ở Trung Quốc.
  - Mỗi bài tự kiểm chứng thước đo của mình; chưa thấy bài nào đối chiếu chéo.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: các thước đo có xếp hạng doanh nghiệp giống nhau và cho cùng dấu khi dự báo kết quả sau này không?
  - *Dữ liệu*: 10-K và 8-K (EDGAR), bằng sáng chế (USPTO/PatentsView), R&D từ XBRL: công khai. Hồ sơ nhân sự và bản ghi earnings call đầy đủ thường trả phí.
  - *Baseline*: đếm từ khóa; LLM phân loại kế hoạch so với đã làm; tỷ lệ bằng sáng chế AI.
  - *Metric*: tương quan hạng, ma trận multitrait-multimethod, tỷ lệ cấu hình đổi dấu trong multiverse analysis.
  - *Bác bỏ*: nếu tương quan hạng cao và dấu ổn định ở hầu hết cấu hình, lo ngại về tính hợp lệ bị bác.
- **Khả thi**: trung bình. Bản chỉ dùng dữ liệu công khai làm được, nhưng "làm AI" đo bằng bằng sáng chế sẽ bỏ sót doanh nghiệp mua AI từ bên ngoài.
- **Độ tin cậy của gap**: trung bình. Riêng câu "AI washing có tồn tại không" đã có nhiều người làm.

## G4.6. Doanh nghiệp có viết lại báo cáo để hợp với người đọc là LLM không?

- **Khoảng trống**: chưa thấy kiểm định nhân quả ở quy mô lớn, sau khi ChatGPT ra mắt, về việc doanh nghiệp có nhiều máy đọc sửa văn bản theo hướng *LLM chấm tốt hơn* trong khi từ điển và số kế toán không đổi.
- **Loại**: chưa thực nghiệm.
- **Bằng chứng**:
  - `cao-2023-machine` đã chứng minh cơ chế với từ điển Loughran-McDonald và BERT.
  - `chuang-2025-judging` cho thấy LLM có thể tô xanh văn bản để tác động tới điểm, nhưng là mô phỏng.
  - Truy vấn: "firms adapt disclosures to large language model readers after ChatGPT 10-K machine readership"; "adversarial paraphrase corporate disclosure LLM analyst sentiment manipulation"; "strategic disclosure LLM readers managers write for AI investors"; "10-K MD&A tone shift after ChatGPT difference-in-differences machine downloads".
- **Công trình gần nhất**:
  - Khung AI-MEX (working paper, 2025, đọc qua đoạn trích bài blog của Columbia Law School) chấm mức MD&A hướng tới thuật toán. Chưa xác minh được mẫu và thiết kế, nên cần đọc bản gốc trước khi chọn đề tài này.
  - Plate, Voshaar và Zimmermann (working paper, SSRN 5068116) theo đoạn trích tìm kiếm thấy dùng AI tạo sinh không làm đổi giọng điệu MD&A. Đây là phản chứng một phần cho giả thuyết.
  - Turetken và Leippold (Journal of Banking & Finance, 2026) tấn công FinBERT và FinGPT bằng diễn đạt lại, không quan sát doanh nghiệp.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: khoảng cách giữa điểm LLM và điểm từ điển có tăng nhiều hơn ở doanh nghiệp có nhiều máy đọc sau tháng 11/2022 không?
  - *Dữ liệu*: 10-K và EDGAR Log File, công khai. Log có 05/2020–06/2025, đủ trước và sau mốc.
  - *Baseline*: thước đo Loughran-McDonald, FinBERT, độ dài và độ dễ đọc.
  - *Metric*: hệ số difference-in-differences, kiểm xu hướng trước mốc, placebo ở mục pháp lý ít linh hoạt.
  - *Bác bỏ*: hệ số không khác 0 và khoảng tin cậy loại được mức thay đổi có ý nghĩa kinh tế.
- **Khả thi**: trung bình–cao. Phải dùng nhiều LLM mở có phiên bản cố định. Cần tách "viết *cho* LLM" khỏi "viết *bằng* LLM", đây là khó khăn nhận dạng lớn nhất.
- **Độ tin cậy của gap**: trung bình, do AI-MEX đã ở rất gần.

## G4.7. Im lặng về thiên nhiên: không trọng yếu hay bỏ sót?

- **Khoảng trống**: chưa thấy thước đo mức đoạn văn trong 10-K phân biệt ba trường hợp ở doanh nghiệp phụ thuộc cao vào thiên nhiên: nói cụ thể, nói chung chung, và nói về rủi ro mà không dùng từ "đa dạng sinh học" (ví dụ nguồn nước, thụ phấn).
- **Loại**: chưa thực nghiệm.
- **Bằng chứng**:
  - `garel-2025-nature` thấy tương quan dưới 0,05 giữa mức phụ thuộc và lượng nhắc, nhưng dùng từ điển đa dạng sinh học. Tương quan thấp có thể do doanh nghiệp im lặng hoặc do từ điển bỏ sót.
  - `giglio-2025-biodiversity` cũng dựa vào từ khóa trong 10-K.
  - Truy vấn: "biodiversity risk disclosure text measure 10-K LLM TNFD firms validation 2026"; "nature dependence versus biodiversity disclosure gap ENCORE firms 10-K LLM classification silence omission".
- **Công trình gần nhất**: Deng (preprint, Research Square rs-10398855) kiểm từ điển bằng hai mô hình gán nhãn mù trên doanh nghiệp Trung Quốc. Từ điển chặt có 0/120 câu là rủi ro thật. Bài này kiểm precision của câu được từ điển chọn. Phần còn thiếu là recall và doanh nghiệp Mỹ.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: khi thay từ điển bằng phân loại ngữ nghĩa theo từng dịch vụ hệ sinh thái, khoảng cách giữa phụ thuộc và công bố còn bao nhiêu?
  - *Dữ liệu*: Item 1A của 10-K, ENCORE (kiểm điều khoản), mã ngành SIC. NatureDep cấp doanh nghiệp cần dữ liệu doanh thu theo mảng, có thể thay bằng điểm cấp ngành.
  - *Baseline*: từ điển của Giglio et al.; embedding; LLM zero-shot.
  - *Metric*: recall và precision trên mẫu người gán nhãn, lấy mẫu cả đoạn không chứa từ khóa; tương quan với điểm phụ thuộc.
  - *Bác bỏ*: nếu recall của từ điển đã cao và tương quan không tăng, im lặng là thật chứ không do công cụ.
- **Khả thi**: cao về tính toán; gán nhãn cần người hiểu lĩnh vực.
- **Độ tin cậy của gap**: trung bình–thấp. Mới chạy hai truy vấn và hướng này đang được khai thác nhanh.

## G4.8. Phân rã bất đồng giữa các LLM chấm ESG

- **Khoảng trống**: chưa thấy phân rã bất đồng giữa nhiều LLM thành phạm vi, cách đo và trọng số, như đã làm với tổ chức xếp hạng.
- **Loại**: chưa nghiên cứu.
- **Bằng chứng**:
  - `chen-2025-rating` cho thấy bất đồng cùng phạm vi và khác phạm vi có ý nghĩa khác nhau.
  - Phân rã gốc là Berg, Kölbel và Rigobon (2022, ngoài phạm vi danh mục).
  - Truy vấn: "LLM ESG rating disagreement explain divergence … 2026 arXiv"; "LLM ESG scoring inter-model agreement … decomposition scope measurement weight"; "ChatGPT GPT-4 ESG ratings from sustainability reports compared MSCI Refinitiv disagreement".
- **Công trình gần nhất**: một preprint 2026 (arXiv 2606.13693) đo đồng thuận của bốn mô hình trên mười doanh nghiệp Nhật. Mẫu rất nhỏ, thang điểm cố định và không phân rã nguồn bất đồng.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: LLM bất đồng vì chọn tiêu chí khác nhau, đọc bằng chứng khác nhau hay gán trọng số khác nhau?
  - *Dữ liệu*: báo cáo bền vững công khai. So với MSCI, Sustainalytics hoặc LSEG ở quy mô lớn cần dữ liệu trả phí; phần giữa các LLM thì không cần.
  - *Thiết kế*: lần lượt cố định tiêu chí, cố định đoạn bằng chứng, cố định trọng số; đổi prompt và seed để tách nhiễu.
  - *Baseline*: bất đồng do chạy lại cùng một mô hình.
  - *Metric*: tỷ trọng phương sai theo nguồn, Krippendorff's alpha.
  - *Bác bỏ*: nếu bất đồng giữa mô hình không lớn hơn bất đồng do chạy lại, câu hỏi phân rã không còn ý nghĩa.
- **Khả thi**: cao về tính toán, dễ hoàn thành trong một học kỳ.
- **Độ tin cậy của gap**: trung bình–thấp. Dễ làm nên có thể đã có luận văn hoặc bài hội nghị nhỏ mà truy vấn không bắt được. Đóng góp tài chính cũng yếu hơn nếu không có kết quả thực để đối chiếu.

## Hướng đã bỏ hoặc thu hẹp

| Ý tưởng ban đầu | Lý do |
|---|---|
| Trích phát thải bằng LLM | Đã có `beck-2025-ghg` và `zheng-2026-scope3trace`. Thu hẹp thành G4.2. |
| Tách train/test theo độ trễ phát hiện gian lận | `amin-2025-fraud` đã tách ba năm. Thu hẹp thành kiểm trí nhớ và nhãn ẩn ở G4.1. |
| Chứng minh AI washing tồn tại | Đã có nhiều working paper. Thu hẹp thành G4.5. |
| Offset carbon chất lượng thấp | `kim-2026-offsets` đã làm phần kinh tế, và đã có dữ liệu ghép với registry. Phần tự động hóa bằng LLM chưa thấy ai làm, nhưng đóng góp chủ yếu là kỹ thuật. |
| Greenium có tồn tại không | `wang-2026-greenium` và `aswani-2026-greenbonds` đã trả lời phần lớn; dữ liệu sổ lệnh không công khai. |

## Chưa kiểm được

- Không mở được toàn văn trên trang Wiley, Oxford, Elsevier, Nature và NBER bằng công cụ hiện có. Phần hạn chế của các paper đó chưa được đọc trực tiếp.
- Chưa tải thử bộ dữ liệu nào, nên tỷ lệ ghép thực thể và số quan sát thực tế ở các thiết kế trên là chưa biết.
- Kết quả tìm kiếm chủ yếu bằng tiếng Anh.
