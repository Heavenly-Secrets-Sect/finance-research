# LLM và NLP trong tài chính (2023–2026)

Cập nhật: 2026-12-25. Danh mục gồm **40 paper đã xuất bản có bình duyệt**: 31 hội nghị, 9 tạp chí. Theo năm: 2023 có 5, 2024 có 9, 2025 có 8, 2026 có 18.

- Danh mục: `papers.json`. Khoảng trống nghiên cứu: [gaps.md](gaps.md).
- Mã trong dấu `` ` `` là `key` trong `papers.json`.
- Kết luận ở file này chỉ dựa trên paper đã xuất bản. Preprint nằm riêng trong `gaps.md`.

## Tóm tắt

1. **LLM đọc báo cáo tốt hơn tính toán trên báo cáo.** Trích xuất và phân loại đã khá. Suy luận nhiều bước, tài liệu dài và kiểm toán vẫn yếu.
2. **Văn bản có thông tin về giá, nhưng kết quả backtest thường bị thổi phồng.** Nguyên nhân gồm rò rỉ thời gian, ít mã, giai đoạn ngắn và bỏ qua chi phí.
3. **Độ lớn của look-ahead bias còn tranh cãi.** Nó phụ thuộc tác vụ, mô hình và cách dùng LLM.
4. **Agent giao dịch chưa cho thấy lợi thế bền.** Các đánh giá năm 2026 bác bỏ hoặc thu hẹp nhiều kết quả năm 2024.
5. **Trọng tâm đang chuyển từ "mô hình nào điểm cao" sang "điểm đó có đáng tin không".**

## Phạm vi

Gồm: LLM chuyên ngành, benchmark, hỏi đáp báo cáo và RAG, trích xuất XBRL và bảng, sentiment và dự báo lợi suất, agent giao dịch, look-ahead bias, hallucination, đa ngôn ngữ, đa phương thức.

Không gồm: định giá không dùng LLM (02), tín dụng và gian lận (03), tài chính doanh nghiệp và ESG (04), ngân hàng và crypto (05), Việt Nam và hành vi (06).

## Thuật ngữ

| Thuật ngữ | Nghĩa ngắn |
|---|---|
| Look-ahead bias | Mô hình dùng thông tin chưa có ở thời điểm ra quyết định |
| Point-in-time | Mô hình hoặc dữ liệu chỉ chứa thứ đã có tới một ngày xác định |
| Knowledge cutoff | Mốc cuối của dữ liệu huấn luyện |
| Survivorship bias | Chỉ thử trên công ty còn tồn tại hoặc đã nổi tiếng |
| XBRL / iXBRL | Chuẩn gắn nhãn máy đọc được cho số liệu báo cáo tài chính |
| RAG | Truy hồi tài liệu rồi mới sinh câu trả lời |
| Sharpe | Lợi suất vượt trội chia cho độ biến động |

## Các dòng nghiên cứu

### 1. LLM chuyên ngành và benchmark

- `huang-2023-finbert` cho thấy mô hình thích nghi với tài chính vượt từ điển và ML truyền thống, nhất là khi có ít mẫu huấn luyện.
- `xie-2023-pixiu` mở mô hình, 136K mẫu instruction và benchmark. Đây là nền cho nhiều công trình sau.
- `li-2023-chatgpt-solvers` so mô hình tổng quát với mô hình fine-tune, và thấy cả điểm mạnh lẫn hạn chế.
- `xie-2024-finben` mở rộng ra 36 dataset, 24 tác vụ. LLM tốt ở trích xuất nhưng yếu ở suy luận và dự báo. Instruction tuning giúp ít cho tác vụ phức tạp.

**Điều rút ra**: fine-tune theo miền có ích cho tác vụ hẹp, chưa phải lời giải cho suy luận.

### 2. Hỏi đáp báo cáo tài chính và RAG

- `reddy-2024-docfinqa` đưa câu hỏi về đúng độ dài thật của tài liệu, trung bình 123K từ. Hệ tốt nhất vẫn gặp khó.
- `zhao-2024-docmath` thử 48 LLM. Mô hình đứng đầu vẫn kém chuyên gia rõ rệt.
- `long-2025-finlfqa` cho thấy tự tinh chỉnh lặp chỉ có ích khi có phản hồi từ bên ngoài.
- `zhao-2026-pit-rag` đưa ràng buộc thời gian vào RAG. Học cách truy hồi có thể quan trọng ngang với học cách đọc.

**Điều rút ra**: khó khăn nằm ở việc tìm đúng bằng chứng, không chỉ ở phép tính.

### 3. Trích xuất, XBRL và kiểm chứng số

- `khatuya-2024-flan-finxc` dùng LLM sinh nhãn XBRL và xử lý được nhãn hiếm.
- `dekok-2025-textual` đưa ra khung dùng LLM trong nghiên cứu kế toán, nhấn mạnh construct validity và khả năng tái lập.
- `wang-2026-finauditing` chuyển sang bài toán kiểm toán nhiều tài liệu. 13 LLM đều còn khoảng cách lớn.
- `he-2026-fined` thử phát hiện lỗi trong tài liệu năm 2025. Mô hình vẫn yếu ở mức phức tạp cao.
- `jiang-2026-gbfr` ràng buộc phép tính bằng đồ thị chỉ tiêu và cho phép từ chối trả lời.

**Điều rút ra**: xu hướng là buộc mô hình đưa bằng chứng và biết từ chối, thay vì chỉ trả lời đúng nhiều hơn.

### 4. Sentiment và dự báo lợi suất

- `shah-2023-trillion` đo lập trường chính sách tiền tệ từ văn bản FOMC.
- `kirtac-2024-sentiment` dùng gần một triệu tin Mỹ và báo cáo Sharpe 3,05 cho chiến lược theo OPT.
- `siano-2025-news` cho thấy tin trong thông cáo lợi nhuận giải thích biến thiên lợi suất gấp ba lần các thước đo cũ.
- `lopezlira-2026-chatgpt` dùng tin sau mốc kiến thức. Tín hiệu rõ hơn ở cổ phiếu nhỏ và tin xấu, và giảm khi mức dùng LLM tăng.

**Điều rút ra**: LLM đọc tin tốt hơn từ điển. Việc đó có thành lợi nhuận ròng hay không là câu hỏi khác.

### 5. Look-ahead bias và rò rỉ dữ liệu

- `glasserman-2023-lookahead` tách hai nguồn: ký ức về tương lai và sự phân tâm do tên công ty.
- `drinkall-2024-timagpt` và `he-2026-chrono` xây mô hình point-in-time.
- `li-2026-fincad` giảm ký ức ngay lúc suy luận, không cần huấn luyện lại.
- `yu-2025-same-company` cho thấy mô hình đọc transcript chủ yếu nhận ra công ty, không hiểu nội dung từng kỳ.
- `xue-2026-temporal-leakage` cho thấy chia tập ngẫu nhiên thổi phồng MCC từ 1,1 đến 6,5 lần.

**Điều rút ra**: phải kiểm hai lớp, cách chia dữ liệu và ký ức trong trọng số mô hình.

### 6. Agent giao dịch

- `yu-2024-fincon`, `zhang-2024-finagent` và `yu-2025-finmem` đề xuất kiến trúc đa agent, đa phương thức, có bộ nhớ. Tác giả đều báo cáo hiệu năng tốt hơn cách so sánh của họ.
- `li-2026-finsaber` thử lại trên hai thập kỷ và hơn 100 mã. Lợi thế giảm mạnh.
- `zhang-2026-alphaforge` cho thấy kết quả đổi nhiều giữa các lần chạy, cả khi giải mã tất định.
- `duan-2026-tradelens` hỏi agent có trả nổi chi phí của chính nó không.

**Điều rút ra**: đừng dùng một backtest ngắn làm bằng chứng rằng agent kiếm được tiền.

### 7. Hallucination, thiên lệch và an toàn

- `zhang-2025-faith` và `cho-2026-kfinhallu` đo hallucination trên bảng và trong RAG nhiều lượt. Từ chối đúng lúc là điểm yếu nhất ở bài sau.
- `hu-2025-fintrust`: mọi LLM được thử đều kém ở nghĩa vụ ủy thác và công bố thông tin.
- `lee-2026-summaries`: bản tóm tắt nghe hợp lý vẫn có thể làm đổi quyết định đầu tư.
- `asaad-2026-analyst-prompt`: thiên lệch đến từ cách diễn giải, không từ bằng chứng được truy hồi.
- `rizvani-2026-adversarial`: sửa tiêu đề trong một ngày có thể làm giảm lợi suất năm tới 17,7 điểm phần trăm.
- `blankespoor-2026-genai`: doanh nghiệp đã dùng AI để viết công bố, tới 4,5% văn bản mới năm 2024.

### 8. Đa ngôn ngữ và đa phương thức

- `zhang-2024-dolares` (Tây Ban Nha) và `peng-2025-plutus` (Hy Lạp) đều thấy chênh lệch rõ so với tiếng Anh hoặc giới hạn khi chuyển giao.
- `peng-2026-multifinben` thử 5 ngôn ngữ và 3 dạng dữ liệu. GPT-4o đạt 46,01% và giảm mạnh ở phần đa ngữ.
- `tang-2026-finmmdocr` dùng tài liệu dài có hình. Mô hình tốt nhất đạt 58,0%.

## Điểm đồng thuận

- Tài liệu dài vẫn là điểm nghẽn, cả với RAG lẫn mô hình ngữ cảnh dài.
- Điểm cao ở phân loại không bảo đảm suy luận tốt.
- Đánh giá theo thời gian là bắt buộc với bài toán dự báo.
- Tiếng Anh và thị trường Mỹ chiếm phần lớn dữ liệu trong danh mục này.

## Điểm mâu thuẫn

| Câu hỏi | Một phía | Phía kia | Cách hiểu hợp lý |
|---|---|---|---|
| Look-ahead bias lớn cỡ nào? | Khiêm tốn: `he-2026-chrono`; phân tâm còn lớn hơn: `glasserman-2023-lookahead` | Đáng kể: `li-2026-fincad` | Khác tác vụ và cách dùng: embedding từ tin tức so với ra lệnh trực tiếp trên cổ phiếu lớn |
| Lợi thế của agent LLM có bền không? | Vượt baseline trong bài gốc: `zhang-2024-finagent`, `yu-2024-fincon` | Không bền: `li-2026-finsaber` | Khác độ dài giai đoạn và số mã |
| Transcript có thêm thông tin không? | Có: `huang-2023-finbert`, `siano-2025-news` | Chủ yếu là danh tính công ty: `yu-2025-same-company` | Khác biến mục tiêu: lợi suất quanh công bố so với biến động sau đó |

Cột cuối là suy luận của tôi từ thiết kế các nghiên cứu, không phải kết luận của tác giả.

## Dữ liệu dùng được

| Nguồn | Nội dung | Ghi chú |
|---|---|---|
| SEC EDGAR | Hồ sơ 10-K, 10-Q, 8-K và XBRL, Mỹ | Công khai; cần tuân thủ giới hạn truy cập |
| filings.xbrl.org | Báo cáo iXBRL châu Âu | Có API; đã tra thử hồ sơ Phần Lan, có nhiều cặp song ngữ |
| FNSPID | Tin và giá cổ phiếu Mỹ | Có trên Hugging Face; được dùng trong `zhao-2026-pit-rag`, `xue-2026-temporal-leakage` |
| FINSABER-V2-Data | Dữ liệu backtest dài hạn | Có trên Hugging Face |
| ChronoBERT, ChronoGPT | Mô hình theo mốc năm 1999–2024 | `manelalab` trên Hugging Face, giấy phép MIT ở các bản đã xem |
| FinBen, PIXIU | Benchmark nhiều tác vụ | Kiểm giấy phép từng dataset con |

Tôi chỉ kiểm trang có truy cập được, không tải dữ liệu và không chạy thử.

## Xu hướng theo năm

- **2023**: thử ChatGPT và GPT-4 trên tác vụ có sẵn; mô hình và dữ liệu mở đầu tiên; cảnh báo sớm về look-ahead bias.
- **2024**: benchmark lớn, tài liệu dài, làn sóng agent giao dịch.
- **2025**: độ tin cậy, dẫn nguồn, hallucination; tạp chí hàng đầu bắt đầu đăng phương pháp LLM.
- **2026**: đánh giá lại các kết quả cũ, mô hình point-in-time, chi phí và độ ổn định của agent, kiểm toán XBRL, đa ngữ.

## Gợi ý cho người mới

Đọc theo thứ tự này để nắm chủ đề nhanh:

1. `xie-2024-finben`: LLM làm được gì trong tài chính.
2. `lopezlira-2026-chatgpt`: tin tức và dự báo lợi suất.
3. `glasserman-2023-lookahead`, rồi `he-2026-chrono`: vì sao backtest bằng LLM dễ sai.
4. `li-2026-finsaber`: cách phản biện một agent giao dịch.
5. `dekok-2025-textual`: cách dùng LLM làm công cụ đo trong nghiên cứu.

Danh sách kiểm tối thiểu cho mọi thí nghiệm dự báo: chia theo thời gian, ghi mốc kiến thức của mô hình, có giai đoạn sau mốc, tính chi phí giao dịch, chạy lặp, và so với mua và giữ.

## Giới hạn của khảo sát

- 30 paper chỉ đọc ở mức abstract. 10 paper ghi `full-text` là đã mở toàn văn và đọc phần phương pháp, kết quả hoặc hạn chế liên quan tới gap, **không phải đọc hết từng trang**.
- Một số abstract đọc từ bản arXiv vì trang nhà xuất bản không cho truy cập. Bản xuất bản có thể khác đôi chút về con số.
- Với paper chỉ đọc abstract, mục `limitation` là nhận xét về phạm vi của tôi, không phải lời thừa nhận của tác giả.
- Năm 2026 chiếm tỷ trọng lớn vì tôi ưu tiên bằng chứng mới cho phần gap.
- Tạp chí kế toán và tài chính được tra ít hơn hội nghị NLP, nên có thể còn sót.
