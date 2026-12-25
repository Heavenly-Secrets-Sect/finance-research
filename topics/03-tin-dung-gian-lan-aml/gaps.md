# Khoảng trống nghiên cứu: tín dụng, gian lận, AML

Ngày tra: 2026-12-25. Truy vấn chạy trên WebSearch, arXiv API và OpenAlex. "Chưa tìm thấy" chỉ có nghĩa là chưa thấy trong phạm vi đã tra.

Preprint chỉ được dùng ở đây làm phản chứng hoặc công trình gần nhất, và luôn có nhãn "(preprint)".

| Mã | Gap | Loại | Độ tin cậy | Khả thi cho nhóm cao học |
|---|---|---|---|---|
| G3.1 | Mức PD của TFM theo thời gian giải ngân | chưa thực nghiệm | cao | cao |
| G3.2 | Kết luận AML có giữ được giữa các bộ sinh không | chưa thực nghiệm | trung bình–cao | cao |
| G3.3 | Reject inference khi dân số người vay thay đổi | chưa thực nghiệm | trung bình–cao | cao |
| G3.4 | GNN cho AML khi nhãn trễ và chỉ có ở ca được điều tra | chưa thực nghiệm | trung bình | trung bình–cao |
| G3.5 | Lợi ích fairness của LDA có bền qua các năm không | chưa thực nghiệm | trung bình | trung bình–cao |
| G3.6 | Lý do từ chối đổi bao nhiêu giữa các mô hình tốt ngang nhau | chưa nghiên cứu | trung bình | cao |
| G3.7 | Dữ liệu sinh thêm có giúp khi test ở tương lai không | kết quả mâu thuẫn | trung bình | cao |
| G3.8 | Giảm bias trong AML có làm hỏng hàng đợi điều tra không | chưa thực nghiệm | trung bình–thấp | trung bình |

## G3.1. Mức xác suất vỡ nợ của tabular foundation model theo thời gian

- **Khoảng trống**: chưa thấy nghiên cứu đo calibration của PD do TFM thế hệ 2025–2026 sinh ra trên các vintage (nhóm khoản vay cùng thời điểm giải ngân) tương lai, với khoảng chờ nhãn đủ dài, và so các cách recalibration khi có ít ca vỡ nợ.
- **Loại**: chưa thực nghiệm. Vấn đề đã được nêu tên, chưa có kiểm chứng.
- **Bằng chứng**:
  - `purucker-2026-beyondarena` có tác vụ tín dụng chia theo thời gian, nhưng chấm phân loại nhị phân bằng ROC AUC. ROC AUC không đo mức PD.
  - `helli-2024-drift-tabpfn` báo cáo calibration tốt hơn dưới drift, nhưng trên các bộ dữ liệu chung nhỏ và vừa.
  - `peng-2026-drift-survival` đo calibration dưới drift trong tín dụng, nhưng drift là mô phỏng và abstract không nhắc TFM.
  - Truy vấn: "tabular foundation model TabPFN out-of-time validation credit default probability calibration drift loan vintage"; "recalibration tabular foundation models TabPFN TabICL temporal shift probability calibration prior shift imbalance 2026"; arXiv `abs:credit AND abs:"tabular foundation" AND (abs:calibration OR abs:temporal)`.
- **Công trình gần nhất**:
  - Baesens et al., arXiv 2605.18147 (preprint). So 33 mô hình trên 14 bộ PD bằng 5-fold cross-validation. TabPFN-3 đứng đầu AUC nhưng dự báo PD trung bình thấp hơn thực tế ở cả 14 bộ, lệch trung bình 1.42 điểm phần trăm. Tác giả nêu việc kiểm tra recalibration theo thời gian là việc tương lai.
  - Tanna et al., arXiv 2605.18635 (preprint). Có chia LendingClub theo thời gian, nhưng không calibrate.
  - PaMIR, arXiv 2610.03259 (preprint). Mô phỏng nhãn trễ trên 19 bộ, nhưng không có lịch thật và chưa chạy TFM. **Lộ trình của họ gồm cả hai việc này, nên gap có thể đóng sớm.**
  - Lee et al., PMLR 306 (ICML 2026): điều chỉnh posterior khi label shift cho mô hình dựa trên TabPFN, đánh giá trên OpenML. Nên dùng làm baseline.
- **Thực nghiệm đề xuất**:
  - Câu hỏi: sai lệch PD của TFM có lớn dần theo khoảng cách thời gian không? Cách sửa nào còn hiệu quả khi ít ca vỡ nợ?
  - Dữ liệu: LendingClub (công khai) và Freddie Mac loan-level (cần kiểm điều khoản). Train trên vintage cũ, chừa khoảng trống bằng thời gian đáo hạn, test trên từng vintage sau.
  - Mô hình: TabPFN và TabICL bản mở mới nhất; baseline là logistic regression, CatBoost, LightGBM.
  - Can thiệp: không sửa, Platt, isotonic, chỉnh theo tỷ lệ nền, context gần nhất so với context cân bằng.
  - Metric: observed trừ predicted PD theo vintage, Brier, log-loss, độ dốc calibration, thêm AUC.
  - Bác bỏ giả thuyết nếu: khoảng tin cậy bootstrap theo vintage của sai lệch PD không khác giữa TFM và CatBoost, hoặc không tăng theo thời gian.
- **Khả thi**: cao. Context vài nghìn dòng hợp GPU Colab/Kaggle; cần chạy ít lần tái tạo context thay vì theo từng hồ sơ. Rủi ro: LendingClub chỉ giữ khoản đã đóng sẽ làm vintage mới lệch về vỡ nợ sớm; phải dùng kỳ hạn cố định.
- **Độ tin cậy của gap**: cao. Hai công trình gần nhất tự nêu đây là việc chưa làm. Rủi ro chính là bị làm trước.

## G3.2. Kết luận về mô hình AML có giữ được giữa các bộ sinh dữ liệu không

- **Khoảng trống**: chưa thấy nghiên cứu (a) đo độ nhất quán thứ hạng mô hình giữa nhiều bộ sinh AML độc lập dưới cùng một giao thức chỉ dùng thông tin quá khứ, và (b) huấn luyện ở bộ sinh này rồi test ở bộ sinh khác với không gian đặc trưng chung.
- **Loại**: chưa thực nghiệm.
- **Bằng chứng**:
  - `rico-2026-taml` và `hong-2026-doit` dùng nhiều bộ, nhưng mỗi bộ được huấn luyện và test riêng.
  - `chen-2026-transxion` cho thấy đổi cách sinh ca bất hợp pháp làm AP của Multi-GIN giảm từ 0.638 xuống 0.512 trên cùng nền AMLWorld. Điều này gợi ý kết luận phụ thuộc bộ sinh.
  - `johannessen-2025-hmpnn` dùng dữ liệu thật nhưng chia ngẫu nhiên và không công khai.
  - Truy vấn: "anti-money laundering GNN cross-dataset generalization train on one synthetic generator test on another"; "synthetic to real transfer money laundering detection sim-to-real pretrain 2025 2026"; "compare model ranking consistency across synthetic AML benchmarks rank correlation"; arXiv `abs:"money laundering" AND abs:synthetic AND (abs:transfer OR abs:generalization OR abs:"cross-dataset")`.
- **Công trình gần nhất**:
  - AMLNet, arXiv 2509.11595 (preprint). Có mục "cross-dataset", nhưng thực ra huấn luyện lại từ đầu trên SynthAML với chia ngẫu nhiên 80/20. Đây không phải chuyển giao.
  - `altman-2023-amlworld`: có pretrain ở bộ tỷ lệ bất hợp pháp cao (HI) rồi dùng lại hoặc fine-tune ở bộ thấp (LI), và gợi ý pretrain trên dữ liệu tổng hợp trước khi fine-tune trên dữ liệu thật. Nhưng HI và LI cùng một bộ sinh.
  - Relvas et al., arXiv 2611.18914 (preprint). Trên IBM AML HI-Small, luật "đánh dấu mọi giao dịch từ ngày 10" đã đạt F1 0.482, và LightGBM chỉ dùng quá khứ đạt ngang F1 đã công bố của GNN. Bài này chỉ xét một bộ sinh AML.
  - Tide, arXiv 2603.01863 (preprint). Thứ hạng LightGBM và XGBoost đảo khi đổi tỷ lệ bất hợp pháp trong cùng bộ sinh.
- **Thực nghiệm đề xuất**:
  - Câu hỏi: biết mô hình nào thắng ở bộ A thì đoán được gì về bộ B?
  - Dữ liệu: AMLWorld, SAML-D, TransXion, thêm Tide hoặc AMLNet. Tất cả tổng hợp và công khai. Elliptic++ chỉ dùng làm phép thử phụ vì là crypto.
  - Mô hình: LightGBM với đặc trưng quá khứ, XGBoost, GraphSAGE, Multi-GNN. Bỏ phần đuôi mô phỏng của AMLWorld.
  - Metric: AP, precision@k; Kendall tau giữa các thứ hạng; tỷ lệ AP chuyển giao trên AP huấn luyện tại chỗ.
  - Bác bỏ giả thuyết "thứ hạng không bền" nếu Kendall tau cao và khoảng tin cậy qua seed không chứa 0 ở đa số cặp bộ sinh.
- **Khả thi**: cao cho bản nhỏ của các bộ dữ liệu; phần tốn công nhất là thống nhất đặc trưng. Kết quả vẫn không chứng minh được gì về ngân hàng thật, cần ghi rõ.
- **Độ tin cậy của gap**: trung bình–cao. Bốn truy vấn không thấy phản chứng, nhưng lĩnh vực ra paper rất nhanh và nhiều paper AML nằm ở venue nhỏ.

## G3.3. Reject inference khi dân số người vay thay đổi

- **Khoảng trống**: chưa thấy nghiên cứu so các chiến lược reject inference và duyệt thử ngẫu nhiên trong vòng lặp huấn luyện lại có drift theo lịch thật, đánh giá trên hồ sơ mới đến, và báo cáo chênh lệch giữa các nhóm.
- **Loại**: chưa thực nghiệm.
- **Bằng chứng**:
  - `scarone-2026-illusion` giả định phân phối dừng, đánh giá trên tập huấn luyện tích lũy, và ghi cả ba việc (drift, đánh giá trên lô mới, chênh lệch nhân khẩu) là hạn chế hoặc việc tương lai.
  - `valdrighi-2026-longterm-fairness` giả định động lực nhóm dừng. `valdrighi-2026-performative` xét thay đổi do mô hình gây ra, không phải chu kỳ kinh tế.
  - `kozodoi-2025-sampling-bias` có mẫu ngẫu nhiên thật, nhưng dữ liệu của một tổ chức.
  - Truy vấn: "reject inference fairness demographic disparities feedback loop credit scoring 2025 2026"; "reject inference temporal drift credit scoring evaluation exploration random approvals"; "reject inference TabPFN OR tabular foundation model selection bias"; arXiv `abs:"reject inference" AND abs:fairness`.
- **Công trình gần nhất**: `scarone-2026-illusion`. Ngoài ra có abstract hội thảo của Edinburgh Credit Research Centre, "Reject Inference: Amplifying Bias or Achieving Fairness in Credit Scoring?" (chưa thấy bản xuất bản), đo fairness của vài cách reject inference trên LendingClub. Vì vậy **riêng phần fairness không còn mới**; điểm mới là kết hợp với drift và vòng lặp.
- **Thực nghiệm đề xuất**:
  - Dữ liệu: LendingClub theo tháng giải ngân. Coi khoản đã duyệt là toàn bộ dân số, rồi giả lập việc từ chối để biết nhãn thật. Đây là bán mô phỏng.
  - So sánh: bỏ qua, extrapolation, fuzzy augmentation, BASL, duyệt ngẫu nhiên 2% và 5%.
  - Đối chứng: cùng thiết kế nhưng xáo thứ tự thời gian, để tách tác động của drift.
  - Metric: recall và Brier trên lô mới, lợi nhuận, chênh lệch tỷ lệ duyệt giữa nhóm (biến thay thế, vì LendingClub thiếu thuộc tính nhạy cảm trực tiếp theo hiểu biết của nhóm; cần kiểm lại).
  - Bác bỏ nếu thứ hạng chiến lược giống nhau giữa thứ tự thật và thứ tự xáo.
- **Khả thi**: cao, chạy được bằng CPU. Điểm yếu: người bị LendingClub từ chối thật sự không có nhãn, nên kết luận chỉ đúng trong mô phỏng.
- **Độ tin cậy của gap**: trung bình–cao, vì tác giả công trình gần nhất tự nêu.

## G3.4. GNN cho AML khi nhãn đến trễ và chỉ có ở ca được điều tra

- **Khoảng trống**: chưa thấy so sánh GNN với gradient boosting trong vòng lặp mà mỗi ngày chỉ k cảnh báo được điều tra, chỉ các ca đó có nhãn, và nhãn đến sau nhiều tuần.
- **Loại**: chưa thực nghiệm.
- **Bằng chứng**:
  - `lebichot-2024-forgetting` có phản hồi trễ nhưng cho gian lận thẻ và dữ liệu độc quyền.
  - `deprez-2025-continual-aml` và `bashir-2026-fc2l` học liên tục trên đồ thị; abstract không đề cập nhãn trễ hay ngân sách cảnh báo.
  - `hong-2026-doit` có ngân sách rà soát nhưng mô hình cố định và nhãn đầy đủ.
  - Truy vấn: "fraud detection label delay selective labels concept drift benchmark 2025 2026"; "fraud detection graph neural network alert-review selective labeling feedback loop limited investigation budget verification latency"; arXiv `abs:"fraud detection" AND (abs:"selective labeling" OR abs:"feedback loop" OR abs:"verification latency")`.
- **Công trình gần nhất**:
  - Oni (2026), FUDMA Journal of Accounting and Finance Research. Bài ở tạp chí nhỏ, không đưa vào danh mục. Mô phỏng nhãn trễ 0–90 ngày và vòng lặp k cảnh báo trên SAML-D và Elliptic với mô hình tuyến tính và cây. Tác giả nói rõ chưa xét mô hình đồ thị. **Phần cho mô hình cây đã có người làm, nên gap chỉ còn ở GNN.**
  - Dhama, arXiv 2605.29272 (preprint): ước lượng hiệu chỉnh nhãn thiếu trong mạng thanh toán, thiên về lý thuyết.
  - Kothandaraman, arXiv 2612.19729 (preprint): khi nào nên huấn luyện lại với nhãn trễ, chỉ dùng LightGBM và giả định cuối cùng mọi nhãn đều có.
- **Thực nghiệm đề xuất**:
  - Câu hỏi: lợi thế của GNN, nếu có, mất đi bao nhiêu khi nhãn trễ và bị chọn lọc? Láng giềng chưa có nhãn có làm GNN hại hơn cây không?
  - Dữ liệu: SAML-D và AMLWorld, công khai. Trễ 0, 30, 60, 90 ngày trên SAML-D; AMLWorld quá ngắn nên chỉ thử trễ vài ngày.
  - Baseline: LightGBM với đặc trưng quá khứ, GraphSAGE, Multi-GNN; ba cách xử lý ca chưa điều tra (bỏ, coi là sạch, positive-unlabelled); thêm vài phần trăm cảnh báo ngẫu nhiên.
  - Metric: số ca đúng trên 100 cảnh báo, AP.
  - Bác bỏ nếu mức giảm của GNN và LightGBM không khác nhau qua các seed.
- **Khả thi**: trung bình–cao. Huấn luyện lại GNN nhiều vòng tốn GPU; nên dùng mẫu con và ít mốc huấn luyện lại.
- **Độ tin cậy của gap**: trung bình. Phần hẹp này chưa thấy ai làm, nhưng đóng góp có thể bị xem là mở rộng.

## G3.5. Lợi ích fairness của LDA có bền qua các năm không

- **Khoảng trống**: chưa thấy nghiên cứu chọn LDA ở năm t rồi kiểm tra xem mức giảm chênh lệch còn lại bao nhiêu ở năm t+1, t+2 trên dữ liệu cho vay.
- **Loại**: chưa thực nghiệm.
- **Bằng chứng**:
  - `hays-2026-lda-stopping` cho bảo đảm thống kê khi tìm LDA, nhưng gắn với một phân phối dữ liệu.
  - `gillis-2024-lda` và `laufer-2025-lda`: abstract không đề cập độ bền theo thời gian.
  - `gardner-2023-tableshift` cho thấy hiệu năng ngoài phân phối giảm, nhưng không nói về LDA.
  - Truy vấn: "less discriminatory algorithm out-of-time stability fairness gains persist temporal distribution shift lending HMDA"; "fair lending less discriminatory alternative model evaluated on later years mortgage fairness under temporal drift multiplicity".
- **Công trình gần nhất**:
  - Samad et al., arXiv 2506.01594 (preprint): lặp lại một phân tích cũ với HMDA 2021. Theo abstract, đây là so sánh giữa họ mô hình, không theo dõi một mô hình qua các năm.
  - Liu, arXiv 2611.11783 (preprint): "fairness drift" trong định giá nhà để tính thuế. Cùng ý tưởng, khác lĩnh vực và không phải LDA.
- **Thực nghiệm đề xuất**:
  - Dữ liệu: HMDA nhiều năm, công khai, có chủng tộc và giới. Nhãn là kết quả hồ sơ, không phải vỡ nợ; đây là hạn chế lớn.
  - Thiết kế: huấn luyện nhiều mô hình LightGBM và logistic khác seed/siêu tham số ở năm t; chọn LDA trong nhóm gần tốt nhất; đo ở các năm sau.
  - Baseline: mô hình tốt nhất về độ chính xác, và mô hình chọn ngẫu nhiên trong nhóm.
  - Metric: tỷ lệ lợi ích fairness còn giữ được, AUC, xếp hạng LDA qua năm.
  - Bác bỏ giả thuyết "lợi ích phai" nếu tỷ lệ giữ được gần 1 và khoảng tin cậy hẹp.
- **Khả thi**: trung bình–cao, chủ yếu CPU. Lấy mẫu theo bang để giảm kích thước.
- **Độ tin cậy của gap**: trung bình. Mới tra hai truy vấn và chưa quét tạp chí luật–kinh tế.

## G3.6. Lý do từ chối đổi bao nhiêu giữa các mô hình tốt ngang nhau

- **Khoảng trống**: chưa thấy đo mức thay đổi của top-k lý do từ chối cho cùng một người khi thay mô hình bằng một mô hình có hiệu năng tương đương, gồm cả thay sang LDA hoặc sang TFM với context khác.
- **Loại**: chưa nghiên cứu.
- **Bằng chứng**:
  - `chen-2023-imbalance-xai` và `ballegeer-2025-idcs-stability` đo độ ổn định khi đổi mức mất cân bằng, không khi đổi mô hình tương đương.
  - Truy vấn: "adverse action reasons consistency model multiplicity retraining credit scoring explanations Rashomon less discriminatory alternative"; "SHAP explanation stability model retraining temporal drift credit scoring reason codes change over vintages"; arXiv `(abs:credit OR abs:lending) AND abs:multiplicity AND abs:explanations`.
- **Công trình gần nhất**:
  - "SHAP Stability in Credit Risk Management", Risks 2025, 13(12), 238: huấn luyện 100 mô hình XGBoost khác seed trên Taiwan Default. Thứ hạng SHAP nhất quán ở năm đặc trưng mạnh nhất (Kendall's W = 0.93) và kém ở sáu đặc trưng tầm trung (0.34). Mới đọc abstract. Đây là phản chứng mạnh nhất; phần còn lại là mức cá nhân, khác họ mô hình và LDA.
  - Cavus, arXiv 2603.11750 (preprint): calibration ảnh hưởng tới bất đồng *dự đoán* giữa các mô hình tương đương trên chín danh mục tín dụng, không xét lý do.
  - John, arXiv 2511.03807 (preprint): SHAP thích ứng dưới drift.
- **Thực nghiệm đề xuất**:
  - Dữ liệu: Taiwan Default, GMSC, LendingClub.
  - Thiết kế: lập nhóm mô hình có AUC chênh không quá một ngưỡng định trước; chỉ xét người bị mọi mô hình từ chối; tính top-4 lý do.
  - Baseline: thay đổi do nhiễu của chính SHAP trên cùng một mô hình.
  - Metric: Jaccard top-4, tỷ lệ người đổi lý do số 1, chia theo nhóm nhân khẩu.
  - Bác bỏ nếu mức đổi giữa mô hình không lớn hơn nhiễu của SHAP.
- **Khả thi**: cao, dữ liệu nhỏ. SHAP cho TFM chậm, nên chỉ chạy trên mẫu vài trăm hồ sơ.
- **Độ tin cậy của gap**: trung bình. Tài liệu Rashomon rất rộng, có thể đã có kết quả gần ở ngoài tín dụng.

## G3.7. Dữ liệu sinh thêm có giúp khi test ở tương lai không

- **Khoảng trống**: chưa thấy so sánh có kiểm soát giữa SMOTE, CTGAN, diffusion và cách đơn giản (class weight, chỉnh ngưỡng) trên cùng mô hình cây, với chia theo thời gian, đo cả calibration.
- **Loại**: kết quả mâu thuẫn.
- **Bằng chứng**:
  - `roy-2024-frauddiffuse` và `sattarov-2023-findiff` báo cáo lợi ích; abstract không cho biết đánh giá theo thời gian.
  - `elbadraoui-2026-leakage-controlled` cho thấy đánh giá theo thời gian và kiểm soát rò rỉ làm đổi kết luận, nhưng không xét dữ liệu sinh thêm.
  - Truy vấn: "synthetic tabular data generators credit default out-of-time evaluation temporal shift utility calibration fairness"; "synthetic oversampling CTGAN TabDDPM fraud detection temporal split chronological does augmentation help gradient boosting"; arXiv `abs:synthetic AND abs:credit AND abs:tabular AND abs:drift` (không có kết quả).
- **Công trình gần nhất**:
  - PaMIR, arXiv 2610.03259 (preprint): có bộ kiểm tra dữ liệu sinh chống rò rỉ, nhưng chỉ chạy cross-validation; chạy dưới luồng thời gian nằm trong lộ trình.
  - EmDT, arXiv 2603.13566 (preprint): sinh mẫu gian lận bằng diffusion transformer rồi huấn luyện mô hình cây.
  - Một nghiên cứu 2025 ghép CTGAN với transformer có chia theo thời gian (biết qua kết quả tìm kiếm), nhưng không tách riêng tác dụng của việc sinh dữ liệu.
- **Thực nghiệm đề xuất**:
  - Dữ liệu: IEEE-CIS và BAF (Kaggle), có thứ tự thời gian.
  - Thiết kế: 2×2, gồm chia ngẫu nhiên hay theo thời gian, và có hay không có dữ liệu sinh; chỉ fit bộ sinh trên tập train.
  - Mô hình: LightGBM được tinh chỉnh với cùng ngân sách ở mọi nhánh.
  - Metric: AP, recall ở tỷ lệ báo động cố định, Brier sau recalibration.
  - Bác bỏ giả thuyết "lợi ích biến mất khi test ở tương lai" nếu mức tăng AP theo thời gian không nhỏ hơn mức tăng khi chia ngẫu nhiên.
- **Khả thi**: cao; huấn luyện CTGAN và diffusion hợp với một GPU nếu lấy mẫu.
- **Độ tin cậy của gap**: trung bình. Có nhiều paper ứng dụng ở venue nhỏ chưa quét hết.

## G3.8. Giảm bias trong AML và chất lượng hàng đợi điều tra

- **Khoảng trống**: chưa thấy nghiên cứu áp dụng và so các phương pháp *giảm* bias cho mô hình AML, rồi đo tác động ở ngân sách điều tra cố định.
- **Loại**: chưa thực nghiệm.
- **Bằng chứng**:
  - `multerer-2026-aml-fairness` chỉ đo bias, với thuộc tính quốc gia suy từ tên ngân hàng trong dữ liệu tổng hợp.
  - `kamalaruban-2024-fraud-fairness` làm cho gian lận thẻ và nêu cần xét giao thoa nhiều thuộc tính.
  - `jensen-2023-aml-review` xếp fairness vào hướng mở.
  - Truy vấn: "fairness bias audit anti-money laundering transaction monitoring false positive rate nationality groups 2025 2026"; "AML synthetic benchmark demographic fairness GNN over-flagging protected groups bias mitigation".
- **Công trình gần nhất**: `multerer-2026-aml-fairness`; và "Explainable and fair anti-money laundering models using a reproducible SHAP framework for financial institutions" (Discover Artificial Intelligence, 2026), mới biết qua kết quả tìm kiếm, trang bài trả lỗi 503 khi mở. **Cần đọc bài này trước khi chọn gap.**
- **Thực nghiệm đề xuất**:
  - Dữ liệu: TransXion, vì có hồ sơ thực thể (công khai). AMLgentex, arXiv 2506.13989 (preprint), cho phép tự cấu hình dân số.
  - So sánh: không can thiệp, reweighting, ngưỡng theo nhóm, ràng buộc khi huấn luyện.
  - Metric: tỷ lệ báo động nhầm theo nhóm, precision@k, số ca tìm được.
  - Bác bỏ nếu giảm được chênh lệch mà precision@k không giảm đáng kể.
- **Khả thi**: trung bình về kỹ thuật. **Hạn chế căn bản**: bias trong dữ liệu tổng hợp là do người thiết kế bộ sinh đặt vào. Kết quả chỉ nói về phương pháp, không nói về phân biệt đối xử ngoài đời.
- **Độ tin cậy của gap**: trung bình–thấp.

## Hướng đã xét nhưng loại

- **"TFM chưa được thử cho chấm điểm tín dụng"**: sai. Đã có Baesens et al. và Tanna et al. (preprint) cùng các tác vụ tín dụng trong `purucker-2026-beyondarena`. Thu hẹp thành G3.1.
- **"Chưa có nghiên cứu về nhãn trễ trong AML"**: sai, đã có Oni (2026). Thu hẹp thành G3.4.
- **"Federated learning cho AML chưa xét mẫu hình thay đổi"**: `bashir-2026-fc2l` đã làm. Losavio et al., arXiv 2610.35996 (preprint, nhận ở workshop ICAIF 2026) đã đo giá trị của từng mức chia sẻ dữ liệu dưới privacy.
- **"Benchmark AML crypto có lối tắt không"**: Uddin, arXiv 2611.29744 (preprint) đã kiểm toán Elliptic2 và Elliptic++.
- **"Dữ liệu ngân hàng thật cho AML"**: gap có thật nhưng nhóm sinh viên không làm được nếu thiếu đối tác, vì dữ liệu không công khai.
