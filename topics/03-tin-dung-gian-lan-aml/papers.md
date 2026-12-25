# Danh mục paper: 03. Tín dụng, gian lận và chống rửa tiền

Sinh từ `papers.json` bằng `scripts/build_tables.py`. Không sửa tay.

## 2026 (18)

### [Hybrid federated continual graph contrastive learning for evolving money laundering threats](https://doi.org/10.1007/s10618-026-01192-0)

`bashir-2026-fc2l` · Bashir et al. · *Data Mining and Knowledge Discovery* · journal · AML · đã đọc: abstract

- **Phương pháp:** Federated learning kết hợp học liên tục không cần bộ nhớ đệm và contrastive learning cho AML mức cạnh.
- **Dữ liệu:** Các benchmark AML (tên không nêu trong abstract).
- **Kết quả:** Vượt baseline federated và baseline học liên tục về phân loại và giữ tri thức.
- **Hạn chế:** Abstract không đề cập nhãn trễ hay ngân sách cảnh báo.

### [TransXion: A High-Fidelity Graph Benchmark for Realistic Anti-Money Laundering](https://doi.org/10.1145/3770855.3817550)

`chen-2026-transxion` · Chen et al. · *KDD 2026* · conference · AML · đã đọc: full-text

- **Phương pháp:** Mô phỏng theo hồ sơ thực thể và sinh cụm bất hợp pháp không theo mẫu có sẵn.
- **Dữ liệu:** Khoảng 3 triệu giao dịch, 50 nghìn thực thể, tổng hợp, công khai.
- **Kết quả:** Hiệu năng phát hiện thấp hơn rõ so với benchmark phổ biến; thêm hồ sơ thực thể tăng AP ở mọi GNN đã thử.
- **Hạn chế:** Kiểm tra chuyển giao chỉ ở mức bộ làm khó dựa trên cây rồi đánh giá bằng GNN trên cùng nền AMLWorld; không huấn luyện ở bộ này rồi test ở bộ khác.

### [DOiT: Better Money-Flow Ranking Can Coexist with Worse Account Selection in Anti-Money Laundering Review](https://doi.org/10.1145/3858063.3858842)

`hong-2026-doit` · Hong et al. · *ICAIF 2026* · conference · AML · đã đọc: full-text

- **Phương pháp:** Tách việc chọn tài khoản để rà soát khỏi việc xếp hạng dòng tiền, ở cùng năng lực rà soát.
- **Dữ liệu:** AMLWorld, AMLNet (tổng hợp) và HOFINET (tổng hợp, truy cập hạn chế).
- **Kết quả:** GNN có thể xếp hạng giao dịch tốt hơn nhưng làm hỏng hàng đợi tài khoản vốn đã tốt.
- **Hạn chế:** Nhãn lấy từ giao dịch tổng hợp, không phải hồ sơ đã được xác nhận.

### [Counterfactual Methods for Detecting Unfairness in Anti-Money Laundering Algorithms](https://proceedings.mlr.press/v350/multerer26a.html)

`multerer-2026-aml-fairness` · Multerer et al. · *European Conference on Algorithmic Fairness 2026 (PMLR 350)* · conference · AML · đã đọc: full-text

- **Phương pháp:** Phân tích phản thực theo đường tác động của thuộc tính quốc gia lên dự đoán.
- **Dữ liệu:** IBM AML tổng hợp, thêm đặc trưng quốc gia và hành vi tự xây.
- **Kết quả:** Vi phạm fairness rõ hơn ở mô hình hưởng lợi nhiều nhất từ đặc trưng mở rộng.
- **Hạn chế:** Thuộc tính nhạy cảm suy từ tên ngân hàng; tác giả nói kết quả không phản ánh mẫu hình thật của quốc gia. Chỉ đo, chưa giảm bias.

### [Translating Latent Representations for Money Laundering Detection](https://doi.org/10.24963/ijcai.2026/723)

`rico-2026-taml` · Rico et al. · *IJCAI 2026* · conference · AML · đã đọc: abstract

- **Phương pháp:** Mô hình dịch chuyển trong không gian ẩn, giải đồng thời phân loại và tìm mạng con.
- **Dữ liệu:** Elliptic++, SAML-D, IBM-AML; chia theo thời gian 70–15–15.
- **Kết quả:** Vượt state of the art ở cả hai tác vụ trên ba bộ dữ liệu.
- **Hạn chế:** Mỗi bộ được huấn luyện và test riêng; không báo cáo chuyển giao giữa các bộ trong phần đã đọc.

### [FinTech lending to borrowers with no credit history](https://doi.org/10.1016/j.jfineco.2026.104413)

`chioda-2026-no-credit-history` · Chioda et al. · *Journal of Financial Economics* · journal · Explainability và dữ liệu thay thế · đã đọc: abstract

- **Phương pháp:** ML trên dữ liệu giao dịch số từ ứng dụng giao hàng; so sánh mô hình dự báo vỡ nợ và lợi nhuận.
- **Dữ liệu:** Một fintech lớn ở Mexico, dữ liệu tài khoản theo tháng.
- **Kết quả:** Dữ liệu thay thế dự báo tốt khả năng trả nợ của người chưa có lịch sử tín dụng; mô hình dự báo lợi nhuận cho lợi nhuận tương tự mô hình dự báo vỡ nợ.
- **Hạn chế:** Một tổ chức, một thị trường; dữ liệu có vẻ không công khai.

### [The Fair Lending Model: How the Longest-Running Algorithmic Fairness Programs Work in Practice](https://doi.org/10.1145/3805689.3812307)

`black-2026-fair-lending-practice` · Black et al. · *FAccT 2026* · conference · Fairness và LDA · đã đọc: abstract

- **Phương pháp:** 35 phỏng vấn bán cấu trúc trong hệ sinh thái fair lending.
- **Dữ liệu:** Tổ chức tài chính Mỹ.
- **Kết quả:** Cách kiểm tra phân biệt và tìm LDA khác nhau nhiều giữa các tổ chức; thanh tra giám sát là động lực chính.
- **Hạn chế:** Định tính, bối cảnh luật Mỹ.

### [Statistical Guarantees in the Search for Less Discriminatory Algorithms](https://iclr.cc/virtual/2026/poster/10007506)

`hays-2026-lda-stopping` · Hays et al. · *ICLR 2026* · conference · Fairness và LDA · đã đọc: full-text

- **Phương pháp:** Coi việc tìm LDA là bài toán dừng tối ưu; cho cận trên xác suất cao về lợi ích của việc huấn luyện thêm.
- **Dữ liệu:** Adult, Folktables, HMDA.
- **Kết quả:** Cho phép chứng nhận rằng tìm thêm khó đem lại cải thiện đáng kể; một số LDA trên HMDA với random forest đổi lấy khoảng 5% độ chính xác.
- **Hạn chế:** Bảo đảm gắn với một phân phối dữ liệu; tác giả để ngỏ label bias khi kết quả chỉ quan sát được ở người được duyệt.

### [The Fairness of Credit Scoring Models](https://doi.org/10.1287/mnsc.2022.03888)

`hurlin-2026-fairness-scoring` · Hurlin et al. · *Management Science* · journal · Fairness và LDA · đã đọc: abstract

- **Phương pháp:** Kiểm định thống kê cho fairness, tìm biến gây mất công bằng, rồi tối ưu đánh đổi fairness–hiệu năng.
- **Dữ liệu:** German Credit và Taiwan credit card.
- **Kết quả:** Có thể kiểm định chính thức fairness của mô hình chấm điểm và xác định biến chịu trách nhiệm, trong khi vẫn giữ độ chính xác cao.
- **Hạn chế:** Hai bộ dữ liệu cũ, không có đánh giá out-of-time trong phần đã đọc. Online 11/2024, số chính thức 72(1) 01/2026.

### [Fair models in credit: intersectional discrimination and the amplification of inequity](https://doi.org/10.1007/s10479-026-07086-0)

`kim-2026-intersectional` · Kim et al. · *Annals of Operations Research* · journal · Fairness và LDA · đã đọc: abstract

- **Phương pháp:** Phân tích bất bình đẳng giao thoa theo giới, tuổi, hôn nhân, làm cha mẹ đơn thân, số con.
- **Dữ liệu:** Thị trường tài chính vi mô Tây Ban Nha.
- **Kết quả:** Công bằng ở mức tổng thể có thể che bất công ở nhóm giao thoa nhỏ hơn.
- **Hạn chế:** Đọc abstract bản mở; dữ liệu một thị trường.

### [Rethinking unsupervised credit card fraud detection: A leakage-controlled chronological benchmark](https://doi.org/10.1016/j.array.2026.101393)

`elbadraoui-2026-leakage-controlled` · El Badraoui et al. · *Array* · journal · Gian lận giao dịch · đã đọc: abstract

- **Phương pháp:** Benchmark theo thời gian, ngưỡng chỉ chọn trên validation, so sánh năm bộ phát hiện bất thường.
- **Dữ liệu:** ULB credit card và PaySim.
- **Kết quả:** Trên ULB, LOF đạt PR-AUC 0.557 ± 0.033; trên PaySim thứ hạng bị chi phối bởi đặc trưng nhân tạo của bộ mô phỏng.
- **Hạn chế:** Chỉ xét mô hình không giám sát và hai bộ dữ liệu.

### [Fraud-RLA: A Reinforcement Learning Adversarial Attack Against Credit Card Fraud Detection](https://doi.org/10.1109/tdsc.2026.3673847)

`lunghi-2026-fraud-rla` · Lunghi et al. · *IEEE Transactions on Dependable and Secure Computing* · journal · Gian lận giao dịch · đã đọc: abstract

- **Phương pháp:** Tấn công bằng học tăng cường, tối đa số tiền lấy được với ít tri thức về hệ thống.
- **Dữ liệu:** Một hệ thống phát hiện gian lận mô phỏng sát thực tế.
- **Kết quả:** Tấn công hiệu quả ngay cả dưới giới hạn chặt của threat model.
- **Hạn chế:** Chưa đọc full text nên chưa rõ hạn chế do tác giả nêu. Abstract không đề cập phòng thủ.

### [The Illusion of Improvement: Reject Inference Strategies in Credit Scoring](https://doi.org/10.1007/978-3-032-37654-1_27)

`scarone-2026-illusion` · Scarone et al. · *ECML PKDD 2026 (Research Track), LNCS* · conference · Reject inference và selective labels · đã đọc: full-text

- **Phương pháp:** Mô phỏng vòng lặp huấn luyện lại; so sánh chiến lược reject inference và duyệt ngẫu nhiên có kiểm soát.
- **Dữ liệu:** Default (Taiwan), PPDai, LendingClub; công khai.
- **Kết quả:** Accuracy tăng trong khi recall sụp, tạo ảo giác cải thiện. Duyệt thử 2–5% hồ sơ bị từ chối đủ để chẩn đoán mức độ của vòng lặp.
- **Hạn chế:** Tác giả nêu: giả định phân phối người vay không đổi, chỉ GBDT và RF, chưa đánh giá trên hồ sơ mới đến và chưa xét chênh lệch nhân khẩu.

### [Long-term Fairness with Selective Labels](https://proceedings.mlr.press/v306/valdrighi26a.html)

`valdrighi-2026-longterm-fairness` · Valdrighi et al. · *ICML 2026 (PMLR 306)* · conference · Reject inference và selective labels · đã đọc: full-text

- **Phương pháp:** Tách fairness thật thành phần quan sát được và sai lệch dự đoán nhãn; học tăng cường.
- **Dữ liệu:** Ba môi trường bán tổng hợp.
- **Kết quả:** Cách làm ngây thơ không bảo đảm fairness; thuật toán đề xuất gần bằng tác tử biết hết nhãn.
- **Hạn chế:** Tác giả nêu: giả định động lực nhóm dừng và cần overlap giữa hồ sơ được duyệt và bị từ chối; chưa có bản offline.

### [Performative Prediction with Selective Labels](https://neurips.cc/virtual/2026/poster/155604)

`valdrighi-2026-performative` · Valdrighi et al. · *NeurIPS 2026* · conference · Reject inference và selective labels · đã đọc: abstract

- **Phương pháp:** Tối ưu trường hợp xấu nhất dựa trên khoảng tin cậy của xác suất nhãn dương khi huấn luyện lại.
- **Dữ liệu:** Ứng dụng cho vay (mô phỏng).
- **Kết quả:** Huấn luyện lại chỉ trên hồ sơ được duyệt có thể mất bảo đảm hội tụ; mục tiêu robust gần ngang trường hợp có đủ nhãn.
- **Hạn chế:** Thay đổi phân phối do chính mô hình gây ra; abstract không đề cập drift vĩ mô thật.

### [In-context Learning of Evolving Data Streams with Tabular Foundational Models](https://doi.org/10.1145/3770854.3780305)

`lourenco-2026-stream-tabpfn` · Lourenço et al. · *KDD 2026* · conference · Tabular foundation model và drift · đã đọc: abstract

- **Phương pháp:** TabPFN với bộ nhớ trượt làm context cho luồng dữ liệu.
- **Dữ liệu:** Các benchmark luồng không dừng.
- **Kết quả:** TabPFN với bộ nhớ trượt đơn giản vượt Adaptive Random Forest và Streaming Random Patches trên các benchmark không dừng.
- **Hạn chế:** Abstract không đề cập nhãn trễ, vốn là đặc điểm chính của tín dụng và gian lận.

### [Incorporating data drift to perform survival analysis on credit risk](https://doi.org/10.1080/01605682.2026.2715043)

`peng-2026-drift-survival` · Peng & Lessmann · *Journal of the Operational Research Society* · journal · Tabular foundation model và drift · đã đọc: abstract

- **Phương pháp:** Joint model landmark với hazard rời rạc và isotonic calibration.
- **Dữ liệu:** Khoản vay thế chấp Freddie Mac; ba loại drift được mô phỏng.
- **Kết quả:** Mô hình đề xuất tốt hơn survival cổ điển, cây thích ứng drift và gradient boosting về cả discrimination lẫn calibration.
- **Hạn chế:** Drift là mô phỏng; abstract không nhắc tới tabular foundation model.

### [Beyond IID: How General Are Tabular Foundation Models, Really?](https://neurips.cc/virtual/2026/poster/139490)

`purucker-2026-beyondarena` · Purucker et al. · *NeurIPS 2026 (Evaluations and Datasets Track)* · conference · Tabular foundation model và drift · đã đọc: full-text

- **Phương pháp:** Benchmark 11 mô hình trên tác vụ IID, theo thời gian và theo nhóm.
- **Dữ liệu:** 142 bộ dữ liệu, có vài bộ tín dụng (LendingClub, Home Credit).
- **Kết quả:** Tabular foundation model mạnh ở dữ liệu tới 100 nghìn dòng; mô hình cây và deep learning truyền thống vẫn thắng ở dữ liệu lớn hoặc theo nhóm.
- **Hạn chế:** Kết quả tổng hợp nhiều lĩnh vực; không phân tích riêng sai lệch mức PD theo thời gian trong các phần đã đọc.

## 2025 (9)

### [Advances in Continual Graph Learning for Anti-Money Laundering Systems: A Comprehensive Review](https://doi.org/10.1002/wics.70040)

`deprez-2025-continual-aml` · Deprez et al. · *WIREs Computational Statistics* · journal · AML · đã đọc: abstract

- **Phương pháp:** Tổng quan và thực nghiệm học liên tục trên đồ thị (replay, regularization, architecture).
- **Dữ liệu:** Bộ AML tổng hợp và thật.
- **Kết quả:** Học liên tục giúp thích ứng và bền hơn dưới mất cân bằng cực đoan và mẫu gian lận thay đổi; nghiên cứu cho AML còn hiếm.
- **Hạn chế:** Abstract không đề cập nhãn trễ hay nhãn chỉ có ở cảnh báo đã điều tra.

### [Finding money launderers using heterogeneous graph neural networks](https://doi.org/10.1016/j.jfds.2025.100175)

`johannessen-2025-hmpnn` · Johannessen & Jullum · *The Journal of Finance and Data Science* · journal · AML · đã đọc: full-text

- **Phương pháp:** Mở rộng MPNN cho đồ thị dị thể, gộp thông điệp qua nhiều loại cạnh.
- **Dữ liệu:** Giao dịch và vai trò doanh nghiệp thật của DNB (Na Uy), không công khai.
- **Kết quả:** Kiến trúc dị thể phù hợp cải thiện phát hiện; tác giả cho là công trình đầu tiên áp dụng GNN trên mạng dị thể thật quy mô lớn cho AML.
- **Hạn chế:** Dữ liệu của một ngân hàng; chia train/test ngẫu nhiên phân tầng 70–30, không theo thời gian.

### [Towards Collaborative Anti-Money Laundering Among Financial Institutions](https://doi.org/10.1145/3696410.3714576)

`tian-2025-collaborative-aml` · Tian et al. · *WWW 2025* · conference · AML · đã đọc: abstract

- **Phương pháp:** Thuật toán phát hiện nhóm rửa tiền xuyên tổ chức mà không lộ dữ liệu cục bộ.
- **Dữ liệu:** Alipay-ECB, hơn 200 triệu tài khoản và 300 triệu giao dịch; thêm bộ tổng hợp.
- **Kết quả:** Nhận diện được nhóm rửa tiền xuyên tổ chức; chạy trong vài phút với dữ liệu hàng triệu giao dịch.
- **Hạn chế:** Theo abstract, giá trị thực chứng chính nằm ở dữ liệu nội bộ.

### [Evaluating the stability of model explanations in instance-dependent cost-sensitive credit scoring](https://doi.org/10.1016/j.ejor.2025.05.039)

`ballegeer-2025-idcs-stability` · Ballegeer et al. · *European Journal of Operational Research* · journal · Explainability và dữ liệu thay thế · đã đọc: full-text

- **Phương pháp:** Đo độ ổn định SHAP/LIME của mô hình cost-sensitive theo từng hồ sơ khi đổi mức mất cân bằng.
- **Dữ liệu:** Bốn bộ credit scoring công khai (GMSC, VUB, HMEQ, SGCS).
- **Kết quả:** Mô hình cost-sensitive hiệu quả chi phí hơn nhưng giải thích kém ổn định hơn rõ rệt, nhất là khi mất cân bằng tăng.
- **Hạn chế:** Bất ổn được tạo bằng resampling, không phải bằng thời gian, đổi seed hay thay mô hình tương đương.

### [What Constitutes a Less Discriminatory Algorithm?](https://doi.org/10.1145/3709025.3712214)

`laufer-2025-lda` · Laufer et al. · *CSLAW 2025 (ACM Symposium on Computer Science and Law)* · conference · Fairness và LDA · đã đọc: abstract

- **Phương pháp:** Hình thức hóa định nghĩa LDA và phân tích giới hạn tính toán của việc tìm LDA.
- **Dữ liệu:** Chủ yếu lý thuyết; dữ liệu không rõ từ abstract.
- **Kết quả:** Định nghĩa LDA gặp vấn đề căn bản khi thiếu dữ liệu held-out, nên không thể thuần định lượng.
- **Hạn chế:** Nhấn mạnh held-out nhưng abstract không đề cập held-out theo thời gian.

### [A benchmarking framework and dataset for learning to defer in human-AI decision-making](https://doi.org/10.1038/s41597-025-04664-y)

`alves-2025-openl2d` · Alves et al. · *Scientific Data* · journal · Gian lận giao dịch · đã đọc: abstract

- **Phương pháp:** OpenL2D sinh chuyên gia tổng hợp có năng lực giới hạn; tạo bộ FiFAR.
- **Dữ liệu:** Bộ gian lận tài khoản công khai, dự đoán của 50 chuyên gia tổng hợp cho 30 nghìn hồ sơ.
- **Kết quả:** Xếp hạng thuật toán learning-to-defer thay đổi đáng kể theo nhóm chuyên gia có sẵn.
- **Hạn chế:** Chuyên gia là mô phỏng; nhãn được giả định có sẵn, không mô phỏng việc nhãn chỉ sinh ra từ điều tra (suy từ abstract).

### [FLAG: Fraud Detection with LLM-enhanced Graph Neural Network](https://doi.org/10.1145/3711896.3737220)

`yang-2025-flag` · Yang et al. · *KDD 2025* · conference · Gian lận giao dịch · đã đọc: abstract

- **Phương pháp:** LLM trích đặc trưng văn bản và chọn láng giềng theo ngữ nghĩa cho GNN.
- **Dữ liệu:** Bộ công khai và dữ liệu thật của Alipay.
- **Kết quả:** Trung bình tăng 3.14% F1-macro và 6.97% AUC trên bộ công khai; đã triển khai trong hệ thống rủi ro tín dụng của Alipay.
- **Hạn chế:** Dữ liệu triển khai không công khai; cần văn bản, thứ mà nhiều bộ gian lận mở không có.

### [Fighting sampling bias: A framework for training and evaluating credit scoring models](https://doi.org/10.1016/j.ejor.2025.01.040)

`kozodoi-2025-sampling-bias` · Kozodoi et al. · *European Journal of Operational Research* · journal · Reject inference và selective labels · đã đọc: full-text

- **Phương pháp:** Bias-aware self-learning để huấn luyện và khung Bayes để đánh giá trên cả hồ sơ bị từ chối.
- **Dữ liệu:** Dữ liệu mô phỏng và dữ liệu thật của một tổ chức cho vay, có mẫu duyệt ngẫu nhiên.
- **Kết quả:** Reject inference chỉ cải thiện khiêm tốn; sửa khâu đánh giá hứa hẹn hơn, lợi nhuận tăng khoảng 8% khi dùng đánh giá Bayes để chọn tỷ lệ duyệt.
- **Hạn chế:** Cần dữ liệu hồ sơ bị từ chối; mẫu duyệt ngẫu nhiên hiếm khi công khai.

### [Best practices for responsible machine learning in credit scoring](https://doi.org/10.1007/s00521-025-11520-y)

`valdrighi-2025-best-practices` · Valdrighi et al. · *Neural Computing and Applications* · journal · Reject inference và selective labels · đã đọc: abstract

- **Phương pháp:** Tutorial và tổng quan không hệ thống về fairness, reject inference, explainability.
- **Dữ liệu:** Tài liệu.
- **Kết quả:** Gộp ba yêu cầu fairness, reject inference và explainability vào một quy trình thực hành.
- **Hạn chế:** Là tổng quan không hệ thống; không đo tương tác giữa ba yêu cầu theo abstract.

## 2024 (6)

### [Provably Powerful Graph Neural Networks for Directed Multigraphs](https://doi.org/10.1609/aaai.v38i10.29069)

`egressy-2024-multignn` · Egressy et al. · *AAAI 2024* · conference · AML · đã đọc: abstract

- **Phương pháp:** Thêm port numbering, ego ID và reverse message passing để GNN phát hiện được mọi mẫu đồ thị con có hướng.
- **Dữ liệu:** AML tổng hợp và một bộ phishing thật.
- **Kết quả:** F1 lớp thiểu số của GNN chuẩn tăng tới 30% trên AML; ngang hoặc hơn baseline cây và GNN.
- **Hạn chế:** Kết quả AML chính nằm trên dữ liệu tổng hợp. Một preprint 2026 cho rằng đồ thị test chứa giao dịch tương lai (xem G3.2).

### [FraudDiffuse: Diffusion-aided Synthetic Fraud Augmentation for Improved Fraud Detection](https://doi.org/10.1145/3677052.3698658)

`roy-2024-frauddiffuse` · Roy et al. · *ICAIF 2024* · conference · Dữ liệu tổng hợp · đã đọc: abstract

- **Phương pháp:** Diffusion lấy phân phối giao dịch hợp lệ làm prior, thêm contrastive loss để sinh mẫu gian lận gần biên quyết định.
- **Dữ liệu:** Không rõ từ abstract.
- **Kết quả:** Tác giả báo cáo vượt SMOTE, GAN và diffusion thường.
- **Hạn chế:** Abstract không cho biết cách chia dữ liệu theo thời gian, nên chưa biết lợi ích còn hay không khi mẫu gian lận đổi.

### [Operationalizing the Search for Less Discriminatory Alternatives in Fair Lending](https://doi.org/10.1145/3630106.3658912)

`gillis-2024-lda` · Gillis et al. · *FAccT 2024* · conference · Fairness và LDA · đã đọc: abstract

- **Phương pháp:** Tối ưu chính xác mô hình tuyến tính ít phân biệt nhất dưới ràng buộc hiệu năng; có thể chứng nhận không tồn tại phương án thay thế.
- **Dữ liệu:** Các bộ tài chính tiêu dùng thật (tên cụ thể không có trong abstract).
- **Kết quả:** Mô hình có thể gây phân biệt không cần thiết ở nhiều chế độ triển khai; phương pháp phát hiện hoặc bác bỏ sự tồn tại của LDA.
- **Hạn chế:** Giới hạn ở mô hình tuyến tính; abstract không đề cập độ bền của LDA qua thời gian.

### [Evaluating Fairness in Transaction Fraud Models: Fairness Metrics, Bias Audits, and Challenges](https://doi.org/10.1145/3677052.3698666)

`kamalaruban-2024-fraud-fairness` · Kamalaruban et al. · *ICAIF 2024* · conference · Gian lận giao dịch · đã đọc: full-text

- **Phương pháp:** Kiểm toán bias của LightGBM theo nhóm metric bảo vệ và chất lượng dịch vụ, có chuẩn hóa.
- **Dữ liệu:** Sparkov và IBMCard, đều tổng hợp.
- **Kết quả:** Bias chỉ lộ ra sau khi chuẩn hóa ở nhiều metric; bỏ biến giới tính không giảm bias.
- **Hạn chế:** Tác giả nêu: chỉ dùng dữ liệu tổng hợp và chỉ xét giới tính, chưa xét giao thoa nhiều thuộc tính.

### [Assessment of catastrophic forgetting in continual credit card fraud detection](https://doi.org/10.1016/j.eswa.2024.123445)

`lebichot-2024-forgetting` · Lebichot et al. · *Expert Systems with Applications* · journal · Gian lận giao dịch · đã đọc: abstract

- **Phương pháp:** Đo plasticity và stability của học liên tục trên luồng có phản hồi trễ; so sánh 6 chiến lược, 13 mô hình.
- **Dữ liệu:** Hơn 50 triệu giao dịch thương mại điện tử trong năm tháng (Worldline).
- **Kết quả:** Đưa ra ma trận plasticity/stability để lượng hóa việc quên và đánh đổi giữa học mẫu mới và nhớ mẫu cũ.
- **Hạn chế:** Dữ liệu độc quyền; chỉ năm tháng.

### [Drift-Resilient TabPFN: In-Context Learning Temporal Distribution Shifts on Tabular Data](https://doi.org/10.52202/079017-3134)

`helli-2024-drift-tabpfn` · Helli et al. · *NeurIPS 2024* · conference · Tabular foundation model và drift · đã đọc: abstract

- **Phương pháp:** PFN với prior là structural causal model trôi dần theo thời gian.
- **Dữ liệu:** 18 bộ tổng hợp và thật.
- **Kết quả:** So với baseline mạnh nhất, accuracy tăng từ 0.688 lên 0.744 và ROC-AUC từ 0.786 lên 0.832, calibration tốt hơn.
- **Hạn chế:** Chỉ dữ liệu nhỏ đến vừa; abstract không nêu danh mục tín dụng theo thời điểm giải ngân.

## 2023 (8)

### [Realistic Synthetic Financial Transactions for Anti-Money Laundering Models](https://doi.org/10.52202/075280-1300)

`altman-2023-amlworld` · Altman et al. · *NeurIPS 2023 (Datasets and Benchmarks)* · conference · AML · đã đọc: abstract

- **Phương pháp:** Bộ sinh giao dịch agent-based được hiệu chỉnh theo dữ liệu thật; so sánh mô hình AML.
- **Dữ liệu:** AMLWorld (IBM AML), tổng hợp, công khai.
- **Kết quả:** Cung cấp bộ dữ liệu chuẩn có nhãn đầy đủ, điều dữ liệu thật không có vì nhiều vụ rửa tiền không bao giờ bị phát hiện.
- **Hạn chế:** Dữ liệu tổng hợp từ một bộ sinh; abstract không báo cáo kiểm chứng việc chuyển sang ngân hàng thật.

### [Fighting Money Laundering With Statistics and Machine Learning](https://doi.org/10.1109/access.2023.3239549)

`jensen-2023-aml-review` · Jensen & Iosifidis · *IEEE Access* · journal · AML · đã đọc: abstract

- **Phương pháp:** Tổng quan; tách hai bài toán: client risk profiling và suspicious behavior flagging.
- **Dữ liệu:** Tài liệu về AML trong ngân hàng.
- **Kết quả:** Tài liệu còn ít; thách thức lớn là thiếu dữ liệu công khai. Hướng mở gồm dữ liệu tổng hợp, bán giám sát, interpretability và fairness.
- **Hạn chế:** Là tổng quan, không có thực nghiệm so sánh mới theo abstract.

### [Diga: Guided Diffusion Model for Graph Recovery in Anti-Money Laundering](https://doi.org/10.1145/3580305.3599806)

`li-2023-diga` · Li et al. · *KDD 2023* · conference · AML · đã đọc: abstract

- **Phương pháp:** Diffusion có dẫn hướng, bán giám sát, trên đồ thị con lấy bằng biased K-hop PageRank.
- **Dữ liệu:** Dữ liệu công nghiệp (WeBank) và dữ liệu công khai.
- **Kết quả:** Tác giả báo cáo hiệu quả và hiệu suất tốt trên cả dữ liệu công nghiệp và công khai; nêu rõ nhãn rất hiếm so với hàng trăm triệu tài khoản.
- **Hạn chế:** Dữ liệu ngân hàng không công khai nên không tái lập được phần chính.

### [FinDiff: Diffusion Models for Financial Tabular Data Generation](https://doi.org/10.1145/3604237.3626876)

`sattarov-2023-findiff` · Sattarov et al. · *ICAIF 2023* · conference · Dữ liệu tổng hợp · đã đọc: abstract

- **Phương pháp:** Diffusion cho dữ liệu bảng tài chính hỗn hợp, mã hóa thuộc tính bằng embedding.
- **Dữ liệu:** Ba bộ tài chính thật (hai công khai, một độc quyền).
- **Kết quả:** Tác giả báo cáo dữ liệu sinh có fidelity, privacy và utility tốt so với baseline.
- **Hạn chế:** Abstract không nói tới đánh giá theo thời gian hay calibration của mô hình huấn luyện trên dữ liệu sinh.

### [Interpretable machine learning for imbalanced credit scoring datasets](https://doi.org/10.1016/j.ejor.2023.06.036)

`chen-2023-imbalance-xai` · Chen et al. · *European Journal of Operational Research* · journal · Explainability và dữ liệu thay thế · đã đọc: abstract

- **Phương pháp:** Tăng dần mức mất cân bằng lớp rồi đo độ ổn định của LIME và SHAP.
- **Dữ liệu:** Thế chấp nhà ở Anh 2016–2020 (European Datawarehouse) và hai bộ credit scoring mở.
- **Kết quả:** Giải thích của LIME và SHAP kém ổn định hơn khi lớp vỡ nợ càng hiếm.
- **Hạn chế:** Theo abstract, chỉ xét mất cân bằng lớp, chưa xét drift theo thời gian hay việc huấn luyện lại.

### [GADBench: Revisiting and Benchmarking Supervised Graph Anomaly Detection](https://doi.org/10.52202/075280-1289)

`tang-2023-gadbench` · Tang et al. · *NeurIPS 2023 (Datasets and Benchmarks)* · conference · Gian lận giao dịch · đã đọc: abstract

- **Phương pháp:** So sánh 29 mô hình phát hiện node bất thường có giám sát trên đồ thị tĩnh.
- **Dữ liệu:** 10 bộ đồ thị thật, tới khoảng 6 triệu node.
- **Kết quả:** Tree ensemble cộng gộp láng giềng đơn giản có thể vượt các GNN mới nhất thiết kế riêng cho bài toán này.
- **Hạn chế:** Chỉ xét đồ thị tĩnh, nên không trả lời được về drift và nhãn trễ.

### [Semi-supervised Credit Card Fraud Detection via Attribute-Driven Graph Representation](https://doi.org/10.1609/aaai.v37i12.26702)

`xiang-2023-gtan` · Xiang et al. · *AAAI 2023* · conference · Gian lận giao dịch · đã đọc: abstract

- **Phương pháp:** Gated Temporal Attention Network trên đồ thị giao dịch theo thời gian, học bán giám sát.
- **Dữ liệu:** Một bộ giao dịch thật và hai bộ gian lận công khai.
- **Kết quả:** GTAN vượt baseline trên ba bộ dữ liệu và vẫn tốt khi chỉ có tỷ lệ nhỏ giao dịch có nhãn.
- **Hạn chế:** Thiếu nhãn được mô tả là do chi phí gán nhãn; abstract không đề cập nhãn trễ hay nhãn chỉ có ở giao dịch được điều tra.

### [Benchmarking Distribution Shift in Tabular Data with TableShift](https://doi.org/10.52202/075280-2324)

`gardner-2023-tableshift` · Gardner et al. · *NeurIPS 2023 (Datasets and Benchmarks)* · conference · Tabular foundation model và drift · đã đọc: abstract

- **Phương pháp:** Benchmark distribution shift cho phân loại nhị phân dạng bảng.
- **Dữ liệu:** 15 tác vụ gồm tài chính, giáo dục, y tế, chính sách công.
- **Kết quả:** Độ chính xác ID và OOD có quan hệ tuyến tính; phương pháp robust giảm shift gap nhưng mất độ chính xác ID; shift gap gắn chặt với thay đổi phân phối nhãn.
- **Hạn chế:** Tài chính chỉ là một phần; công bố trước thế hệ tabular foundation model 2025–2026.
