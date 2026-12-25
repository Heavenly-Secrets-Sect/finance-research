# Danh mục paper: LLM và NLP trong tài chính (2023–2026)

Sinh từ `papers.json` bằng `scripts/build_tables.py`. Không sửa tay.

## 2026 (18)

### [Can Agentic Trading Systems Pay for Their Own Intelligence?](https://doi.org/10.18653/2026.findings-emnlp.971)

`duan-2026-tradelens` · Duan et al. · *Findings of EMNLP 2026* · conference · Agent giao dịch · đã đọc: full-text

- **Phương pháp:** TradeLens: phân rã lãi và chi phí của agent từ nhật ký giao dịch và vết chạy
- **Dữ liệu:** Nhiều LLM, quy mô vốn, tần suất và kiến trúc
- **Kết quả:** Khả năng tồn tại của agent phụ thuộc việc biến suy luận thành lợi nhuận bù được chi phí. Mỗi mô hình có kiểu thất bại riêng.
- **Hạn chế:** Tác giả để ước lượng ma sát, thêm loại tài sản và sàn giao dịch cho nghiên cứu sau.

### [Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?](https://doi.org/10.1145/3770854.3785702)

`li-2026-finsaber` · Li et al. · *KDD 2026* · conference · Agent giao dịch · đã đọc: full-text

- **Phương pháp:** Khung backtest FINSABER, giảm survivorship và data-snooping bias
- **Dữ liệu:** Hai thập kỷ, hơn 100 mã, cổ phiếu Mỹ
- **Kết quả:** Lợi thế của chiến lược LLM giảm mạnh khi mở rộng thời gian và số mã. Chúng quá thận trọng khi thị trường tăng và quá mạo hiểm khi giảm.
- **Hạn chế:** Tác giả thừa nhận chưa loại hết look-ahead bias do dữ liệu huấn luyện.

### [AlphaForgeBench: Benchmarking End-to-End Trading Strategy Design with Large Language Models](https://doi.org/10.1145/3770855.3817500)

`zhang-2026-alphaforge` · Zhang et al. · *KDD 2026* · conference · Agent giao dịch · đã đọc: full-text

- **Phương pháp:** Chuyển LLM từ vai người đặt lệnh sang người viết alpha factor và chiến lược chạy được
- **Dữ liệu:** Nhiều LLM; đánh giá trên tập con giao dịch đơn mã
- **Kết quả:** LLM đặt lệnh trực tiếp có phương sai giữa các lần chạy rất lớn, hành động không nhất quán cả khi giải mã tất định. Sinh chiến lược dạng mã cho kết quả tái lập được.
- **Hạn chế:** Danh mục nhiều tài sản và độ nhạy chi phí giao dịch được để lại cho nghiên cứu sau.

### [The Analyst in the Prompt: Role, Retrieval, and Memory Biases in LLM Financial Analysis](https://doi.org/10.18653/2026.emnlp-main.2268)

`asaad-2026-analyst-prompt` · Asaad et al. · *EMNLP 2026* · conference · Hallucination, thiên lệch và an toàn · đã đọc: abstract

- **Phương pháp:** So truy hồi theo vai, truy hồi trung lập và ngữ cảnh dạng bộ nhớ
- **Dữ liệu:** 3.575 hồ sơ SEC, 12 mô hình
- **Kết quả:** Thiên lệch đến từ cách mô hình diễn giải cùng bằng chứng dưới vai được gán, không đến từ bằng chứng được truy hồi.
- **Hạn chế:** Chỉ hồ sơ Mỹ; giảm thiểu có hiệu quả khác nhau theo mô hình.

### [Generative AI in Financial Reporting](https://doi.org/10.1111/1475-679x.70050)

`blankespoor-2026-genai` · Blankespoor et al. · *Journal of Accounting Research* · journal · Hallucination, thiên lệch và an toàn · đã đọc: abstract

- **Phương pháp:** Kiểm định công cụ phát hiện văn bản AI rồi đo mức dùng trong công bố của doanh nghiệp
- **Dữ liệu:** Thông cáo lợi nhuận, conference call, risk factors, MD&A, hồ sơ IPO đến 2024, Mỹ
- **Kết quả:** Có dấu hiệu dùng AI sinh ở cả năm loại công bố, tới 4,5% văn bản mới năm 2024. Hồ sơ dùng nhiều AI có đặc điểm ngôn ngữ khác hệ thống.
- **Hạn chế:** Đo mức dùng và đặc điểm ngôn ngữ; abstract không xét ảnh hưởng tới thước đo do LLM chấm.

### [K-FinHallu: A Hallucination Detection Benchmark for Multi-Turn RAG in Korean Finance](https://doi.org/10.18653/2026.findings-emnlp.2053)

`cho-2026-kfinhallu` · Cho et al. · *Findings of EMNLP 2026* · conference · Hallucination, thiên lệch và an toàn · đã đọc: full-text

- **Phương pháp:** Chèn hallucination có kiểm soát vào hội thoại RAG nhiều lượt
- **Dữ liệu:** Tài liệu tài chính tiếng Hàn
- **Kết quả:** Mô hình mạnh nhất vẫn yếu ở chẩn đoán chi tiết và hành vi từ chối. Mô hình 8B fine-tune cạnh tranh được với LLM hàng đầu.
- **Hạn chế:** Mỗi hội thoại chỉ có một hallucination được chèn; hội thoại do LLM mô phỏng.

### [When Summaries Distort Decisions: Information Fidelity in LLM-Compressed Financial Analysis](https://doi.org/10.18653/2026.emnlp-industry.232)

`lee-2026-summaries` · Lee et al. · *EMNLP 2026 (Industry Track)* · conference · Hallucination, thiên lệch và an toàn · đã đọc: abstract

- **Phương pháp:** Đo việc nén văn bản có làm đổi quyết định đầu tư không; đề xuất kiểm chéo nhiều bản nén
- **Dữ liệu:** Hồ sơ tài chính và earnings call
- **Kết quả:** Bản tóm tắt trôi chảy, hợp lý về sự kiện vẫn có thể làm đổi quyết định; bộ nén khác nhau cho góc nhìn khác nhau.
- **Hạn chế:** Đo quyết định của mô hình, không phải của nhà đầu tư.

### [Adversarial News and Lost Profits: Manipulating Headlines in LLM-Driven Algorithmic Trading](https://doi.org/10.1109/satml68715.2026.00053)

`rizvani-2026-adversarial` · Rizvani et al. · *IEEE SaTML 2026* · conference · Hallucination, thiên lệch và an toàn · đã đọc: full-text

- **Phương pháp:** Tấn công tiêu đề tin bằng ký tự Unicode giống nhau và chữ ẩn, đo thiệt hại trong hệ giao dịch
- **Dữ liệu:** Backtrader với LSTM và 9 mô hình sentiment, 14 tháng
- **Kết quả:** Tấn công trong một ngày có thể làm giảm lợi suất năm tới 17,7 điểm phần trăm.
- **Hạn chế:** Chỉ tiêu đề tin; tác giả không khẳng định tính tổng quát của kết quả.

### [Point-in-Time Financial RAG with Frozen LLM Readers and Market-Feedback Adaptive Retrieval](https://doi.org/10.18653/2026.emnlp-industry.186)

`zhao-2026-pit-rag` · Zhao & Welsch · *EMNLP 2026 (Industry Track)* · conference · Hỏi đáp báo cáo tài chính và RAG · đã đọc: full-text

- **Phương pháp:** Giữ nguyên LLM đọc, thích nghi bộ truy hồi bằng bộ nhớ nguồn Bayes cập nhật theo lợi suất đã đáo hạn
- **Dữ liệu:** 89 cổ phiếu trong FNSPID và hồ sơ EDGAR theo mốc thời gian
- **Kết quả:** Macro-F1 ngoài mẫu tăng từ 0,438 lên 0,471; Sharpe tăng từ 0,52 lên 0,84 so với không có bộ nhớ.
- **Hạn chế:** Phản hồi lợi suất nhiễu; toàn văn không nhắc hồ sơ sửa đổi (10-K/A) hay số liệu trình bày lại.

### [Chronologically consistent large language models](https://doi.org/10.1016/j.jfineco.2026.104374)

`he-2026-chrono` · He et al. · *Journal of Financial Economics* · journal · Look-ahead bias và rò rỉ dữ liệu · đã đọc: abstract

- **Phương pháp:** Huấn luyện ChronoBERT và ChronoGPT chỉ bằng văn bản có tại từng thời điểm
- **Dữ liệu:** Tin tài chính, dự báo lợi suất ngày kế tiếp
- **Kết quả:** Sharpe tương đương một mô hình Llama lớn hơn nhiều, cho thấy look-ahead bias ở ứng dụng này là khiêm tốn.
- **Hạn chế:** Tác giả nêu bias phụ thuộc mô hình và ứng dụng, nên không suy rộng được sang tác vụ khác. Đọc abstract bản arXiv.

### [Summoning the Oracle to Slay It: Mitigating Look-Ahead Bias in Financial Backtesting with Large Language Models](https://doi.org/10.18653/2026.emnlp-main.510)

`li-2026-fincad` · Li et al. · *EMNLP 2026* · conference · Look-ahead bias và rò rỉ dữ liệu · đã đọc: full-text

- **Phương pháp:** Giải mã đối chiếu có điều chỉnh theo mã và ngày để trừ phần ký ức (FinCAD), không cần huấn luyện lại
- **Dữ liệu:** 5 LLM cỡ 7-14B; danh mục đơn mã cổ phiếu Mỹ; ngoài mẫu năm 2025
- **Kết quả:** Mức hiệu chỉnh lợi suất trong mẫu lớn nhất ở cấp mô hình là -67,1%. Tương quan Spearman trong/ngoài mẫu trên 11 mô hình tăng từ 0,779 lên 0,846.
- **Hạn chế:** Không có ground truth phản thực tế để biết phần nào là ký ức; một nhiệt độ và một seed; chưa thử mô hình 70B trở lên.

### [Temporal Leakage in Financial News NLP: A Multi-Architecture Audit with a Regime-Specific M&A Signal](https://doi.org/10.18653/2026.emnlp-main.2386)

`xue-2026-temporal-leakage` · Xue et al. · *EMNLP 2026* · conference · Look-ahead bias và rò rỉ dữ liệu · đã đọc: full-text

- **Phương pháp:** So chia ngẫu nhiên với chia theo thời gian trên 16 tổ hợp đặc trưng và mô hình
- **Dữ liệu:** 49.799 bài báo, nghiêng về châu Âu 2024-2025; lặp lại trên EDT và FNSPID
- **Kết quả:** Chia ngẫu nhiên thổi phồng MCC từ 1,1 đến 6,5 lần. Chỉ tin M&A còn tín hiệu dương, và tín hiệu này không chuyển sang FNSPID.
- **Hạn chế:** 81% dữ liệu thuộc 2025, một chế độ thị trường; LLM mở chỉ thử hai mô hình 7-8B.

### [Can ChatGPT forecast stock price movements? Return predictability and large language models](https://doi.org/10.1016/j.jfineco.2026.104335)

`lopezlira-2026-chatgpt` · Lopez-Lira & Tang · *Journal of Financial Economics* · journal · Sentiment và dự báo lợi suất · đã đọc: abstract

- **Phương pháp:** Chấm tiêu đề tin bằng LLM rồi dự báo phản ứng giá, kèm mô hình lý thuyết
- **Dữ liệu:** Tiêu đề tin sau mốc kiến thức của mô hình, cổ phiếu Mỹ
- **Kết quả:** Điểm GPT-4 dự báo được phần trôi giá sau tin, rõ hơn ở cổ phiếu nhỏ và tin xấu. Lợi suất chiến lược giảm khi mức dùng LLM tăng.
- **Hạn chế:** Cửa sổ sau mốc kiến thức ngắn; phần phản ứng ban đầu không giao dịch được. Đọc abstract bản arXiv.

### [Are Large Language Models Reliable Reviewers? A Benchmark for Error Detection in Financial Documents](https://doi.org/10.18653/v1/2026.findings-acl.1481)

`he-2026-fined` · He et al. · *Findings of ACL 2026* · conference · Trích xuất, XBRL và kiểm chứng số · đã đọc: abstract

- **Phương pháp:** FinED-Bench: phát hiện lỗi ở ba mức phức tạp nhận thức
- **Dữ liệu:** Hơn 900 tài liệu công bố năm 2025, 9 tình huống thực tế
- **Kết quả:** LLM hiện tại vẫn khó phát hiện lỗi, nhất là mức phức tạp cao. Fine-tuning có giám sát cải thiện rõ mô hình yếu.
- **Hạn chế:** Phát hiện lỗi trong tài liệu nguồn, không phải lỗi do chính LLM trích xuất.

### [Achieving Multi-Hop Calculation and Safe Abstention in Financial Numerical Reasoning by Metric Graph Constrained LLMs](https://doi.org/10.18653/v1/2026.acl-long.1273)

`jiang-2026-gbfr` · Jiang et al. · *ACL 2026* · conference · Trích xuất, XBRL và kiểm chứng số · đã đọc: abstract

- **Phương pháp:** Suy luận neuro-symbolic có ràng buộc bằng đồ thị chỉ tiêu tài chính, kiểm chéo nhiều đường tính
- **Dữ liệu:** Benchmark chuẩn và mẫu phản thực tế thay thực thể, thời gian, chỉ tiêu
- **Kết quả:** Vượt các baseline tốt nhất và cho phép từ chối trả lời khi thiếu dữ liệu.
- **Hạn chế:** Tập trung phân biệt thiếu dữ liệu với lỗi truy hồi; abstract không nói tới lỗi đơn vị trên dòng đúng.

### [FinAuditing: A Financial Taxonomy-Structured Multi-Document Benchmark for Evaluating LLMs](https://doi.org/10.1145/3805712.3808578)

`wang-2026-finauditing` · Wang et al. · *SIGIR 2026 (Resource Track)* · conference · Trích xuất, XBRL và kiểm chứng số · đã đọc: abstract

- **Phương pháp:** Benchmark kiểm toán theo taxonomy: khớp khái niệm, quan hệ và suy luận số
- **Dữ liệu:** 1.102 mẫu từ hồ sơ XBRL thật, trung bình hơn 33K token; 13 LLM
- **Kết quả:** LLM còn khoảng cách lớn ở truy hồi khái niệm, mô hình hóa quan hệ taxonomy và suy luận nhất quán giữa các tài liệu.
- **Hạn chế:** Dùng US GAAP và tiếng Anh; không kiểm tra lựa chọn phiên bản hồ sơ theo ngày.

### [MultiFinBen: Benchmarking Large Language Models for Multilingual and Multimodal Financial Application](https://doi.org/10.18653/v1/2026.acl-long.770)

`peng-2026-multifinben` · Peng et al. · *ACL 2026* · conference · Đa ngôn ngữ và đa phương thức · đã đọc: full-text

- **Phương pháp:** Benchmark đa ngữ và đa phương thức do chuyên gia gán nhãn, chọn dữ liệu theo độ khó
- **Dữ liệu:** 5 ngôn ngữ; chữ, ảnh, âm thanh; 21 LLM
- **Kết quả:** GPT-4o chỉ đạt 46,01% tổng thể và giảm mạnh ở tác vụ đa ngữ.
- **Hạn chế:** Dataset mới có quy mô khiêm tốn; phần âm thanh chỉ có tiếng Anh.

### [FinMMDocR: Benchmarking Financial Multimodal Reasoning with Scenario Awareness, Document Understanding, and Multi-Step Computation](https://doi.org/10.1609/aaai.v40i30.39785)

`tang-2026-finmmdocr` · Tang et al. · *AAAI 2026* · conference · Đa ngôn ngữ và đa phương thức · đã đọc: abstract

- **Phương pháp:** Benchmark đa phương thức song ngữ, tài liệu dài, tính nhiều bước
- **Dữ liệu:** 1.200 bài toán; 837 tài liệu Trung/Anh, trung bình 50,8 trang
- **Kết quả:** Mô hình tốt nhất đạt 58,0% accuracy; các phương pháp RAG cho kết quả chênh lệch đáng kể.
- **Hạn chế:** Abstract không nêu tài liệu song song Trung/Anh để tách ảnh hưởng ngôn ngữ.

## 2025 (8)

### [FinMem: A Performance-Enhanced LLM Trading Agent With Layered Memory and Character Design](https://doi.org/10.1109/tbdata.2025.3593370)

`yu-2025-finmem` · Yu et al. · *IEEE Transactions on Big Data* · journal · Agent giao dịch · đã đọc: abstract

- **Phương pháp:** Agent có hồ sơ tính cách, bộ nhớ phân tầng và mô-đun quyết định
- **Dữ liệu:** Dữ liệu cổ phiếu thực; chi tiết: không rõ
- **Kết quả:** Tác giả báo cáo hiệu năng giao dịch cổ phiếu dẫn đầu so với các agent thuật toán.
- **Hạn chế:** Backtest lịch sử; lợi thế không được bảo đảm khi đánh giá dài và rộng hơn (xem FINSABER).

### [FinTrust: A Comprehensive Benchmark of Trustworthiness Evaluation in Finance Domain](https://doi.org/10.18653/v1/2025.emnlp-main.512)

`hu-2025-fintrust` · Hu et al. · *EMNLP 2025* · conference · Hallucination, thiên lệch và an toàn · đã đọc: abstract

- **Phương pháp:** Benchmark độ tin cậy nhiều chiều cho ứng dụng tài chính
- **Dữ liệu:** 11 LLM
- **Kết quả:** Mọi LLM đều kém ở nghĩa vụ ủy thác và công bố thông tin; o4-mini tốt hơn ở đa số tác vụ như an toàn.
- **Hạn chế:** Đánh giá tĩnh, không đo hậu quả kinh tế.

### [FAITH: A Framework for Assessing Intrinsic Tabular Hallucinations in Finance](https://doi.org/10.1145/3768292.3770433)

`zhang-2025-faith` · Zhang et al. · *ICAIF 2025* · conference · Hallucination, thiên lệch và an toàn · đã đọc: abstract

- **Phương pháp:** Đo hallucination nội tại bằng dự đoán đoạn bị che có xét ngữ cảnh
- **Dữ liệu:** Báo cáo thường niên S&P 500
- **Kết quả:** Cung cấp cách tự động dựng dữ liệu và đánh giá hallucination trên bảng tài chính.
- **Hạn chế:** Chỉ công ty lớn của Mỹ và tiếng Anh.

### [FinLFQA: Evaluating Attributed Text Generation of LLMs in Financial Long-Form Question Answering](https://doi.org/10.18653/v1/2025.findings-emnlp.908)

`long-2025-finlfqa` · Long et al. · *Findings of EMNLP 2025* · conference · Hỏi đáp báo cáo tài chính và RAG · đã đọc: abstract

- **Phương pháp:** Đánh giá trả lời dài có dẫn nguồn, bước tính và kiến thức chuyên ngành
- **Dữ liệu:** Báo cáo tài chính, chú giải bởi người; 8 LLM
- **Kết quả:** Sinh trực tiếp đạt mức tương đương cách gắn nguồn sau. Tinh chỉnh lặp chỉ có ích khi có phản hồi từ bên ngoài.
- **Hạn chế:** Không phân loại riêng lỗi đơn vị, kỳ hoặc cột.

### [Same Company, Same Signal: The Role of Identity in Earnings Call Transcripts](https://doi.org/10.18653/v1/2025.findings-acl.946)

`yu-2025-same-company` · Yu et al. · *Findings of ACL 2025* · conference · Look-ahead bias và rò rỉ dữ liệu · đã đọc: full-text

- **Phương pháp:** So mô hình dùng transcript với baseline không cần huấn luyện dựa trên biến động cũ của chính mã đó
- **Dữ liệu:** DEC: 90 mã Mỹ, 20 quý, 1.800 bản ghi; thêm hai benchmark cũ EC và MAEC
- **Kết quả:** Baseline đơn giản vượt mọi mô hình dùng transcript. Biểu diễn transcript chủ yếu nắm danh tính mã, không nắm nội dung riêng của từng kỳ.
- **Hạn chế:** Tập trung vào biến động sau earnings, thị trường Mỹ.

### [The News in Earnings Announcement Disclosures: Capturing Word Context Using LLM Methods](https://doi.org/10.1287/mnsc.2024.05417)

`siano-2025-news` · Siano · *Management Science* · journal · Sentiment và dự báo lợi suất · đã đọc: abstract

- **Phương pháp:** Dùng LLM mã hóa từ và ngữ cảnh để đo lượng tin trong thông cáo lợi nhuận
- **Dữ liệu:** Thông cáo lợi nhuận và conference call; giai đoạn: không rõ
- **Kết quả:** Tin trong thông cáo giải thích biến thiên lợi suất ngắn hạn gấp ba lần các thước đo từ điển và ML không dùng LLM; phần lớn tin nằm ở đoạn văn mô tả con số.
- **Hạn chế:** Giải thích lợi suất cùng thời điểm, không phải chiến lược giao dịch được ngoài mẫu.

### [ChatGPT for Textual Analysis? How to Use Generative LLMs in Accounting Research](https://doi.org/10.1287/mnsc.2023.03253)

`dekok-2025-textual` · de Kok · *Management Science* · journal · Trích xuất, XBRL và kiểm chứng số · đã đọc: abstract

- **Phương pháp:** Khung sử dụng LLM sinh trong nghiên cứu kế toán, kèm nghiên cứu trường hợp
- **Dữ liệu:** Phát hiện câu không trả lời trong earnings call
- **Kết quả:** Phương pháp GPT đạt accuracy 96% và giảm 70% tỷ lệ lỗi so với phương pháp Gow et al. (2021).
- **Hạn chế:** Nêu rõ vấn đề bias, khả năng tái lập và chia sẻ dữ liệu; mới minh họa trên một construct.

### [Plutus: Benchmarking Large Language Models in Low-Resource Greek Finance](https://doi.org/10.18653/v1/2025.emnlp-main.1535)

`peng-2025-plutus` · Peng et al. · *EMNLP 2025* · conference · Đa ngôn ngữ và đa phương thức · đã đọc: abstract

- **Phương pháp:** Benchmark Plutus-ben và mô hình Plutus-8B cho tài chính tiếng Hy Lạp
- **Dữ liệu:** 5 tác vụ, 22 LLM
- **Kết quả:** NLP tài chính tiếng Hy Lạp vẫn khó do ngôn ngữ, thuật ngữ chuyên ngành và suy luận; chuyển giao đa ngữ có giới hạn.
- **Hạn chế:** Abstract không nêu bản song song cùng tài liệu để tách ảnh hưởng ngôn ngữ.

## 2024 (9)

### [FinCon: A Synthesized LLM Multi-Agent System with Conceptual Verbal Reinforcement for Enhanced Financial Decision Making](https://doi.org/10.52202/079017-4354)

`yu-2024-fincon` · Yu et al. · *NeurIPS 2024* · conference · Agent giao dịch · đã đọc: abstract

- **Phương pháp:** Hệ đa agent phân cấp manager-analyst, có tự phê bình để cập nhật niềm tin đầu tư
- **Dữ liệu:** Giao dịch đơn cổ phiếu và quản lý danh mục; giai đoạn: không rõ
- **Kết quả:** Tác giả báo cáo cơ chế tự phê bình cải thiện hiệu năng và giảm chi phí liên lạc giữa các agent.
- **Hạn chế:** FINSABER sau đó cho thấy lợi thế của các chiến lược LLM giảm mạnh khi mở rộng thời gian và số mã.

### [A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist](https://doi.org/10.1145/3637528.3671801)

`zhang-2024-finagent` · Zhang et al. · *KDD 2024* · conference · Agent giao dịch · đã đọc: abstract

- **Phương pháp:** Agent đa phương thức (số, chữ, biểu đồ nến) có bộ nhớ và hai tầng phản tư
- **Dữ liệu:** 6 dataset cổ phiếu và crypto
- **Kết quả:** Báo cáo vượt 9 baseline, lợi nhuận cải thiện trung bình trên 36%.
- **Hạn chế:** Backtest lịch sử; bị FINSABER đánh giá lại trên giai đoạn dài và tập mã rộng.

### [DocFinQA: A Long-Context Financial Reasoning Dataset](https://doi.org/10.18653/v1/2024.acl-short.42)

`reddy-2024-docfinqa` · Reddy et al. · *ACL 2024 (Short Papers)* · conference · Hỏi đáp báo cáo tài chính và RAG · đã đọc: abstract

- **Phương pháp:** Mở rộng FinQA thành QA trên toàn bộ tài liệu, thử RAG và mô hình ngữ cảnh dài
- **Dữ liệu:** 7.437 câu hỏi; ngữ cảnh trung bình tăng từ dưới 700 lên 123K từ
- **Kết quả:** Tác vụ khó với cả hệ tốt nhất; mô hình gặp khó đặc biệt ở tài liệu dài nhất.
- **Hạn chế:** Kế thừa câu hỏi FinQA và mỗi câu gắn một tài liệu, không có tình huống nhiều phiên bản hồ sơ.

### [DocMath-Eval: Evaluating Math Reasoning Capabilities of LLMs in Understanding Long and Specialized Documents](https://doi.org/10.18653/v1/2024.acl-long.852)

`zhao-2024-docmath` · Zhao et al. · *ACL 2024* · conference · Hỏi đáp báo cáo tài chính và RAG · đã đọc: abstract

- **Phương pháp:** Benchmark suy luận số trên tài liệu dài có chữ và bảng, thử CoT và PoT
- **Dữ liệu:** Tài liệu chuyên ngành có bảng; 48 LLM
- **Kết quả:** Hệ tốt nhất (GPT-4o) vẫn kém chuyên gia rõ rệt khi suy luận số phức tạp trên ngữ cảnh dài.
- **Hạn chế:** Abstract không nêu việc kiểm tra bằng chứng về cột, kỳ và đơn vị.

### [FinBen: A Holistic Financial Benchmark for Large Language Models](https://doi.org/10.52202/079017-3033)

`xie-2024-finben` · Xie et al. · *NeurIPS 2024 (Datasets and Benchmarks)* · conference · LLM chuyên ngành và benchmark · đã đọc: abstract

- **Phương pháp:** Benchmark mở nhiều tác vụ, gồm cả agent, RAG và giao dịch cổ phiếu
- **Dữ liệu:** 36 dataset, 24 tác vụ, 15 LLM
- **Kết quả:** LLM làm tốt trích xuất và phân tích văn bản nhưng yếu ở suy luận nâng cao, sinh văn bản và dự báo. Instruction tuning giúp ít cho tác vụ phức tạp như QA.
- **Hạn chế:** Tác vụ giao dịch dựa trên dữ liệu lịch sử nên vẫn có nguy cơ trùng thời kỳ huấn luyện.

### [Time Machine GPT](https://doi.org/10.18653/v1/2024.findings-naacl.208)

`drinkall-2024-timagpt` · Drinkall et al. · *Findings of NAACL 2024* · conference · Look-ahead bias và rò rỉ dữ liệu · đã đọc: abstract

- **Phương pháp:** Huấn luyện chuỗi LLM theo mốc thời gian, không biết thông tin tương lai
- **Dữ liệu:** Kho văn bản có mốc thời gian; công bố mô hình và dữ liệu
- **Kết quả:** Đưa ra họ mô hình point-in-time và nêu tầm quan trọng của chúng cho dự báo chuỗi thời gian.
- **Hạn chế:** Không đánh giá trên tác vụ lợi suất tài chính trong abstract.

### [Sentiment trading with large language models](https://doi.org/10.1016/j.frl.2024.105227)

`kirtac-2024-sentiment` · Kirtac & Germano · *Finance Research Letters* · journal · Sentiment và dự báo lợi suất · đã đọc: abstract

- **Phương pháp:** So OPT, BERT, FinBERT và từ điển Loughran-McDonald trong dự báo lợi suất ngày kế tiếp
- **Dữ liệu:** 965.375 tin Mỹ, 01/2010 đến 06/2023
- **Kết quả:** OPT đạt accuracy 74,4%; chiến lược long-short theo OPT có Sharpe 3,05, so với 1,23 của từ điển.
- **Hạn chế:** Mô hình được huấn luyện trên dữ liệu trùng giai đoạn backtest; abstract không nêu kiểm soát look-ahead.

### [Parameter-Efficient Instruction Tuning of Large Language Models For Extreme Financial Numeral Labelling](https://doi.org/10.18653/v1/2024.naacl-long.410)

`khatuya-2024-flan-finxc` · Khatuya et al. · *NAACL 2024* · conference · Trích xuất, XBRL và kiểm chứng số · đã đọc: abstract

- **Phương pháp:** Instruction tuning bằng LoRA để sinh nhãn XBRL cho con số
- **Dữ liệu:** Hai dataset gán nhãn số trong báo cáo tài chính
- **Kết quả:** FLAN-FinXC đạt kết quả tốt nhất trên cả hai dataset, có khả năng zero-shot và xử lý nhãn hiếm.
- **Hạn chế:** Chỉ gán nhãn khái niệm, không kiểm tra giá trị được trích có đúng kỳ và đơn vị.

### [Dólares or Dollars? Unraveling the Bilingual Prowess of Financial LLMs Between Spanish and English](https://doi.org/10.1145/3637528.3671554)

`zhang-2024-dolares` · Zhang et al. · *KDD 2024* · conference · Đa ngôn ngữ và đa phương thức · đã đọc: abstract

- **Phương pháp:** Dữ liệu instruction, mô hình FinMA-ES và benchmark FLARE-ES song ngữ
- **Dữ liệu:** 144K mẫu Tây Ban Nha và Anh; benchmark 21 dataset, 9 tác vụ
- **Kết quả:** Có chênh lệch đa ngôn ngữ đáng kể ở các LLM hiện có; FinMA-ES vượt GPT-4 trên tác vụ tiếng Tây Ban Nha.
- **Hạn chế:** Gộp nhiều dataset hai ngôn ngữ; abstract không nêu bản song song cùng tài liệu.

## 2023 (5)

### [FinBERT: A Large Language Model for Extracting Information from Financial Text](https://doi.org/10.1111/1911-3846.12832)

`huang-2023-finbert` · Huang et al. · *Contemporary Accounting Research* · journal · LLM chuyên ngành và benchmark · đã đọc: abstract

- **Phương pháp:** Thích nghi BERT vào miền tài chính, so với từ điển Loughran-McDonald và các mô hình ML khác
- **Dữ liệu:** Câu trong báo cáo phân tích do nhà nghiên cứu gán nhãn; earnings call
- **Kết quả:** FinBERT vượt từ điển và ML truyền thống về phân loại sentiment. Các cách khác đánh giá thấp lượng thông tin của earnings call ít nhất 18% so với FinBERT.
- **Hạn chế:** Mô hình encoder tiếng Anh; abstract không bàn tới rò rỉ thời gian khi dùng cho backtest.

### [Are ChatGPT and GPT-4 General-Purpose Solvers for Financial Text Analytics? A Study on Several Typical Tasks](https://doi.org/10.18653/v1/2023.emnlp-industry.39)

`li-2023-chatgpt-solvers` · Li et al. · *EMNLP 2023 (Industry Track)* · conference · LLM chuyên ngành và benchmark · đã đọc: abstract

- **Phương pháp:** So ChatGPT, GPT-4 với mô hình fine-tune và mô hình miền tài chính
- **Dữ liệu:** 8 dataset thuộc 5 nhóm tác vụ
- **Kết quả:** Báo cáo cả điểm mạnh lẫn hạn chế của mô hình tổng quát khi so với mô hình fine-tune và mô hình chuyên ngành.
- **Hạn chế:** Mô hình đóng thời 2023, kết quả khó tái lập khi phiên bản thay đổi.

### [PIXIU: A Comprehensive Benchmark, Instruction Dataset and Large Language Model for Finance](https://doi.org/10.52202/075280-1454)

`xie-2023-pixiu` · Xie et al. · *NeurIPS 2023 (Datasets and Benchmarks)* · conference · LLM chuyên ngành và benchmark · đã đọc: abstract

- **Phương pháp:** Fine-tune LLaMA bằng dữ liệu instruction tài chính để tạo FinMA, kèm benchmark
- **Dữ liệu:** 136K mẫu instruction; benchmark 5 tác vụ, 9 dataset
- **Kết quả:** Công bố mở mô hình, dữ liệu instruction và benchmark, tạo nền chung để so sánh LLM tài chính.
- **Hạn chế:** Phần lớn là tác vụ NLP ngắn, chỉ có một tác vụ dự báo.

### [Assessing Look-Ahead Bias in Stock Return Predictions Generated by GPT Sentiment Analysis](https://doi.org/10.3905/jfds.2023.1.143)

`glasserman-2023-lookahead` · Glasserman & Lin · *The Journal of Financial Data Science* · journal · Look-ahead bias và rò rỉ dữ liệu · đã đọc: abstract

- **Phương pháp:** So chiến lược dùng tiêu đề gốc với tiêu đề đã bỏ tên công ty
- **Dữ liệu:** Tiêu đề tin tài chính, trong và ngoài cửa sổ huấn luyện của GPT
- **Kết quả:** Trong mẫu, tiêu đề ẩn danh cho kết quả tốt hơn, cho thấy hiệu ứng phân tâm lớn hơn look-ahead bias, nhất là ở công ty lớn.
- **Hạn chế:** Chỉ thử ẩn danh đơn giản trên tiêu đề; không so với các cách giảm bias khác.

### [Trillion Dollar Words: A New Financial Dataset, Task & Market Analysis](https://doi.org/10.18653/v1/2023.acl-long.368)

`shah-2023-trillion` · Shah et al. · *ACL 2023* · conference · Sentiment và dự báo lợi suất · đã đọc: abstract

- **Phương pháp:** Gán nhãn hawkish/dovish và benchmark các mô hình ngôn ngữ, sau đó dựng thước đo lập trường chính sách
- **Dữ liệu:** Phát biểu, biên bản và họp báo FOMC, Mỹ
- **Kết quả:** RoBERTa-large tốt nhất trong các mô hình được thử và được dùng để dựng thước đo lập trường tiền tệ, rồi đối chiếu với trái phiếu, cổ phiếu và chỉ báo vĩ mô.
- **Hạn chế:** Chỉ một ngân hàng trung ương và tiếng Anh.
