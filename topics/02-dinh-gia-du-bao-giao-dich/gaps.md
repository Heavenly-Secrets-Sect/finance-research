# Khoảng trống: định giá, dự báo và giao dịch

Ngày tra cứu: 2026-12-25. Nguồn tra: tìm kiếm web, Crossref, arXiv, trang nhà xuất bản.

Cách đọc:

- Gap được xếp theo độ ưu tiên cho học viên cao học ngành máy tính, có GPU Colab hoặc Kaggle.
- "Chưa thấy" chỉ có nghĩa là chưa thấy trong phạm vi các truy vấn đã ghi. Nó không chứng minh là chưa ai làm.
- Key trong dấu `...` trỏ tới `papers.json`. Preprint và working paper chỉ dùng làm phản chứng hoặc công trình gần nhất, và luôn có nhãn.
- Tiêu chí bác bỏ và quy mô thực nghiệm là đề xuất của người viết, chưa chạy thử.

| Mã | Tóm tắt | Loại | Khả thi | Độ tin cậy |
|---|---|---|---|---|
| G2.1 | Deep hedging dạng no-trade band trên báo giá quyền chọn thật | chưa thực nghiệm | tốt | trung bình-cao |
| G2.3 | DFL so với hai bước cộng lớp thực thi, cùng turnover | chưa thực nghiệm | tốt | trung bình |
| G2.4 | Kiểm toán virtue of complexity ngoài cổ phiếu Mỹ | kết quả mâu thuẫn | rất tốt | trung bình |
| G2.5 | Deep learning so với mô hình đơn giản trên LOB, sau phí | chưa thực nghiệm | khá | trung bình |
| G2.6 | Tách nhiễu seed khỏi nhiễu thiết kế trong ML định giá | chưa thực nghiệm | khá | trung bình-thấp |
| G2.7 | DSR và PBO khi các lần thử deep learning có tương quan | chưa thực nghiệm | rất tốt | trung bình-thấp |
| G2.8 | Điểm LOB-Bench có dự báo được chất lượng chính sách RL không | chưa thực nghiệm | khó | trung bình-thấp |
| G2.2 | FinCast và crypto so với HAR (đã thu hẹp) | chưa thực nghiệm | tốt | thấp |

## G2.1. Deep hedging có no-trade band trên báo giá quyền chọn thật

- **Khoảng trống**: Chưa thấy nghiên cứu nào đánh giá mạng no-transaction band trên báo giá quyền chọn thật, với đủ ba điều kiện: so với luật cổ điển có tính chi phí (Whalley-Wilmott, Leland), chạy nhiều seed, và có khoảng tin cậy theo ngày.
- **Loại**: `chưa thực nghiệm`. Kiến trúc đã có, còn thiếu kiểm chứng trên dữ liệu thật.
- **Bằng chứng**:
  - `imaki-2023-notransaction` đề xuất kiến trúc nhưng chỉ kiểm chứng trên mô phỏng.
  - `mikkila-2023-empirical` và `egebjerg-2026-0dte` dùng quyền chọn thật. Egebjerg chỉ so với delta Black-Scholes. Abstract của Mikkilä cũng chỉ nêu mốc này.
  - `braganca-2026-band` dùng hành động dạng band với 5 seed. Chưa xác nhận được dữ liệu là thật hay mô phỏng.
  - `he-2025-adversarial` cho thấy deep hedging dễ hỏng khi phân phối lệch nhẹ. Vì vậy kết quả mô phỏng chưa đủ.
  - Truy vấn: "deep hedging real option data no-trade band network empirical S&P 500 options transaction costs benchmark Whalley-Wilmott 2025 2026"; "no-transaction band network deep hedging empirical test real options market data Deribit SPX 2026"; "Deribit bitcoin options deep hedging gating trade no-trade architecture learned threshold real data 2026 paper"; "deep hedging recurrent no-transaction band real S&P 500 option quotes underperform classical benchmark".
- **Công trình gần nhất**:
  - Kumar, arXiv 2608.29025 (preprint): quyền chọn BTC trên Deribit 2020-2024, 11.546 episode kiểm tra. LSTM và mạng feed-forward không thắng benchmark cổ điển nào. Whalley-Wilmott tiết kiệm 1,79 USD mỗi episode so với delta. Tác giả để kiến trúc gating cho nghiên cứu sau. Mẫu kiểm tra chỉ có 16 ngày.
  - Sakuma, arXiv 2607.25258 (preprint): so mạng band với luật cổ điển trên 3 seed, nhưng trong khung mô phỏng.
  - Arzel và Lehdili, arXiv 2603.29994 (preprint): kết hợp Whalley-Wilmott với mạng band, cũng chỉ mô phỏng.
  - François, arXiv 2504.06208 (preprint): vùng không giao dịch tự xuất hiện, backtest so với delta-gamma.
- **Thực nghiệm đề xuất**:
  - Câu hỏi: cấu trúc band có giúp deep hedging thắng Whalley-Wilmott trên báo giá thật không?
  - Dữ liệu: Tardis.dev cho tải miễn phí `options_chain` của Deribit vào ngày đầu mỗi tháng. Đã kiểm tra một file trả về HTTP 200, nặng khoảng 2,87 GB. Huấn luyện trước trên Heston, tinh chỉnh và kiểm tra trên ngày thật, chia theo thời gian.
  - Baseline: delta Black-Scholes, Leland, Whalley-Wilmott, mạng feed-forward, LSTM.
  - Metric: CVaR của PnL, độ lệch chuẩn, PnL trung bình, turnover. Dùng ít nhất 10 seed và block bootstrap theo ngày.
  - Bác bỏ: nếu khoảng tin cậy 95% của chênh lệch CVaR (band trừ Whalley-Wilmott) chứa 0 ở mọi mức chi phí, giả thuyết "band giúp thắng" không được ủng hộ.
- **Khả thi**: tốt. Mạng nhỏ, một GPU miễn phí là đủ. Khó khăn là file lớn, cần đọc theo luồng. Số ngày độc lập ít, nên lực kiểm định thấp. Báo giá SPX lịch sử phải trả phí.
- **Độ tin cậy của gap**: trung bình-cao. Nhiều nguồn cùng chỉ về một chỗ thiếu, và một preprint 2026 nêu đúng hướng này là việc tương lai. Rủi ro: có thể có bản tiếp theo của chính tác giả đó.

## G2.2. FinCast và thị trường ngoài Trung Quốc so với HAR (đã thu hẹp)

> **Đã thu hẹp ngày 2026-12-25.** Bản đầu của gap này là "chưa ai đánh giá độc lập Kronos so với HAR trên nhiều tài sản". `zhong-2026-kronos-volatility` đã làm điều đó và kết luận Kronos thua. Không nên chọn lại câu hỏi này.

- **Khoảng trống còn lại**: chưa thấy đánh giá độc lập FinCast cho realized volatility theo ngày, và chưa thấy kiểm tra Kronos trên crypto chỉ với dữ liệu sau mốc cắt huấn luyện (6/2024).
- **Loại**: `chưa thực nghiệm`.
- **Bằng chứng**:
  - `zhong-2026-kronos-volatility`: khoảng 5.000 cổ phiếu Trung Quốc, 2023–2025; HAR-RV và họ GARCH đứng đầu theo model confidence set.
  - `shi-2026-kronos` chỉ so biến động với ARCH/GARCH. `zhu-2025-fincast` không có benchmark HAR trong phần toàn văn đã dò theo từ khóa.
  - `chassot-2026-hard`, `suarez-2026-tsfm`: HAR ước lượng tốt là baseline khó vượt.
  - Truy vấn: "Kronos K-line foundation model realized volatility HAR benchmark independent evaluation 2026"; "finance-specific time series foundation model FinCast Kronos versus HAR GARCH volatility forecasting cryptocurrency replication"; "Kronos foundation model daily volatility forecasting HAR-RV EWMA comparison stocks out-of-sample after June 2024 arXiv 2026".
- **Công trình gần nhất**: `zhong-2026-kronos-volatility`; arXiv 2611.12141 (preprint, Kronos-small trên NQ và ES trong ngày); Brini, arXiv 2607.05291 (preprint, 9 mô hình tổng quát trên 50 tài sản); KiT, arXiv 2609.34507 (preprint, so với GARCH, không có HAR).
- **Thực nghiệm đề xuất**: dùng nến 5 phút của Binance (data.binance.vision, công khai) từ 7/2024. So FinCast và Kronos với log-HAR, HAR rolling window, HAR theo QLIKE, EWMA. Metric: QLIKE, Diebold-Mariano, model confidence set, encompassing test. *Bác bỏ* giả thuyết có thêm thông tin nếu mô hình không có trọng số ý nghĩa khi ghép với HAR.
- **Khả thi**: tốt, một GPU miễn phí là đủ.
- **Độ tin cậy của gap**: thấp. Kết quả nhiều khả năng lại là "không hơn HAR", nên đóng góp nhỏ. Hợp làm bài tập môn học hơn là paper.

## G2.3. DFL so với quy trình hai bước có lớp thực thi, ở cùng turnover

- **Khoảng trống**: Chưa thấy so sánh decision-focused learning (DFL) với quy trình dự báo rồi tối ưu cộng một lớp thực thi đơn giản, khi hai bên được chỉnh về cùng mức turnover và cùng chi phí.
- **Loại**: `chưa thực nghiệm`.
- **Bằng chứng**:
  - `lee-2025-return` và `jeon-2026-tangent` thiếu ràng buộc turnover hoặc chi phí. `kim-2025-covariance` để lợi nhuận và Sharpe ngoài phạm vi.
  - `li-2026-smart` cho thấy lớp thực thi tách rời có thể đủ tốt. `jensen-2026-implementable` cho thấy học có chi phí giúp nhiều. Hai hướng này chưa thấy được đặt cạnh nhau.
  - Truy vấn: "decision-focused learning portfolio optimization versus predict-then-optimize same turnover transaction costs partial adjustment comparison 2026"; "end-to-end portfolio learning benefit disappears after transaction costs no-trade rule baseline predict-then-optimize shrinkage replication critique decision-focused".
- **Công trình gần nhất**:
  - IPMO, arXiv 2512.11273 (preprint): 100 seed, chi phí 2 bps, DFL có lợi nhuận ròng và Sharpe cao hơn hai bước. Turnover thực tế của hai bên vẫn khác nhau (ví dụ 0,0740 so với 0,0862 ở CNN-LSTM).
  - arXiv 2605.01176 (preprint): smart predict-then-optimize làm turnover cao quá mức, partial adjustment giảm được nhiều. Tác giả nêu việc so sánh hậu xử lý với huấn luyện end-to-end là hướng tương lai.
  - arXiv 2601.04062 (preprint): thử trên ETF 2015-2025, có phí.
- **Thực nghiệm đề xuất**:
  - Câu hỏi: lợi thế của DFL đến từ dự báo tốt hơn cho quyết định, hay chỉ từ khác biệt về turnover?
  - Dữ liệu: giá ngày của ETF và danh mục ngành trong thư viện Kenneth French, công khai.
  - Baseline: 1/N, minimum variance có shrinkage, hai bước, hai bước cộng partial adjustment, hai bước cộng no-trade band.
  - Metric: Sharpe ròng, certainty equivalent, maximum drawdown theo từng mức turnover và chi phí 2, 5, 10, 20 bps; nhiều seed; block bootstrap.
  - Bác bỏ: nếu DFL không cao hơn đường Sharpe-turnover của hai bước cộng lớp thực thi, lợi thế riêng của DFL không được ủng hộ.
- **Khả thi**: tốt với vài chục tài sản. Khó hơn ở vài trăm tài sản vì lớp tối ưu khả vi tốn thời gian.
- **Độ tin cậy của gap**: trung bình. Các preprint đã phủ từng phần, nên đóng góp nằm ở thiết kế so sánh công bằng.

## G2.4. Kiểm toán virtue of complexity ngoài cổ phiếu Mỹ

- **Khoảng trống**: Chưa thấy kiểm toán độc lập, trên nhiều quốc gia và lớp tài sản, dùng đồng thời các đối chứng mà phe phản biện nêu: momentum định thời theo biến động, kernel ridge chính xác, có hoặc không có intercept, cách chuẩn hóa, và chi phí.
- **Loại**: `kết quả mâu thuẫn`.
- **Bằng chứng**:
  - `kelly-2024-virtue` ủng hộ mô hình phức tạp trên thị trường Mỹ.
  - `elmore-2026-complexity` và `tasitsiomi-2026-effective` phản biện, cũng trên dữ liệu Mỹ.
  - Truy vấn: "virtue of complexity transaction costs international emerging markets random Fourier features"; "virtue of complexity international equity markets random Fourier features country market return timing replication volatility-timed momentum"; "Kelly Malamud Zhou complexity market timing global stock indices emerging markets kernel ridge momentum benchmark 2026"; "replication Virtue of Complexity Everywhere critique intercept standardization momentum".
- **Công trình gần nhất**:
  - "The Virtue of Complexity Everywhere", SSRN 4171581 (working paper): nhóm đề xuất đã báo cáo kết quả ở cổ phiếu quốc tế, trái phiếu, hàng hóa, tiền tệ và lãi suất. Vì vậy gap là **kiểm toán độc lập**, không phải "chưa ai thử ngoài Mỹ".
  - Kılıç, FEDS 2025-089 (working paper): 8 cặp tiền với USD. Kết quả không giữ được khi thêm intercept.
  - Nagel, NBER w34104 (working paper) và Fallahgoul, arXiv 2506.03780 (preprint): phản biện về momentum và chuẩn hóa.
  - Kelly và Malamud, SSRN 5346842 (working paper): bài trả lời.
- **Thực nghiệm đề xuất**:
  - Câu hỏi: sau khi kiểm soát momentum định thời theo biến động, RFF còn alpha ngoài Mỹ không?
  - Dữ liệu: factor theo quốc gia của Jensen, Kelly và Pedersen tại jkpfactors.com (trang mở được, chưa thử tải bộ dữ liệu đầy đủ); biến Goyal-Welch cho phần đối chiếu với Mỹ.
  - Baseline: trung bình lịch sử, momentum định thời theo biến động, ridge tuyến tính, kernel ridge chính xác.
  - Metric: Sharpe, alpha so với momentum, R² ngoài mẫu, kết quả ròng; hiệu chỉnh kiểm định bội theo quốc gia.
  - Bác bỏ: nếu alpha của RFF so với các baseline không khác 0 sau hiệu chỉnh, luận điểm "phức tạp là tốt" không được ủng hộ trong mẫu này.
- **Khả thi**: rất tốt. CPU là đủ. Biến dự báo theo từng quốc gia có thể thiếu.
- **Độ tin cậy của gap**: trung bình. Chủ đề đang tranh luận sôi nổi, dễ có bài mới.

## G2.5. Deep learning so với mô hình đơn giản trên LOB, tính sau phí

- **Khoảng trống**: Chưa thấy so sánh deep learning với mô hình đơn giản trên nhiều tài sản và nhiều ngày, đo bằng PnL sau phí taker và spread, có suy luận thống kê theo ngày.
- **Loại**: `chưa thực nghiệm`.
- **Bằng chứng**:
  - `prata-2024-lobcast`: mô hình giảm mạnh trên dữ liệu mới, nhưng mỗi bộ chỉ 10 ngày.
  - `briola-2025-deep`: dự báo tốt không đồng nghĩa với tín hiệu dùng được, và không có mô phỏng giao dịch.
  - `lucchese-2024-shortterm`: đo khả năng dự báo, không phải lợi nhuận sau phí.
  - Truy vấn: "limit order book deep learning forecasting profitability after transaction fees generalization"; "limit order book deep learning net of fees trading simulation cryptocurrency perpetual DeepLOB TLOB logistic regression taker fee statistical significance 2026"; "deep learning limit order book cryptocurrency backtest after fees many assets walk-forward".
- **Công trình gần nhất**:
  - Bieganowski và Ślepaczuk, arXiv 2602.00776 (preprint): CatBoost trên 5 hợp đồng Binance 2022-2025, backtest taker có phí. Không so với deep learning.
  - Wang, arXiv 2506.05764 (preprint): mô hình đơn giản ngang mô hình sâu, nhưng chỉ một ngày giao dịch.
  - TLOB, arXiv 2502.15757 (preprint): nhãn tính theo spread làm hiệu quả giảm, tác giả kêu gọi phân tích lợi nhuận.
- **Thực nghiệm đề xuất**:
  - Câu hỏi: phần F1 tăng thêm của deep learning có chuyển thành PnL ròng không?
  - Dữ liệu: `book_snapshot_25` của Binance futures trên Tardis.dev, miễn phí ngày đầu mỗi tháng (đã kiểm tra một file, khoảng 72 MB cho BTCUSDT). Ví dụ 10 tài sản và 24 ngày. FI-2010 để đối chiếu.
  - Baseline: logistic regression, order flow imbalance, gradient boosting; đối thủ là DeepLOB và TLOB.
  - Metric: F1, PnL ròng mỗi giao dịch, độ trễ giả định; bootstrap theo ngày và hiệu chỉnh kiểm định bội.
  - Bác bỏ: nếu chênh lệch PnL ròng giữa deep learning và gradient boosting không khác 0, lợi thế kinh tế không được ủng hộ.
- **Khả thi**: khá. Dữ liệu nhiều nhưng xử lý được theo từng ngày. Ngày đầu tháng có thể không đại diện.
- **Độ tin cậy của gap**: trung bình. Các mảnh riêng đã có, chưa thấy ai ghép đủ.

## G2.6. Tách nhiễu seed khỏi nhiễu thiết kế trong ML định giá tài sản

- **Khoảng trống**: Chưa thấy phân rã phương sai rõ ràng giữa seed huấn luyện, lựa chọn thiết kế và tương tác của chúng, nhất là ngoài thị trường Mỹ.
- **Loại**: `chưa thực nghiệm`.
- **Bằng chứng**:
  - `lalwani-2025-design`, `soebhag-2024-sorts` và `fieberg-2024-crypto` đo nhiễu do thiết kế. Abstract của cả ba không nêu phần nhiễu do seed.
  - Truy vấn: "random seed variance neural network stock return prediction non-standard error"; "machine learning stock return prediction non-standard errors design choices model uncertainty random seed replication 2025 2026"; "non-standard errors machine learning stock returns emerging markets OR international design choices 2026 multiverse".
- **Công trình gần nhất**:
  - Chen, Hanauer và Kalsbach, SSRN 5031755 (working paper): 1.056 mô hình, non-standard error lớn hơn standard error 59%.
  - Coqueret, arXiv 2401.08606 (preprint).
  - Cakici et al., "Lost in the multiverse", Journal of Banking and Finance 2026, DOI 10.1016/j.jbankfin.2026.107775: 15 predictor cấp quốc gia, tới 13.824 cách triển khai; kết quả rất dễ đổi theo thiết kế, nhất là nguồn dữ liệu. Mới đọc tóm tắt, chưa thấy nhắc nhiễu seed. **Phần "nhiễu thiết kế ngoài Mỹ" vì vậy đã có người làm**, chỉ còn phần seed.
- **Thực nghiệm đề xuất**:
  - Câu hỏi: seed chiếm bao nhiêu phần phương sai của Sharpe so với lựa chọn thiết kế?
  - Dữ liệu: crypto công khai, hoặc danh mục factor theo quốc gia. CRSP không miễn phí.
  - Baseline: ridge và elastic net (không có nhiễu seed); ensemble 1, 5, 10, 20 seed.
  - Metric: tỷ lệ phương sai theo ANOVA hoặc mô hình hỗn hợp, độ ổn định thứ hạng mô hình.
  - Bác bỏ: nếu seed và tương tác chiếm dưới 5% phương sai, nhiễu seed không đáng lo trong mẫu này.
- **Khả thi**: khá. Mạng nhỏ, nhưng số lần chạy lớn (seed nhân thiết kế).
- **Độ tin cậy của gap**: trung bình-thấp. Hai công trình gần nhất chưa đọc đầy đủ.

## G2.7. DSR và PBO khi các lần thử deep learning có tương quan

- **Khoảng trống**: Chưa thấy kiểm tra độ chuẩn và lực kiểm định của các biến thể deflated Sharpe ratio (L, LS, EO) và PBO khi có tín hiệu thật được cài sẵn, và các lần thử là lượt dò siêu tham số deep learning tương quan với nhau.
- **Loại**: `chưa thực nghiệm`.
- **Bằng chứng**:
  - `lopezdeprado-2026-dsr` đưa ra khung mới. `arian-2024-backtest` so các cách chia dữ liệu trên mô phỏng. Abstract của hai bài không nêu trường hợp trên.
  - Truy vấn: "effective number of trials deflated Sharpe ratio correlated machine learning hyperparameter trials calibration power simulation 2026"; "injected signal synthetic backtest evaluate deflated Sharpe ratio probability of backtest overfitting neural network hyperparameter sweep false discovery power".
- **Công trình gần nhất**:
  - arXiv 2610.07701 (preprint): dùng tín hiệu cài sẵn để kiểm tra cổng chọn mô hình; tỷ lệ chấp nhận giảm còn 1-7%.
  - arXiv 2611.14539 (preprint): 100 lần thử chỉ tương đương 6-8 luồng độc lập.
  - MinervaScore, arXiv 2608.23808 (preprint): AUROC 0,989 trên dữ liệu tổng hợp, nhưng tương quan Spearman với kết quả tương lai trên dữ liệu thật chỉ 0,013.
- **Thực nghiệm đề xuất**:
  - Câu hỏi: ước lượng số lần thử hiệu dụng nào giữ được sai lầm loại I ở mức danh nghĩa mà vẫn còn lực?
  - Dữ liệu: chuỗi tổng hợp có tín hiệu biết trước, và lợi nhuận thật được hoán vị khối rồi cộng tín hiệu.
  - Baseline: Sharpe không hiệu chỉnh, DSR với số lần thử thô, DSR với số cụm, PBO, SPA test.
  - Metric: sai lầm loại I, lực kiểm định, calibration, theo mức tương quan và độ dày đuôi.
  - Bác bỏ: nếu DSR với số lần thử thô đã đạt sai lầm loại I từ 4% đến 6% và lực không kém, việc hiệu chỉnh tương quan là không cần.
- **Khả thi**: rất tốt. Phần lớn là mô phỏng, cộng mạng nhỏ.
- **Độ tin cậy của gap**: trung bình-thấp. Ba preprint cuối 2026 đã đến rất gần.

## G2.8. Điểm LOB-Bench có dự báo được chất lượng chính sách RL không

- **Khoảng trống**: Chưa thấy nghiên cứu nào dùng nhiều mô hình sinh LOB để đo quan hệ giữa điểm giống thật và kết quả của chính sách RL khi chuyển sang dữ liệu lịch sử chưa thấy.
- **Loại**: `chưa thực nghiệm`.
- **Bằng chứng**:
  - `nagy-2025-lobbench` đo độ giống thống kê và thử dữ liệu sinh cho một bài dự báo giá, không phải cho chính sách RL. `carr-2026-interventional` cho thấy mô hình sinh có thể không phản ứng với lệnh nhỏ.
  - `mohl-2025-jaxmarl` huấn luyện market maker trên môi trường dựng từ dữ liệu LOB, và chính sách vẫn lỗ.
  - Truy vấn: "train reinforcement learning execution agent in generative limit order book simulator transfer to historical data sim-to-real gap 2026"; "reinforcement learning market making or execution policy trained in learned generative order book model"; "ICAIF 2026 generative limit order book downstream utility training RL agents".
- **Công trình gần nhất**:
  - DigMA, arXiv 2408.12991 (preprint): huấn luyện tác tử A2C trong môi trường sinh, rồi kiểm tra trên replay dữ liệu thật ngoài mẫu của Trung Quốc. Bài này đã làm bước chuyển sang dữ liệu thật. Phần còn thiếu là quan hệ giữa điểm fidelity và kết quả trên nhiều mô hình sinh.
  - Hashimoto, arXiv 2608.20842 (preprint): độ giống thật không dự báo nhất quán hiệu quả hedging. Bài xét deep hedging, không xét LOB.
- **Thực nghiệm đề xuất**:
  - Câu hỏi: xếp hạng mô hình sinh theo LOB-Bench có trùng với xếp hạng theo kết quả chính sách không?
  - Dữ liệu: LOBSTER đầy đủ phải trả phí. Có thể dùng order book crypto mẫu miễn phí, nhưng phải chuyển định dạng.
  - Baseline: replay lịch sử, mô hình Poisson hoặc queue-reactive, mô hình tự hồi quy nhỏ; chính sách TWAP.
  - Metric: implementation shortfall trên dữ liệu thật, tương quan hạng Kendall với điểm LOB-Bench và điểm phản ứng can thiệp.
  - Bác bỏ: nếu khoảng tin cậy của tương quan hạng chứa 0, chưa có bằng chứng điểm fidelity dự báo được giá trị sử dụng.
- **Khả thi**: khó cho một học viên. Phải huấn luyện nhiều mô hình sinh và nhiều seed RL. Replay cũng không phản ánh market impact. Cần ít nhất 6-8 mô hình sinh thì tương quan hạng mới có ý nghĩa.
- **Độ tin cậy của gap**: trung bình-thấp. DigMA đã làm một phần quan trọng.

## Ý tưởng đã loại

| Ý tưởng | Lý do loại |
|---|---|
| Foundation model tổng quát chưa được thử trên realized volatility | Đã có `suarez-2026-tsfm` và Brini, arXiv 2607.05291 (preprint) |
| Chưa ai xét look-ahead bias của foundation model chuỗi thời gian | Đã có arXiv 2609.20554, 2605.26161 và 2510.13654 (đều là preprint) |
| RL danh mục chưa được đánh giá nhiều seed | Đã có `guo-2026-training` và arXiv 2611.35631 (preprint) |
| Foundation model có sẵn chưa được thử cho lợi nhuận chỉ số | Đã có `laniewski-2025-chronos` và arXiv 2511.18578 (preprint) |
