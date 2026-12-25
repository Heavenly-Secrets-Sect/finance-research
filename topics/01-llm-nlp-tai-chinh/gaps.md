# Khoảng trống: LLM và NLP trong tài chính

Ngày tra: **2026-12-25**. Thứ tự là mức ưu tiên cho nhóm sinh viên cao học CS.

Ba điều cần biết trước khi dùng:

- "Chưa thấy" chỉ đúng trong phạm vi các truy vấn đã ghi. Mỗi truy vấn chỉ xem trang kết quả đầu của WebSearch. arXiv API bị giới hạn tần suất nên một phần truy vấn dự kiến không chạy được.
- Mục có nhãn **(preprint)** hoặc **(working paper)** chưa qua bình duyệt. Chúng chỉ dùng làm phản chứng hoặc công trình gần nhất.
- Mã trong dấu `` ` `` là `key` trong `papers.json`.

| Mã | Khoảng trống, nói ngắn | Loại | Khả thi | Tin cậy |
|---|---|---|---|---|
| G1.1 | Tách ảnh hưởng của ngôn ngữ bằng báo cáo song song cùng công ty | chưa nghiên cứu | cao | trung bình - cao |
| G1.2 | RAG chọn đúng phiên bản số liệu theo ngày khi có trình bày lại | chưa nghiên cứu | trung bình - cao | trung bình - cao |
| G1.3 | So các cách giảm look-ahead bias trên cùng mức rò rỉ biết trước | chưa thực nghiệm | trung bình | trung bình - cao |
| G1.4 | Chặn lỗi sai cột, kỳ, đơn vị khi không có XBRL | chưa thực nghiệm | cao | trung bình |
| G1.5 | Ký ức của LLM ở thị trường ngoài Mỹ và tác động tới backtest | chưa thực nghiệm | trung bình | trung bình |
| G1.6 | Văn bản do AI viết làm lệch điểm sentiment do LLM chấm | chưa nghiên cứu | cao | trung bình |
| G1.7 | Đổi LLM thì kết luận hồi quy có đổi không, và sửa được không | kết quả mâu thuẫn | trung bình | trung bình - thấp |
| G1.8 | Benchmark giao dịch trực tiếp có đủ dài để xếp hạng mô hình không | chưa thực nghiệm | cao | trung bình - thấp |

---

## G1.1 Tách ảnh hưởng của ngôn ngữ bằng báo cáo song song cùng công ty

- **Khoảng trống**: chưa thấy benchmark nào đo LLM trích xuất số liệu trên **cùng một báo cáo, cùng công ty, cùng kỳ, khác ngôn ngữ**, với nhãn iXBRL làm đáp án chung. Vì vậy chưa biết phần điểm mất đi là do ngôn ngữ hay do công ty, ngành và cách trình bày.
- **Loại**: chưa nghiên cứu.
- **Bằng chứng**:
  - `peng-2026-multifinben`, `peng-2025-plutus` và `zhang-2024-dolares` đều báo cáo chênh lệch đa ngữ, nhưng gộp nhiều dataset khác nguồn.
  - Mục Limitations của MultiFinGround (preprint, arXiv 2610.19432) viết thẳng: ngôn ngữ biến đổi cùng với công ty, ngành và kiểu tài liệu, nên không thể quy chênh lệch cho riêng ngôn ngữ.
  - Truy vấn phản chứng: "same company annual report bilingual parallel filings LLM answer inconsistency across languages"; "ESEF iXBRL parallel language versions same issuer annual report LLM extraction"; "translated financial statements parallel corpus LLM numerical extraction language effect controlled same document XBRL".
- **Công trình gần nhất**: MultiFinGround (preprint), 90 công ty, tiếng Anh, Pháp, Hy Lạp, năm tài chính 2025, dùng báo cáo **độc lập** chứ không song song. Cross-Lingual Reusability of LLM Pipelines (preprint, arXiv 2610.27043) dịch câu hỏi FinanceBench, không dùng báo cáo song song do công ty phát hành.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: giữ nguyên công ty, kỳ và fact, đổi ngôn ngữ báo cáo có làm giảm recall không? Lỗi tăng ở bước nào: nhận khái niệm, chọn cột, hay đọc định dạng số?
  - *Dữ liệu*: filings.xbrl.org, công khai, có API. Tôi đã tra 200 hồ sơ đầu tiên của Phần Lan (tổng 1.169). Chúng gộp thành 118 cặp công ty - kỳ, trong đó **ít nhất 39 cặp có cả bản tiếng Anh và tiếng Phần Lan**. Ghép fact theo khái niệm, kỳ, đơn vị.
  - *Baseline*: hai đến ba mô hình mở 7-9B, so ba điều kiện: bản gốc, bản tiếng Anh của công ty, bản dịch máy.
  - *Metric*: recall và độ chính xác theo fact; chênh lệch ghép cặp, bootstrap theo công ty.
  - *Bác bỏ giả thuyết nếu*: khoảng tin cậy 95% của chênh lệch ghép cặp nằm trọn trong ±2 điểm phần trăm.
- **Khả thi**: cao. Chỉ cần suy luận trên GPU Colab hoặc Kaggle. Rủi ro chính là hai bản iXBRL có thể gắn nhãn không giống hệt nhau, nên phải kiểm mẫu bằng tay.
- **Độ tin cậy**: trung bình - cao. Có tác giả gần nhất xác nhận hạn chế này và ba truy vấn không ra phản chứng. Chưa tra kỹ kỷ yếu hội nghị XBRL và kế toán.

## G1.2 RAG chọn đúng phiên bản số liệu theo ngày

- **Khoảng trống**: chưa thấy benchmark nào hỏi "**tính đến ngày T**, chỉ tiêu X bằng bao nhiêu" khi kho hồ sơ chứa cả số ban đầu, bản sửa 10-K/A và số so sánh đã trình bày lại ở báo cáo năm sau. Lỗi này vừa làm sai câu trả lời, vừa đưa thông tin tương lai vào backtest.
- **Loại**: chưa nghiên cứu.
- **Bằng chứng**:
  - `reddy-2024-docfinqa` gắn mỗi câu hỏi với một tài liệu. `zhao-2026-pit-rag` lọc hồ sơ EDGAR theo thời điểm, nhưng toàn văn không nhắc 10-K/A hay số trình bày lại. `wang-2026-finauditing` kiểm tính nhất quán, không kiểm lựa chọn phiên bản.
  - Khảo sát look-ahead bias (preprint, arXiv 2612.13003) dẫn Crane et al. (2025): LLM hay lẫn số vĩ mô công bố lần đầu với số đã điều chỉnh. Đây là bằng chứng thứ cấp, tôi chưa đọc bài gốc.
  - Truy vấn phản chứng: "financial RAG restated figures amended 10-K/A version conflict as-of date retrieval benchmark"; "restated financial statements knowledge conflict RAG LLM original versus restated value as reported"; "point-in-time XBRL RAG benchmark superseded filing amendment 10-K/A".
- **Công trình gần nhất**: AuditFraudBench (preprint, arXiv 2606.08345) ghép hồ sơ gốc với hồ sơ trình bày lại, nhưng để phát hiện gian lận. Nó không đo việc chọn phiên bản theo ngày.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: khi kho có nhiều phiên bản, RAG trả số nào? Bộ lọc ngày nộp có đủ không, hay phải thêm quan hệ "thay thế" giữa các hồ sơ?
  - *Dữ liệu*: hồ sơ và XBRL company facts trên EDGAR, công khai. Mỗi fact có số hồ sơ và ngày nộp, nên dựng được nhãn tự động.
  - *Baseline*: BM25 và dense retrieval không lọc; lọc ngày nộp; lọc ngày cộng đồ thị phiên bản; đưa mọi phiên bản vào ngữ cảnh.
  - *Metric*: accuracy theo ngày T; tỷ lệ trả số chưa tồn tại tại T; tỷ lệ nêu rõ có nhiều phiên bản.
  - *Bác bỏ giả thuyết nếu*: chỉ lọc ngày nộp đã đưa tỷ lệ sai phiên bản xuống dưới 2%.
- **Khả thi**: trung bình - cao. Tính toán nhẹ, công sức nằm ở dựng dữ liệu. Phải tách trình bày lại thật với thay đổi phân loại hoặc lỗi gắn nhãn. Phần lớn 10-K/A không đổi số liệu, nên cần đếm số ca dùng được trước khi cam kết đề tài.
- **Độ tin cậy**: trung bình - cao. Ba truy vấn không ra phản chứng. Hướng temporal RAG đang đông, nên cần tra lại trước khi viết.

## G1.3 So các cách giảm look-ahead bias trên cùng mức rò rỉ biết trước

- **Khoảng trống**: ẩn danh, entity neutering, giải mã đối chiếu và mô hình point-in-time được đánh giá trên tác vụ và dữ liệu khác nhau. Chưa thấy phép so chung có **mức rò rỉ biết trước** để đo cùng lúc phần bias được bỏ và phần tín hiệu thật bị mất.
- **Loại**: chưa thực nghiệm. Đi kèm kết quả mâu thuẫn về độ lớn của bias.
- **Bằng chứng**:
  - `glasserman-2023-lookahead`: hiệu ứng phân tâm lớn hơn look-ahead. `he-2026-chrono`: bias khiêm tốn. `li-2026-fincad`: hiệu chỉnh lợi suất trong mẫu tới -67,1%.
  - `li-2026-fincad` thừa nhận không có ground truth phản thực tế để tách ký ức khỏi suy luận.
  - Anonymization and Information Loss (preprint, arXiv 2511.15364): ẩn danh làm mất thông tin thật, và mất mát này không do look-ahead bias.
  - Khảo sát 2612.13003 (preprint) nói khó so trực tiếp vì tác vụ, dữ liệu và mô hình khác nhau.
  - Truy vấn phản chứng: "comparison of look-ahead bias mitigation methods anonymization entity neutering chronologically consistent models contrastive decoding same dataset head-to-head"; "benchmark comparing debiasing methods lookahead bias LLM FinCAD ChronoGPT entity neutering unlearning".
- **Công trình gần nhất**: Lookahead Bias in LLMs: Measurement and Mitigation (preprint, arXiv 2612.05165) minh họa entity neutering và mô hình Chrono trên tin tức, có chạy ChronoBERT trên văn bản đã neuter. Bài không gồm giải mã đối chiếu và không chấm các cách trên cùng một thước đo.
- **Thực nghiệm đề xuất**:
  - *Ý chính*: dùng hai phiên bản ChronoGPT cùng kiến trúc. Bản có mốc trước sự kiện là "sạch", bản có mốc sau là "nhiễm". Chênh lệch giữa hai bản xấp xỉ mức rò rỉ. Áp từng cách sửa lên bản nhiễm rồi xem nó tiến về bản sạch bao nhiêu.
  - *Dữ liệu*: FNSPID (tin và giá cổ phiếu Mỹ) và FINSABER-V2-Data, đều có trên Hugging Face. ChronoBERT và ChronoGPT có các mốc từ 1999 đến 2024 tại `manelalab`. FinCAD có mã nguồn mở.
  - *Baseline*: không sửa; dặn mô hình "bỏ qua tương lai"; xóa tên; entity neutering; FinCAD.
  - *Metric*: phần rò rỉ được bỏ; phần tín hiệu bị mất trên giai đoạn cả hai bản đều chưa thấy; rank IC, có bootstrap theo ngày.
  - *Bác bỏ giả thuyết nếu*: thứ hạng các cách sửa không đổi giữa các tác vụ. Khi đó câu trả lời đơn giản là luôn dùng một cách.
- **Khả thi**: trung bình. ChronoGPT khoảng 1,5 tỷ tham số nên vừa GPU Colab; FinCAD mới được thử trên mô hình 7-14B, cần tự kiểm lại trên cỡ nhỏ. Rủi ro: tín hiệu lợi suất rất yếu, nên thêm tác vụ dễ rò rỉ hơn như hướng thay đổi lợi nhuận. Hai phiên bản còn khác nhau do ngẫu nhiên khi huấn luyện, nên cần nhiều cặp mốc.
- **Độ tin cậy**: trung bình - cao. Khảo sát tháng 12/2026 vẫn coi việc đo và giảm bias là câu hỏi mở. Lĩnh vực này ra bài mới rất nhanh.

## G1.4 Chặn lỗi sai cột, kỳ, đơn vị khi không có XBRL

- **Khoảng trống**: đã có hệ kiểm con số bằng fact XBRL. Chưa thấy đánh giá về bộ kiểm **chỉ dựa trên chính trang tài liệu**: buộc mô hình trích tiêu đề cột và câu nêu đơn vị rồi kiểm quan hệ giữa chúng. Đây là trường hợp của báo cáo không có XBRL.
- **Loại**: chưa thực nghiệm. Ý tưởng đã được đề xuất nhưng chưa có kiểm chứng.
- **Bằng chứng**:
  - Show Your Work (preprint, arXiv 2611.24990): 10 mô hình mở nhỏ, 1.000 câu hỏi. Có 16 đến 167 câu trên 1.000 sai giá trị mà vẫn qua mọi bước kiểm; 57% là lỗi thang đo hoặc đơn vị, 30% là sai kỳ hoặc sai cột. Phần thảo luận đề xuất đúng bộ kiểm trên và để cho nghiên cứu sau.
  - `long-2025-finlfqa` chấm dẫn nguồn nhưng không tách riêng loại lỗi này. `zhang-2025-faith` đo hallucination trên bảng, chưa đề xuất bộ kiểm.
  - Truy vấn phản chứng: "verify number column header units statement evidence attribution financial table LLM extraction wrong period wrong column scale error"; "LLM financial table extraction scale unit period error verification column header calibration XBRL constraint selective prediction"; "cell-level provenance financial document QA verify period and unit binding LLM".
- **Công trình gần nhất** (đã làm gap hẹp lại đáng kể):
  - VeriFin (preprint, arXiv 2608.10213) kiểm kỳ và đơn vị, biết từ chối, nhưng lấy fact XBRL làm nguồn đúng.
  - NumTrace (preprint, arXiv 2610.34887) chấm riêng "đúng số" và "đúng gắn kết", nhưng cần đáp án tham chiếu. Tác giả để bộ chứng nhận lúc chạy, không cần đáp án, cho bước sau.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: trích thêm tiêu đề và đơn vị có giảm lỗi lọt lưới mà không tăng quá nhiều câu bị từ chối không?
  - *Dữ liệu*: bộ Filing-Evidence, công khai trên Hugging Face. Dùng iXBRL chỉ để chấm, không cho mô hình thấy.
  - *Baseline*: chỉ trích nguyên văn; kiểm rồi thử lại; self-consistency; chế độ suy luận.
  - *Metric*: số câu sai mà vẫn qua kiểm trên 1.000 câu, độ phủ, đường risk-coverage.
  - *Bác bỏ giả thuyết nếu*: ở cùng độ phủ, số lỗi lọt lưới không giảm có ý nghĩa theo kiểm định McNemar so với chỉ trích nguyên văn.
- **Khả thi**: cao. Bài gốc chạy trên một RTX 4090 với mô hình 7-21B; trên Colab nên chọn mô hình 7-9B lượng tử hóa.
- **Độ tin cậy**: trung bình. Hướng này rất đông trong nửa cuối 2026 và dễ có bài trùng.

## G1.5 Ký ức của LLM ở thị trường ngoài Mỹ và tác động tới backtest

- **Khoảng trống**: chưa thấy nghiên cứu đo ở **cấp cổ phiếu, nhiều nước**, xem LLM nhớ lợi suất quá khứ tới đâu, thay đổi thế nào theo ngôn ngữ câu hỏi, và điều đó có làm backtest đẹp lên không.
- **Loại**: chưa thực nghiệm.
- **Bằng chứng**:
  - `he-2026-chrono`, `lopezlira-2026-chatgpt` và `li-2026-fincad` dùng tin hoặc cổ phiếu Mỹ. `xue-2026-temporal-leakage` có dữ liệu nghiêng về châu Âu nhưng nghiên cứu rò rỉ do cách chia tập, không phải ký ức của LLM.
  - RCRT (preprint, arXiv 2612.27852): cùng sai số trung vị 1,0 điểm cơ bản, một mô hình bám biến động ngắn hạn của lợi suất trái phiếu Mỹ (hệ số 0,65) nhưng không bám của Nhật (-0,03). Tác giả nêu rõ **chưa đo tác động tới dự báo hay giao dịch**.
  - Truy vấn phản chứng: "LLM memorization of stock prices non-US markets versus US language of prompt lookahead bias"; "LLM recall stock returns international markets memorization cross-country Chinese A-share"; "lookahead bias LLM stock prediction China OR Japan OR Korea OR Europe non-English".
- **Công trình gần nhất**: RCRT (preprint) có bốn nước nhưng chỉ có lợi suất trái phiếu 10 năm. The Memorization Problem (preprint, arXiv 2504.14765) đo khả năng nhớ, thấy mạnh hơn ở công ty nổi tiếng, nhưng không so giữa các nước ở cấp cổ phiếu.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: sau khi kiểm soát vốn hóa và lượng tin, ký ức có còn khác giữa các nước không? Hỏi bằng tiếng bản địa có gợi nhiều ký ức hơn không?
  - *Dữ liệu*: giá ngày từ nguồn miễn phí cho Mỹ, Nhật, Trung Quốc, Việt Nam. Cần kiểm chất lượng và điều kiện sử dụng, nhất là mã đã hủy niêm yết.
  - *Baseline*: đoán theo chỉ số thị trường; giai đoạn sau mốc kiến thức; tên công ty bị tráo.
  - *Metric*: accuracy về dấu lợi suất vượt trội so với thị trường; hiệu số Sharpe trước và sau mốc.
  - *Bác bỏ giả thuyết nếu*: hệ số "nước" và "ngôn ngữ" không khác 0 sau khi kiểm soát vốn hóa.
- **Khả thi**: trung bình. Suy luận rẻ, dữ liệu giá không đồng đều. Phần Việt Nam nên phối hợp với chủ đề 06.
- **Độ tin cậy**: trung bình. Chưa tra bằng tiếng Trung, Nhật, Hàn, nơi dễ có phản chứng nhất.

## G1.6 Văn bản do AI viết làm lệch điểm sentiment do LLM chấm

- **Khoảng trống**: doanh nghiệp đã dùng AI để viết công bố, còn nhà nghiên cứu dùng LLM để chấm chính các công bố đó. Chưa thấy thí nghiệm có kiểm soát đo điểm sentiment đổi bao nhiêu **khi giữ nguyên sự kiện và con số, chỉ đổi người viết từ người sang LLM**, và lệch có lớn hơn khi mô hình chấm trùng mô hình viết không.
- **Loại**: chưa nghiên cứu.
- **Bằng chứng**:
  - `blankespoor-2026-genai`: có dấu hiệu dùng AI ở cả năm loại công bố, tới 4,5% văn bản mới năm 2024, và hồ sơ dùng nhiều AI có đặc điểm ngôn ngữ khác hệ thống.
  - `lee-2026-summaries`: LLM viết lại có thể làm đổi quyết định dù nội dung vẫn hợp lý. `asaad-2026-analyst-prompt`: cùng bằng chứng, đổi khung thì đổi diễn giải.
  - Truy vấn phản chứng: "LLM-written corporate disclosures scored by LLM sentiment self-preference bias AI-generated earnings press release"; "AI-generated 10-K MD&A text effect on LLM or FinBERT tone score LLM rewriting raises sentiment".
- **Công trình gần nhất**: Papadopoulos et al. (Findings of EMNLP 2026, DOI 10.18653/2026.findings-emnlp.1257, đọc abstract) dùng LLM viết lại câu để bỏ từ gây thiên lệch và thấy phân loại sentiment tốt hơn. Bài không đo độ lệch do văn phong AI hay do trùng mô hình.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: viết lại trung tính bằng LLM có làm điểm dịch lên không? Độ lệch có đủ để đổi thứ hạng danh mục không?
  - *Dữ liệu*: MD&A và thông cáo lợi nhuận (phụ lục 8-K) trên EDGAR trước cuối 2022, tức gần như chắc do người viết.
  - *Thiết kế*: ma trận mô hình viết × mô hình chấm, ba mô hình mỗi chiều. Kiểm con số và mệnh đề sau khi viết lại.
  - *Baseline*: từ điển Loughran-McDonald, FinBERT, bản diễn đạt lại bởi người trên mẫu nhỏ.
  - *Metric*: chênh lệch điểm ghép cặp, tương quan hạng, phần chênh thêm ở ô viết trùng chấm.
  - *Bác bỏ giả thuyết nếu*: chênh lệch chuẩn hóa dưới 0,1 độ lệch chuẩn ở mọi cặp mô hình.
- **Khả thi**: cao. Dữ liệu công khai, chạy được bằng mô hình mở nhỏ. Khó nhất là bảo đảm bản viết lại không đổi nghĩa.
- **Độ tin cậy**: trung bình. Hiệu ứng LLM ưu ái văn bản của chính nó đã được bàn nhiều ngoài tài chính; phần mới chỉ là đo hậu quả với thước đo tài chính. Mới có hai truy vấn.

## G1.7 Đổi LLM thì kết luận hồi quy có đổi không, và sửa được không

- **Khoảng trống**: các nghiên cứu trái nhau về việc nhiễu của LLM có làm đổi kết luận không. Chưa thấy thử nghiệm trên construct tài chính xem **một mẫu nhỏ do người gán nhãn** có đưa hệ số hồi quy của các LLM khác nhau về cùng một kết luận không, và cần bao nhiêu nhãn.
- **Loại**: kết quả mâu thuẫn.
- **Bằng chứng**:
  - Một phía: Wang & Wang (preprint, arXiv 2503.16974) chạy lặp cùng mô hình và thấy suy luận thống kê phía sau vẫn ổn định.
  - Phía kia: Same Text, Different Numbers (preprint, arXiv 2609.31013), 7 LLM, 1.946 earnings call, tương quan hạng trung bình chỉ 0,52, hệ số có thể đổi dấu. Coqueret et al. (preprint, arXiv 2607.24372) cho thấy chạy lại 200 lần cùng một mô hình cũng làm t-statistic dao động rộng.
  - `dekok-2025-textual` yêu cầu kiểm construct validity nhưng chỉ minh họa trên một construct.
  - Truy vấn phản chứng: "correcting LLM annotation errors downstream regression finance prediction-powered inference design-based supervised learning earnings calls"; "LLM generated variables finance ensemble providers validation sample human labels correct bias coefficient earnings call".
- **Công trình gần nhất**: Large Language Models: An Applied Econometric Framework (preprint, arXiv 2412.07031) đã đưa ra khung mẫu kiểm định và có ứng dụng trên tiêu đề tin tài chính. Phần còn lại là so nhiều LLM trên nhiều construct của earnings call và đo chi phí gán nhãn.
- **Thực nghiệm đề xuất**: chọn hai construct có nhãn khách quan hơn, ví dụ câu không trả lời và tuyên bố có con số. So ước lượng thô, trung bình nhiều LLM, và ước lượng hiệu chỉnh với 50, 100, 200, 400 nhãn. *Metric*: tỷ lệ cặp LLM trùng dấu và trùng mức ý nghĩa, độ phủ khoảng tin cậy. *Bác bỏ giả thuyết nếu* trung bình nhiều LLM đã đạt mức đồng thuận ngang ước lượng hiệu chỉnh.
- **Khả thi**: trung bình. Transcript có bản quyền là trở ngại chính, có thể thay bằng văn bản EDGAR. Cần ít nhất hai người gán nhãn hiểu tài chính.
- **Độ tin cậy**: trung bình - thấp. Lý thuyết đã có, nên đóng góp chủ yếu là thực nghiệm.

## G1.8 Benchmark giao dịch trực tiếp có đủ dài để xếp hạng mô hình không

- **Khoảng trống**: benchmark trực tiếp tránh được nhiễm dữ liệu nhưng cửa sổ rất ngắn. Chưa thấy nghiên cứu báo cáo **chênh lệch Sharpe nhỏ nhất phát hiện được giữa hai LLM**, khi tính cả nhiễu thị trường và nhiễu giữa các lần chạy.
- **Loại**: chưa thực nghiệm.
- **Bằng chứng**:
  - `zhang-2026-alphaforge`: phương sai giữa các lần chạy rất lớn cả khi giải mã tất định. `li-2026-finsaber`: lợi thế mất đi khi đánh giá dài và rộng hơn. `duan-2026-tradelens`: chẩn đoán nguồn lãi và chi phí, không phân tích công suất thống kê.
  - SortinoStreet (preprint, arXiv 2612.36412): phần giao dịch giấy trực tiếp chỉ có 15 phiên và không lặp lại được.
  - *Phép tính của tôi, không phải kết quả trích*: nếu lợi suất ngày độc lập, sai số chuẩn của Sharpe năm hóa xấp xỉ căn bậc hai của 252/T. Với T = 15 phiên, con số này khoảng 4,1, lớn hơn hầu hết chênh lệch đáng quan tâm.
  - Truy vấn phản chứng: "LLM trading agent run-to-run variance statistical power number of seeds significance Sharpe multiple testing"; "LLM trading agents evaluation minimum detectable OR power analysis OR deflated Sharpe ratio OR probability of backtest overfitting".
- **Công trình gần nhất**: Gencay (preprint, arXiv 2608.27734) dùng Deflated Sharpe Ratio và nêu một chiến lược có Sharpe thật 0,6 cần khoảng 11 năm để đạt t ≈ 2. Bài xét chiến lược do LLM tìm ra, chưa xét việc xếp hạng nhiều LLM chạy cùng cửa sổ.
- **Thực nghiệm đề xuất**: dùng nhật ký giao dịch công khai của các benchmark trực tiếp. Tính sai số chuẩn ghép cặp (cùng ngày, cùng thị trường), tách phương sai theo ngày, mô hình, lần chạy, rồi tính số phiên cần có. *Baseline*: xếp hạng ngẫu nhiên, mua và giữ. *Metric*: độ ổn định thứ hạng khi bootstrap theo khối, chênh lệch nhỏ nhất phát hiện được ở công suất 80%. *Bác bỏ giả thuyết nếu* ít nhất nửa số cặp mô hình tách được ở mức 5% sau hiệu chỉnh nhiều kiểm định.
- **Khả thi**: cao về tính toán, gần như chỉ cần CPU. Phụ thuộc việc benchmark có công bố lợi suất theo ngày; **tôi chưa kiểm điều này**.
- **Độ tin cậy**: trung bình - thấp. Phần nền thống kê đã biết từ lâu, và Gencay đã làm một phần lớn.

---

## Đã xét và loại

| Ý tưởng | Lý do loại |
|---|---|
| Chia tập ngẫu nhiên thổi phồng kết quả dự báo từ tin tức | `xue-2026-temporal-leakage` đã kiểm trên 16 tổ hợp mô hình |
| Transcript có thêm thông tin ngoài danh tính công ty không | `yu-2025-same-company` đã trả lời cho biến động sau earnings |
| Tấn công tiêu đề tin bằng ký tự ẩn và cách phòng cơ bản | `rizvani-2026-adversarial` đã đo thiệt hại và thử bộ làm sạch ký tự |
| Bộ phát hiện hallucination cho RAG nhiều lượt ngoài tiếng Anh | `cho-2026-kfinhallu` đã làm cho tiếng Hàn; đổi ngôn ngữ thì đóng góp mới nhỏ |
| Lợi thế của agent LLM có bền khi mở rộng thời gian và số mã | `li-2026-finsaber` đã trả lời là phần lớn không bền |

## Preprint hay được trích nhưng không có trong danh mục

- BloombergGPT (preprint, arXiv 2303.17564) và FinanceBench (preprint, arXiv 2311.11944): tôi chỉ xác nhận được bản arXiv.
- FinGPT (preprint, arXiv 2306.06031): bản ghi arXiv ghi là trình bày tại một symposium của IJCAI 2023; tôi không tìm bản kỷ yếu.
- **Cẩn thận**: Financial Statement Analysis with Large Language Models (Kim et al., preprint, arXiv 2407.17866). Bản ghi arXiv hiện nói tác giả **tạm rút bài** vì phát hiện dữ liệu và phân tích không nhất quán khi tái lập. Không nên dựa vào kết quả của bài này.
