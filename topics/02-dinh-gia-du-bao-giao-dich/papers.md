# Danh mục paper: Định giá tài sản, dự báo và giao dịch

Sinh từ `papers.json` bằng `scripts/build_tables.py`. Không sửa tay.

## 2026 (14)

### [The Deflated Sharpe Ratio: A Unified Framework for Search-Adjusted Performance Inference](https://doi.org/10.3905/jpm.2026.070)

`lopezdeprado-2026-dsr` · López de Prado et al. · *Journal of Portfolio Management* · journal · Backtest overfitting · đã đọc: abstract

- **Phương pháp:** Khung thống nhất cho deflated Sharpe ratio với ba biến thể L, LS và EO.
- **Dữ liệu:** không rõ
- **Kết quả:** Hình dạng đuôi phân phối làm thay đổi cả độ lớn lẫn chiều của sai lệch khi hiệu chỉnh.
- **Hạn chế:** Abstract không nêu kiểm tra trên lượt dò siêu tham số deep learning có tương quan.

### [Machine Learning and the Implementable Efficient Frontier](https://doi.org/10.1093/rfs/hhag022)

`jensen-2026-implementable` · Jensen et al. · *Review of Financial Studies* · journal · Chi phí giao dịch · đã đọc: abstract

- **Phương pháp:** Học trực tiếp trọng số danh mục với hàm mục tiêu có chi phí giao dịch.
- **Dữ liệu:** Cổ phiếu; ngoài mẫu 1981-2020 theo slide của tác giả.
- **Kết quả:** ML không biết chi phí cho lợi nhuận ròng kém. Đưa chi phí vào mục tiêu học cho đường biên hiệu quả ròng tốt hơn.
- **Hạn chế:** Dữ liệu cổ phiếu cấp doanh nghiệp khó tiếp cận miễn phí.

### [HARd to beat: The overlooked impact of rolling windows in the era of machine learning](https://doi.org/10.1016/j.ijforecast.2025.06.003)

`chassot-2026-hard` · Chassot et al. · *International Journal of Forecasting* · journal · Dự báo biến động · đã đọc: abstract

- **Phương pháp:** So sánh HAR với ML khi rolling window được chọn cẩn thận.
- **Dữ liệu:** 1.455 cổ phiếu; giai đoạn: không rõ.
- **Kết quả:** HAR ước lượng đúng cách không thua ML theo QLIKE, MSE và realised utility. Cửa sổ tốt nhất khoảng 2,5-4 năm.
- **Hạn chế:** Không xét foundation model.

### [Kronos: A Foundation Model for the Language of Financial Markets](https://doi.org/10.1609/aaai.v40i30.39730)

`shi-2026-kronos` · Shi et al. · *AAAI Conference on Artificial Intelligence* · conference · Foundation model chuỗi thời gian · đã đọc: full-text

- **Phương pháp:** Token hóa nến K-line rồi huấn luyện trước mô hình tự hồi quy.
- **Dữ liệu:** 12 tỷ K-line từ 45 sàn; huấn luyện trước đến 6/2024, kiểm tra từ 7/2024.
- **Kết quả:** RankIC cao hơn 93% so với foundation model chuỗi thời gian dẫn đầu; MAE dự báo biến động thấp hơn 9%.
- **Hạn chế:** Baseline kinh tế lượng cho biến động chỉ có ARCH/GARCH, không có HAR.

### [Do Time-Series Foundation Models Beat a Bias-Corrected HAR? Evidence from Cocoa and Coffee Futures Volatility](https://doi.org/10.3390/forecast8060127)

`suarez-2026-tsfm` · Suárez-Rodríguez et al. · *Forecasting (MDPI)* · journal · Foundation model chuỗi thời gian · đã đọc: full-text

- **Phương pháp:** So sánh Chronos và TimesFM zero-shot với HAR có hiệu chỉnh bias.
- **Dữ liệu:** Hợp đồng tương lai ca cao và cà phê, 860 ngày dự báo, 1/2023-4/2026.
- **Kết quả:** Không mô hình zero-shot nào vượt HAR hiệu chỉnh bias trên toàn giai đoạn.
- **Hạn chế:** Hai mặt hàng, không fine-tune, không đo giá trị kinh tế, không thử foundation model chuyên tài chính.

### [Foundation models do not beat simple volatility benchmarks: Evidence from 5000 Chinese stocks](https://doi.org/10.1016/j.frl.2026.110606)

`zhong-2026-kronos-volatility` · Zhong et al. · *Finance Research Letters* · journal · Foundation model chuỗi thời gian · đã đọc: abstract

- **Phương pháp:** So Kronos zero-shot, fine-tuned và lai với MS-GARCH với HAR-RV và họ GARCH; RMSE, QLIKE, Diebold-Mariano, model confidence set.
- **Dữ liệu:** Khoảng 5.000 cổ phiếu A-share Trung Quốc, biến động ngày kế tiếp, ba năm 2023–2025.
- **Kết quả:** Kronos zero-shot kém mọi baseline truyền thống, sai số gấp 2,4–2,6 lần HAR-RV; fine-tune còn làm kém hơn; bản lai không khác MS-GARCH (p = 0,42).
- **Hạn chế:** Một thị trường, chỉ biến động ngày. Abstract không nhắc FinCast. Kronos huấn luyện trước đến 6/2024 nên một phần mẫu 2023–2024 không nằm sau mốc cắt.

### [No-Transaction Band Action Parameterization in Deep Reinforcement Learning for Option Hedging under Transaction Costs](https://doi.org/10.5753/eniac.2026.31528)

`braganca-2026-band` · Bragança et al. · *Encontro Nacional de Inteligência Artificial e Computacional (ENIAC)* · conference · Quyền chọn và deep hedging · đã đọc: abstract

- **Phương pháp:** Soft actor-critic với hành động là dải không giao dịch, 5 seed.
- **Dữ liệu:** không rõ
- **Kết quả:** So với hành động là lượng giao dịch, dải không giao dịch giảm rủi ro đuôi, chi phí và tần suất giao dịch. Chiến lược đơn giản vẫn cạnh tranh.
- **Hạn chế:** Chưa xác nhận được dữ liệu là thật hay mô phỏng.

### [Deep hedging 0DTE options](https://doi.org/10.1016/j.jfs.2026.101535)

`egebjerg-2026-0dte` · Egebjerg · *Journal of Financial Stability* · journal · Quyền chọn và deep hedging · đã đọc: full-text

- **Phương pháp:** Deep hedging cho quyền chọn đáo hạn trong ngày, 7 seed.
- **Dữ liệu:** Báo giá quyền chọn SPX (CBOE LiveVol), 1/2012-8/2023, 2.923 ngày.
- **Kết quả:** Ở một cấu hình hedge theo giờ, độ lệch chuẩn PnL giảm từ 0,0541% xuống 0,0397%, nhưng PnL trung bình thấp hơn (-0,0054% so với -0,0011%).
- **Hạn chế:** Benchmark chỉ là delta Black-Scholes, không có Whalley-Wilmott hay Leland; dữ liệu trả phí.

### [Training-Intensity-Aware Evaluation of Deep Reinforcement Learning for Portfolio Allocation](https://doi.org/10.1109/MLBDBI71498.2026.11808878)

`guo-2026-training` · Guo · *IEEE International Conference on Machine Learning, Big Data and Business Intelligence (MLBDBI)* · conference · RL giao dịch · đã đọc: abstract

- **Phương pháp:** PPO với nhiều mức huấn luyện, 10 fold, 5 seed, chi phí 0,1%.
- **Dữ liệu:** 7 tài sản; giai đoạn: không rõ.
- **Kết quả:** Huấn luyện thêm làm tăng reward nhưng không tăng hiệu quả ròng, đồng thời làm tăng turnover.
- **Hạn chế:** Tập tài sản nhỏ, một thuật toán.

### [Decision-focused Sparse Tangent Portfolio Optimization](https://proceedings.mlr.press/v306/jeon26a.html)

`jeon-2026-tangent` · Jeon et al. · *International Conference on Machine Learning (ICML), PMLR 306* · conference · Tối ưu danh mục · đã đọc: full-text

- **Phương pháp:** DFL cho danh mục tangent thưa.
- **Dữ liệu:** KOSPI200, Nikkei225, FTSE100, EuroStoxx50; 5 seed.
- **Kết quả:** Sharpe cao hơn ở tập tài sản lớn, nhưng maximum drawdown thường lớn hơn.
- **Hạn chế:** Không có ràng buộc long-only, turnover hay chi phí giao dịch.

### [Smart Trading Rule: A Modular Machine Learning Framework for Portfolio Optimization with Transaction Costs](https://doi.org/10.3905/jfds.2026.1.217)

`li-2026-smart` · Li et al. · *Journal of Financial Data Science* · journal · Tối ưu danh mục · đã đọc: abstract

- **Phương pháp:** Tách danh mục tối ưu không ma sát khỏi luật thực thi so sánh lợi ích và chi phí.
- **Dữ liệu:** không rõ
- **Kết quả:** Lợi nhuận và Sharpe cao hơn, turnover thấp hơn.
- **Hạn chế:** Abstract không nêu so sánh với DFL huấn luyện end-to-end.

### [Interventional Evaluation of a Generative Limit Order Book Model](https://doi.org/10.1145/3858063.3858820)

`carr-2026-interventional` · Carr et al. · *ACM International Conference on AI in Finance (ICAIF)* · conference · Vi cấu trúc và LOB · đã đọc: abstract

- **Phương pháp:** Chèn lệnh vào mô hình sinh LOB và đo phản ứng.
- **Dữ liệu:** không rõ
- **Kết quả:** Lệnh bằng một phần tư khối lượng best ask không gây phản ứng phát hiện được, bằng một nửa thì phản ứng yếu, từ bằng trở lên thì phản ứng tăng dần.
- **Hạn chế:** Đo phản ứng của mô hình sinh, chưa đo chất lượng chính sách khi chuyển sang dữ liệu thật.

### [Is complexity virtuous?](https://doi.org/10.1016/j.econlet.2025.112749)

`elmore-2026-complexity` · Elmore et al. · *Economics Letters* · journal · Virtue of complexity · đã đọc: abstract

- **Phương pháp:** Tái kiểm tra dự báo RFF so với ridge và trung bình trượt.
- **Dữ liệu:** Lợi nhuận thị trường Mỹ; giai đoạn: không rõ.
- **Kết quả:** Trung bình trượt 12 tháng của lợi nhuận tương quan 97,5% với dự báo RFF cửa sổ 12 tháng ở mức phạt lớn. Độ phức tạp không vượt ridge và không tạo thêm Sharpe hay alpha.
- **Hạn chế:** Chỉ kiểm tra thị trường Mỹ.

### [Effective Model Complexity in Equity-Premium Forecasting](https://doi.org/10.3905/jfds.2026.011)

`tasitsiomi-2026-effective` · Tasitsiomi · *Journal of Financial Data Science* · journal · Virtue of complexity · đã đọc: abstract

- **Phương pháp:** Đo độ phức tạp hiệu dụng; so sánh RFF, kernel ridge chính xác và mô hình tuyến tính.
- **Dữ liệu:** Biến dự báo Goyal-Welch, tần suất tháng, thị trường Mỹ.
- **Kết quả:** Số đặc trưng là thước đo độ phức tạp kém. Kernel ridge chính xác đáng dùng hơn RFF ở tần suất tháng; tuyến tính có điều chuẩn vẫn cạnh tranh.
- **Hạn chế:** Chỉ kiểm tra equity premium của Mỹ.

## 2025 (11)

### [Empirical Asset Pricing via Machine Learning: The Role of Research Design Choices](https://doi.org/10.1111/eufm.70033)

`lalwani-2025-design` · Lalwani et al. · *European Financial Management* · journal · Factor zoo và tái lập · đã đọc: abstract

- **Phương pháp:** Chạy 8 lựa chọn thiết kế trên 7 mô hình ML.
- **Dữ liệu:** 5.376 danh mục cổ phiếu; thị trường và giai đoạn: không rõ.
- **Kết quả:** Non-standard error có thể gấp tới 5 lần standard error. Khoảng một phần ba danh mục còn có ý nghĩa sau chi phí.
- **Hạn chế:** Abstract không tách nhiễu do seed khỏi lựa chọn thiết kế.

### [Evaluating the Chronos Foundation Model for Daily Stock Index Forecasting](https://doi.org/10.62036/ISD.2025.48)

`laniewski-2025-chronos` · Łaniewski et al. · *International Conference on Information Systems Development (ISD)* · conference · Foundation model chuỗi thời gian · đã đọc: abstract

- **Phương pháp:** So sánh Chronos zero-shot và fine-tuned với phương pháp truyền thống.
- **Dữ liệu:** Nasdaq-100 và S&P 500, dữ liệu ngày, 1995 đến đầu 2025.
- **Kết quả:** Chronos zero-shot ngang phương pháp truyền thống tốt nhất về thống kê, nhưng giao dịch kém các benchmark đầu bảng. Bản fine-tuned kém hơn bản zero-shot.
- **Hạn chế:** Chỉ hai chỉ số và một họ foundation model.

### [FinCast: A Foundation Model for Financial Time-Series Forecasting](https://doi.org/10.1145/3746252.3761261)

`zhu-2025-fincast` · Zhu et al. · *ACM International Conference on Information and Knowledge Management (CIKM)* · conference · Foundation model chuỗi thời gian · đã đọc: abstract

- **Phương pháp:** Foundation model huấn luyện trước trên chuỗi tài chính.
- **Dữ liệu:** Hơn 20 tỷ điểm thời gian, nhiều loại tài sản.
- **Kết quả:** Tác giả báo cáo kết quả zero-shot tốt hơn các phương pháp hiện có.
- **Hạn chế:** Dò toàn văn bản arXiv theo từ khóa: không thấy so sánh với HAR hay benchmark biến động.

### [Alpha Go Everywhere: Machine Learning and International Stock Returns](https://doi.org/10.1093/rapstu/raaf005)

`choi-2025-alphago` · Choi et al. · *Review of Asset Pricing Studies* · journal · ML định giá tài sản · đã đọc: abstract

- **Phương pháp:** So sánh mạng nơ-ron riêng từng thị trường với mô hình huấn luyện trên Mỹ.
- **Dữ liệu:** Cổ phiếu nhiều quốc gia; giai đoạn: không rõ.
- **Kết quả:** Mạng nơ-ron riêng từng thị trường vượt mô hình toàn cầu huấn luyện trên dữ liệu Mỹ. Mô hình cây kém khi ít quan sát.
- **Hạn chế:** Abstract không nêu độ nhạy theo seed.

### [Growing the efficient frontier on panel trees](https://doi.org/10.1016/j.jfineco.2025.104024)

`cong-2025-ptree` · Cong et al. · *Journal of Financial Economics* · journal · ML định giá tài sản · đã đọc: abstract

- **Phương pháp:** Panel tree chia cổ phiếu theo mục tiêu mean-variance.
- **Dữ liệu:** Cổ phiếu; giai đoạn: không rõ.
- **Kết quả:** P-Tree đạt Sharpe ngoài mẫu gần bằng mô hình lớn thừa tham số trong khi vẫn thưa và dễ diễn giải.
- **Hạn chế:** Abstract không nêu kết quả sau chi phí.

### [Distributional Adversarial Attacks and Training in Deep Hedging](https://doi.org/10.52202/085713-4392)

`he-2025-adversarial` · He et al. · *Advances in Neural Information Processing Systems (NeurIPS)* · conference · Quyền chọn và deep hedging · đã đọc: full-text

- **Phương pháp:** Tấn công và huấn luyện đối nghịch theo khoảng cách Wasserstein.
- **Dữ liệu:** Mô phỏng và giá đóng cửa ngày của cổ phiếu S&P 500, 2008-2020.
- **Kết quả:** Deep hedging tiêu chuẩn dễ hỏng khi phân phối lệch nhẹ; huấn luyện đối nghịch giúp bền hơn.
- **Hạn chế:** Kiểm tra thực dùng giá cổ phiếu, không dùng báo giá quyền chọn.

### [JaxMARL-HFT: GPU-Accelerated Large-Scale Multi-Agent Reinforcement Learning for High-Frequency Trading](https://doi.org/10.1145/3768292.3770416)

`mohl-2025-jaxmarl` · Mohl et al. · *ACM International Conference on AI in Finance (ICAIF)* · conference · RL giao dịch · đã đọc: full-text

- **Phương pháp:** Môi trường multi-agent RL chạy trên GPU.
- **Dữ liệu:** Một năm dữ liệu LOB, khoảng 400 triệu lệnh.
- **Kết quả:** Nhanh hơn tới 240 lần so với cách làm trước. Market maker học được vẫn lỗ trung bình khoảng 0,2 tick.
- **Hạn chế:** Đóng góp chính là hạ tầng; chính sách chưa có lãi.

### [Estimating Covariance for Global Minimum Variance Portfolio: A Decision-Focused Learning Approach](https://doi.org/10.1145/3768292.3770378)

`kim-2025-covariance` · Kim et al. · *ACM International Conference on AI in Finance (ICAIF)* · conference · Tối ưu danh mục · đã đọc: full-text

- **Phương pháp:** DFL ước lượng hiệp phương sai cho danh mục phương sai nhỏ nhất.
- **Dữ liệu:** 49 danh mục ngành (Kenneth French), S&P 100 và Dow 30, 2010-2024.
- **Kết quả:** Biến động danh mục thấp hơn cách dự báo trước rồi tối ưu và thấp hơn shrinkage.
- **Hạn chế:** Tác giả để lợi nhuận và Sharpe ngoài phạm vi.

### [Return Prediction for Mean-Variance Portfolio Selection: How Decision-Focused Learning Shapes Forecasting Models](https://doi.org/10.1145/3768292.3770423)

`lee-2025-return` · Lee et al. · *ACM International Conference on AI in Finance (ICAIF)* · conference · Tối ưu danh mục · đã đọc: full-text

- **Phương pháp:** Phân tích gradient của decision-focused learning (DFL) cho danh mục mean-variance.
- **Dữ liệu:** Thành phần Dow 30 và S&P 100, 2010-2024, 5 seed.
- **Kết quả:** DFL nghiêng sai số dự báo theo nghịch đảo hiệp phương sai, nên dự báo quá cao cho tài sản được chọn; điều này cải thiện quyết định danh mục.
- **Hạn chế:** Chưa có ràng buộc turnover và market impact.

### [Deep limit order book forecasting: a microstructural guide](https://doi.org/10.1080/14697688.2025.2522911)

`briola-2025-deep` · Briola et al. · *Quantitative Finance* · journal · Vi cấu trúc và LOB · đã đọc: full-text

- **Phương pháp:** DeepLOB và khung đánh giá theo đặc điểm vi cấu trúc.
- **Dữ liệu:** 15 cổ phiếu NASDAQ (LOBSTER).
- **Kết quả:** Tick size chi phối chất lượng dự báo. Khả năng dự báo cao không đồng nghĩa với tín hiệu giao dịch được.
- **Hạn chế:** Không có mô phỏng giao dịch sau phí.

### [LOB-Bench: Benchmarking Generative AI for Finance - an Application to Limit Order Book Data](https://proceedings.mlr.press/v267/nagy25a.html)

`nagy-2025-lobbench` · Nagy et al. · *International Conference on Machine Learning (ICML), PMLR 267* · conference · Vi cấu trúc và LOB · đã đọc: abstract

- **Phương pháp:** Bộ đo phân phối để chấm mô hình sinh dữ liệu LOB.
- **Dữ liệu:** Cổ phiếu GOOG và INTC, định dạng LOBSTER; tập kiểm tra chính là mẫu con của 1/2023.
- **Kết quả:** Mô hình state-space tự hồi quy vượt (C)GAN và mô hình tham số truyền thống.
- **Hạn chế:** Có một phép thử giá trị sử dụng cho dự báo giá, nhưng dò toàn văn không thấy phép thử huấn luyện chính sách RL.

## 2024 (9)

### [Backtest overfitting in the machine learning era: A comparison of out-of-sample testing methods in a synthetic controlled environment](https://doi.org/10.1016/j.knosys.2024.112477)

`arian-2024-backtest` · Arian et al. · *Knowledge-Based Systems* · journal · Backtest overfitting · đã đọc: abstract

- **Phương pháp:** So sánh K-Fold, purged K-Fold, walk-forward và combinatorial purged cross-validation (CPCV).
- **Dữ liệu:** Dữ liệu mô phỏng (Heston, Merton jump, drift-burst).
- **Kết quả:** CPCV có xác suất overfit (PBO) thấp hơn và deflated Sharpe ratio (DSR) tốt hơn các cách chia còn lại.
- **Hạn chế:** Chỉ dùng dữ liệu tổng hợp; abstract đọc qua bản SSRN.

### [Volatility Forecasting with Machine Learning and Intraday Commonality](https://doi.org/10.1093/jjfinec/nbad005)

`zhang-2024-commonality` · Zhang et al. · *Journal of Financial Econometrics* · journal · Dự báo biến động · đã đọc: abstract

- **Phương pháp:** Gộp dữ liệu nhiều cổ phiếu và khai thác biến động chung trong ngày.
- **Dữ liệu:** Biến động trong ngày của cổ phiếu; giai đoạn: không rõ.
- **Kết quả:** Mạng nơ-ron vượt mô hình tuyến tính và mô hình cây, và vẫn tốt trên cổ phiếu chưa từng thấy.
- **Hạn chế:** Không xét foundation model.

### [A Comprehensive 2022 Look at the Empirical Performance of Equity Premium Prediction](https://doi.org/10.1093/rfs/hhae044)

`goyal-2024-comprehensive` · Goyal et al. · *Review of Financial Studies* · journal · Dự báo lợi nhuận · đã đọc: abstract

- **Phương pháp:** Tái kiểm tra biến dự báo equity premium trong và ngoài mẫu.
- **Dữ liệu:** Equity premium, 29 biến mới và 17 biến gốc, đến cuối 2021.
- **Kết quả:** Hơn một phần ba biến mới không còn ý nghĩa trong mẫu; một nửa số còn lại dự báo ngoài mẫu kém.
- **Hạn chế:** Kiểm tra từng biến, không kiểm tra mô hình ML phức tạp.

### [Non-standard errors in the cryptocurrency world](https://doi.org/10.1016/j.irfa.2024.103106)

`fieberg-2024-crypto` · Fieberg et al. · *International Review of Financial Analysis* · journal · Factor zoo và tái lập · đã đọc: abstract

- **Phương pháp:** Chạy toàn bộ tổ hợp thiết kế nghiên cứu cho danh mục crypto.
- **Dữ liệu:** Tiền mã hóa; 43 biến sắp xếp, 20.736 thiết kế.
- **Kết quả:** Non-standard error lớn hơn standard error và lớn hơn mức ở thị trường cổ phiếu. Size và momentum tương đối bền.
- **Hạn chế:** Không xét mô hình ML nhiều seed.

### [Non-standard errors in asset pricing: Mind your sorts](https://doi.org/10.1016/j.jempfin.2024.101517)

`soebhag-2024-sorts` · Soebhag et al. · *Journal of Empirical Finance* · journal · Factor zoo và tái lập · đã đọc: abstract

- **Phương pháp:** Đo non-standard error do các lựa chọn khi sắp xếp danh mục.
- **Dữ liệu:** Factor cổ phiếu; giai đoạn: không rõ.
- **Kết quả:** Tỷ lệ non-standard error trên standard error trung bình lớn hơn 1. Đổi breakpoint từ NYSE sang NYSE-AMEX-NASDAQ nâng Sharpe trung bình từ 0,46 lên 0,63.
- **Hạn chế:** Chỉ xét sắp xếp danh mục, không xét nhiễu huấn luyện của ML.

### [Deep Learning in Asset Pricing](https://doi.org/10.1287/mnsc.2023.4695)

`chen-2024-deep` · Chen et al. · *Management Science* · journal · ML định giá tài sản · đã đọc: abstract

- **Phương pháp:** Mạng nơ-ron đối nghịch với điều kiện không arbitrage để ước lượng stochastic discount factor.
- **Dữ liệu:** Cổ phiếu Mỹ; giai đoạn: không rõ.
- **Kết quả:** Vượt mọi baseline ngoài mẫu về Sharpe ratio, phần biến thiên giải thích được và sai số định giá.
- **Hạn chế:** Abstract không báo cáo hiệu quả sau chi phí.

### [The short-term predictability of returns in order book markets: A deep learning perspective](https://doi.org/10.1016/j.ijforecast.2024.02.001)

`lucchese-2024-shortterm` · Lucchese et al. · *International Journal of Forecasting* · journal · Vi cấu trúc và LOB · đã đọc: abstract

- **Phương pháp:** Deep learning trên order book, so sánh bằng model confidence set.
- **Dữ liệu:** Order book của cổ phiếu; giai đoạn: không rõ.
- **Kết quả:** Khả năng dự báo ở tần số cao xuất hiện rộng khắp; cách biểu diễn theo khối lượng giúp ích.
- **Hạn chế:** Đo khả năng dự báo; abstract không khẳng định lợi nhuận sau phí.

### [Lob-based deep learning models for stock price trend prediction: a benchmark study](https://doi.org/10.1007/s10462-024-10715-4)

`prata-2024-lobcast` · Prata et al. · *Artificial Intelligence Review* · journal · Vi cấu trúc và LOB · đã đọc: full-text

- **Phương pháp:** Benchmark LOBCAST cho 15 mô hình deep learning, 5 seed.
- **Dữ liệu:** FI-2010 và LOB-2021/2022 (NASDAQ, LOBSTER, mỗi bộ 10 ngày giao dịch).
- **Kết quả:** Mọi mô hình giảm mạnh trên dữ liệu mới; F1 của BINCTABL giảm trung bình khoảng 19,6%. Mô phỏng giao dịch cho thấy lợi nhuận không hề chắc chắn.
- **Hạn chế:** Mẫu mới chỉ vài tuần; mô phỏng giao dịch quy mô nhỏ.

### [The Virtue of Complexity in Return Prediction](https://doi.org/10.1111/jofi.13298)

`kelly-2024-virtue` · Kelly et al. · *Journal of Finance* · journal · Virtue of complexity · đã đọc: abstract

- **Phương pháp:** Lý thuyết ridge với số tham số vượt số quan sát, kèm random Fourier features (RFF).
- **Dữ liệu:** Lợi nhuận thị trường cổ phiếu Mỹ.
- **Kết quả:** Mô hình phức tạp (số tham số lớn hơn số quan sát) dự báo và định thời thị trường tốt hơn mô hình đơn giản.
- **Hạn chế:** Bị phản biện bởi elmore-2026-complexity và tasitsiomi-2026-effective.

## 2023 (9)

### [Zeroing In on the Expected Returns of Anomalies](https://doi.org/10.1017/s0022109022000874)

`chen-2023-zeroing` · Chen et al. · *Journal of Financial and Quantitative Analysis* · journal · Chi phí giao dịch · đã đọc: abstract

- **Phương pháp:** Tính lợi nhuận anomaly sau spread, hậu công bố và trong giai đoạn giao dịch hiện đại.
- **Dữ liệu:** 204 anomaly cổ phiếu; giai đoạn: không rõ.
- **Kết quả:** Trung bình mỗi anomaly chỉ còn khoảng 4 bps/tháng. Anomaly mạnh nhất tốt nhất chỉ đạt 10 bps, kết hợp nhiều anomaly đạt khoảng 20 bps.
- **Hạn chế:** Chưa tính price impact, nên con số thật có thể thấp hơn.

### [Model Comparison with Transaction Costs](https://doi.org/10.1111/jofi.13225)

`detzel-2023-costs` · Detzel et al. · *Journal of Finance* · journal · Chi phí giao dịch · đã đọc: abstract

- **Phương pháp:** So sánh mô hình factor bằng squared Sharpe ratio sau chi phí.
- **Dữ liệu:** Cổ phiếu, 205 anomaly; giai đoạn: không rõ.
- **Kết quả:** Bỏ qua chi phí sẽ thiên vị mô hình có factor tốn chi phí. Sau chi phí, mô hình năm factor Fama-French có squared Sharpe cao hơn đáng kể so với q-factor (Hou-Xue-Zhang) và mô hình sáu factor Barillas-Shanken.
- **Hạn chế:** Xét mô hình factor tuyến tính, không xét mô hình ML.

### [A Machine Learning Approach to Volatility Forecasting](https://doi.org/10.1093/jjfinec/nbac020)

`christensen-2023-volatility` · Christensen et al. · *Journal of Financial Econometrics* · journal · Dự báo biến động · đã đọc: abstract

- **Phương pháp:** So sánh ML (ít tinh chỉnh) với họ mô hình HAR.
- **Dữ liệu:** Cổ phiếu thành phần Dow Jones; giai đoạn: không rõ.
- **Kết quả:** ML vượt họ HAR dù ít tinh chỉnh; lợi thế lớn hơn ở kỳ dự báo dài.
- **Hạn chế:** Kết luận trái với chassot-2026-hard khi HAR được ước lượng với rolling window hợp lý.

### [Is There a Replication Crisis in Finance?](https://doi.org/10.1111/jofi.13249)

`jensen-2023-replication` · Jensen et al. · *Journal of Finance* · journal · Factor zoo và tái lập · đã đọc: abstract

- **Phương pháp:** Mô hình Bayes phân cấp cho việc tái lập factor.
- **Dữ liệu:** Factor cổ phiếu ở 93 quốc gia.
- **Kết quả:** Đa số factor tái lập được, gom thành 13 nhóm chủ đề và vẫn hoạt động ngoài mẫu ở 93 quốc gia. Số factor lớn làm bằng chứng mạnh lên, không yếu đi.
- **Hạn chế:** Trọng tâm là khả năng tái lập, không phải lợi nhuận sau chi phí giao dịch.

### [Machine Learning vs. Economic Restrictions: Evidence from Stock Return Predictability](https://doi.org/10.1287/mnsc.2022.4449)

`avramov-2023-restrictions` · Avramov et al. · *Management Science* · journal · ML định giá tài sản · đã đọc: abstract

- **Phương pháp:** Kiểm tra tín hiệu deep learning dưới các ràng buộc kinh tế.
- **Dữ liệu:** Cổ phiếu; giai đoạn: không rõ.
- **Kết quả:** Lợi nhuận của deep learning đến chủ yếu từ cổ phiếu khó arbitrage và giai đoạn arbitrage bị hạn chế. Loại microcap và công ty kiệt quệ thì lợi nhuận giảm; turnover và vị thế cực đoan làm hiệu quả sau chi phí kém đi.
- **Hạn chế:** Chi phí được xét sau khi học tín hiệu, không nằm trong hàm mục tiêu.

### [Machine learning and the cross-section of emerging market stock returns](https://doi.org/10.1016/j.ememar.2023.101022)

`hanauer-2023-emerging` · Hanauer et al. · *Emerging Markets Review* · journal · ML định giá tài sản · đã đọc: abstract

- **Phương pháp:** So sánh mô hình tuyến tính và phi tuyến trên cross-section cổ phiếu.
- **Dữ liệu:** Cổ phiếu thị trường mới nổi; giai đoạn: không rõ.
- **Kết quả:** Mô hình phi tuyến vượt tuyến tính. Lợi nhuận ròng vẫn có ý nghĩa khi tính chi phí, hạn chế bán khống và chỉ dùng cổ phiếu lớn.
- **Hạn chế:** Abstract không tách sai số do seed và do lựa chọn thiết kế.

### [Option Return Predictability with Machine Learning and Big Data](https://doi.org/10.1093/rfs/hhad017)

`bali-2023-option` · Bali et al. · *Review of Financial Studies* · journal · Quyền chọn và deep hedging · đã đọc: abstract

- **Phương pháp:** Mô hình ML tuyến tính và phi tuyến dự báo lợi nhuận quyền chọn.
- **Dữ liệu:** Hơn 12 triệu quan sát quyền chọn, 1996-2020.
- **Kết quả:** Mô hình phi tuyến dự báo tốt hơn; danh mục long-short vẫn có lãi sau chi phí giao dịch.
- **Hạn chế:** Dự báo lợi nhuận quyền chọn, không xét chính sách hedging.

### [No-Transaction Band Network: A Neural Network Architecture for Efficient Deep Hedging](https://doi.org/10.3905/jfds.2023.1.125)

`imaki-2023-notransaction` · Imaki et al. · *Journal of Financial Data Science* · journal · Quyền chọn và deep hedging · đã đọc: abstract

- **Phương pháp:** Mạng nơ-ron xuất ra dải không giao dịch thay vì vị thế hedge.
- **Dữ liệu:** Mô phỏng quyền chọn châu Âu và lookback.
- **Kết quả:** Kiến trúc này học nhanh hơn và hedge tốt hơn mạng feed-forward thông thường.
- **Hạn chế:** Chỉ kiểm chứng trên mô phỏng.

### [Empirical deep hedging](https://doi.org/10.1080/14697688.2022.2136037)

`mikkila-2023-empirical` · Mikkilä et al. · *Quantitative Finance* · journal · Quyền chọn và deep hedging · đã đọc: abstract

- **Phương pháp:** Deep reinforcement learning huấn luyện trực tiếp trên dữ liệu thị trường.
- **Dữ liệu:** Quyền chọn S&P 500 trong ngày; huấn luyện trên 6 năm.
- **Kết quả:** Huấn luyện trên dữ liệu thật tốt hơn huấn luyện trên dữ liệu mô phỏng và tốt hơn delta Black-Scholes.
- **Hạn chế:** Abstract chỉ nêu mốc so sánh Black-Scholes; không thấy baseline no-trade band có tính chi phí.
