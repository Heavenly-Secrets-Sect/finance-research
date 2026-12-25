# Khoảng trống nghiên cứu: ngân hàng, fintech, crypto

Ngày tra: **2026-12-25**. Mã `key` trỏ tới `papers.json`. Preprint và working paper chỉ xuất hiện ở đây, có ghi nhãn, với vai trò phản chứng hoặc công trình gần nhất.

"Chưa tìm thấy" nghĩa là chưa thấy trong các truy vấn đã ghi, không có nghĩa là chưa ai làm. Với đa số nguồn, tôi chỉ đọc abstract hoặc đọc thêm phần hạn chế. Trước khi chốt đề tài, cần đọc toàn văn các công trình ở mục "Công trình gần nhất".

## Tóm tắt theo ưu tiên

| Mã | Gap | Loại | Khả thi với nhóm sinh viên CS | Độ tin cậy |
|---|---|---|---|---|
| G5.1 | Stress test DeFi khi nhiều tài sản tương quan cùng lệch giá, tính trên nhiều giao thức | chưa thực nghiệm | Khá, nặng phần dữ liệu | Trung bình–cao |
| G5.2 | Người gửi tiền LLM có dự báo được dòng tiền gửi thật của từng ngân hàng không | chưa thực nghiệm | Cao | Trung bình–cao |
| G5.3 | Vì sao các benchmark tác tử khai thác smart contract cho kết quả trái ngược | kết quả mâu thuẫn | Trung bình, cần tiền API | Trung bình–cao |
| G5.4 | Dự báo depeg có chuyển được sang sự kiện và cơ chế chưa thấy không | chưa thực nghiệm | Cao | Trung bình |
| G5.5 | Bảng cân đối hay mô hình kinh doanh giải thích run 2023 tốt hơn khi dự báo ex ante | kết quả mâu thuẫn | Cao | Trung bình |
| G5.6 | ePBS làm thị trường builder bớt hay thêm tập trung | chưa thực nghiệm | Phải chờ mainnet | Cao, nhưng có hạn dùng |
| G5.7 | Hành vi đổi token kho bạc theo loại người nắm giữ khi căng thẳng | chưa thực nghiệm | Trung bình, mẫu nhỏ | Trung bình |
| G5.8 | Dữ liệu NDFI mới trong Call Report có giúp dự báo rủi ro ngân hàng không | chưa thực nghiệm | Dễ lấy dữ liệu, chuỗi ngắn | Trung bình–thấp |

Nếu chỉ chọn một: **G5.2** rẻ và gọn nhất. **G5.1** có đóng góp lớn hơn nhưng tốn công dữ liệu.

---

## G5.1 — Stress test cho đòn bẩy vòng lặp: nhiều tài sản, nhiều giao thức

**Khoảng trống.** Chưa tìm thấy mô phỏng nào có đủ ba yếu tố, trên vị thế thật của từng địa chỉ:
1. nhiều tài sản tương quan lệch giá cùng lúc (staked ETH, restaked ETH, stablecoin sinh lãi);
2. vị thế được gộp qua nhiều giao thức (Aave, SparkLend, Morpho...);
3. người dùng chuyển thanh khoản giữa các nơi khi một nơi bị nghẽn.

**Loại.** Chưa thực nghiệm. Rủi ro đã được nêu, từng phần đã được mô phỏng.

**Bằng chứng**
- [Pedersen et al. 2026](https://ifca.ai/fc26/defi/papers/structural-shift-defi-lending.pdf) (workshop DeFi tại FC 2026, chưa xác nhận có vào kỷ yếu nên không nằm trong danh mục): lúc đỉnh 08/2025, hơn 65% dư nợ là cặp tương quan, chỉ được đỡ bởi dưới 15% vốn chủ. Bài chỉ phủ Aave v3 và SparkLend, dùng giá theo ngày. Tác giả thừa nhận có thể bỏ sót thanh lý trong ngày và đề nghị mô hình hóa thanh lý.
- `xiong-2025-leverage-staking`: có stress test, nhưng chỉ cho stETH trên tổ hợp Lido–Aave–Curve.
- `cornelli-2025-aave`: chỉ Aave V2.
- Truy vấn (2026-12-25):
  - "looping recursive leverage wstETH USDe Aave stress test counterfactual simulation unwinding cross-protocol liquidation 2026"
  - "DeFi lending systemic stress test correlated collateral liquid restaking tokens rsETH incident April 2026 Aave bad debt simulation multi-protocol"
  - "DeFi borrower leverage across protocols Aave Morpho Euler Spark same address consolidated leverage"
  - "multi-asset correlated depeg liquid staking restaking stablecoin simultaneous shock simulation"

**Công trình gần nhất**
- Li & Xu 2026, "When the Peg Breaks", arXiv 2611.41377 (preprint). Đo 15 sự kiện, 751,9 triệu USD thiệt hại, 8 giao thức EVM. Phần hạn chế ghi rõ: chỉ xét depeg **từng tài sản**, không xét sập tương quan nhiều tài sản; phần phát lại phòng thủ không tính thay thế giữa các nơi. Đây là công trình sát nhất và phải đọc kỹ.
- Chiu & Danisman 2026, Bank of Canada Staff Analytical Paper 2026-13 (working paper). Chỉ Aave V3; kết luận thanh lý xảy ra theo đợt nhưng ít ảnh hưởng thị trường rộng hơn.
- Zhang et al. 2026, arXiv 2611.31700 (preprint). Rủi ro slashing tương quan trong restaking, dùng dữ liệu tổng hợp.

**Thực nghiệm đề xuất**
- *Câu hỏi*: tổn thất khi các tài sản cùng lệch giá có lớn hơn tổng tổn thất của từng cú sốc riêng không? Gộp vị thế qua giao thức làm thay đổi bao nhiêu?
- *Dữ liệu*: event log công khai của Aave v3, SparkLend, Morpho trên Ethereum. Cần archive node hoặc nền tảng như Dune để lấy giá oracle và độ sâu DEX.
- *Thiết kế*: chụp vị thế tại vài mốc (trước 10/2025, trước sự cố rsETH 04/2026). Áp cú sốc một tài sản, rồi cú sốc chung. Cho phép hoặc cấm chuyển thanh khoản.
- *Baseline*: stress một tài sản kiểu `xiong-2025-leverage-staking`; mô hình không có phản hồi giá.
- *Metric*: nợ xấu, khối lượng thanh lý, sai số so với diễn biến thật ở hai mốc trên.
- *Bác bỏ khi*: khoảng tin cậy của (tổn thất chung − tổng tổn thất riêng) chứa 0 ở hầu hết kịch bản, hoặc mô phỏng không tái hiện được bậc độ lớn của sự kiện thật.

**Khả thi.** Dữ liệu công khai, không cần GPU. Phần khó là dựng lại vị thế và oracle cho nhiều giao thức. Nên bắt đầu với một chain và hai giao thức. Một người có thể dùng nhiều ví, nên gộp theo địa chỉ chỉ cho cận dưới của mức chồng lấn.

**Độ tin cậy: trung bình–cao.** Công trình gần nhất tự nêu đúng phần thiếu này. Rủi ro là lĩnh vực chạy rất nhanh; preprint gần nhất mới ra 11/2026.

---

## G5.2 — Kiểm định người gửi tiền LLM bằng dòng tiền gửi thật

**Khoảng trống.** Các mô phỏng bank run bằng LLM được so với benchmark người trong phòng thí nghiệm hoặc với thứ tự sụp đổ của vài ngân hàng. Chưa tìm thấy công trình nào kiểm xem tác tử LLM có **xếp hạng đúng mức rút tiền trên hàng trăm ngân hàng thật** không, có ẩn danh ngân hàng để loại trí nhớ của mô hình.

**Loại.** Chưa thực nghiệm.

**Bằng chứng**
- `kazinnik-2026-bank-run-interrupted`: đối chiếu với benchmark người, rồi đưa xác suất rút vào mô hình lây lan. Abstract không nêu đối chiếu với tiền gửi thật.
- `danielsson-2025-ai-crises`: AI làm khủng hoảng nhanh và nặng hơn, nhưng là lý thuyết.
- Truy vấn (2026-12-25):
  - "LLM depositors bank run simulation validated against actual March 2023 deposit outflows call report data 2026"
  - "LLM agents depositors heterogeneous models monoculture bank run open-weight Llama Qwen human benchmark calibration 2026"
  - "AI financial stability working paper 2025 2026 LLM agents bank run simulation deposit withdrawal herding"

**Công trình gần nhất**
- Rajan & Ruaño 2026, arXiv 2602.15066 v2 (preprint, trang arXiv ghi đã nhận ở workshop AAAI-27). Ba ngân hàng, hai mô hình OpenAI, 10 seed mỗi ô.
  - Với prompt trung tính, tác tử LLM vẫn gây run ở First Republic cả khi bỏ SVB ra khỏi mô phỏng.
  - Tin SVB đóng cửa nâng tỷ lệ rút từ 5% lên 45%; ẩn danh ngân hàng thì còn 26%. Tức là một phần phản ứng đến từ trí nhớ.
  - Chưa kiểm trên mặt cắt nhiều ngân hàng.
- Fu et al. 2026, FRAIL, arXiv 2609.30940 (preprint). Bảy LLM thuộc sáu họ; 77% lượt bank run cơ sở thất bại. Vì vậy gap "thử nhiều họ mô hình" **không còn trống**. Tham số là môi trường cách điệu, không phải ngân hàng thật.
- Anand et al. 2026, ECB WP 3225 (working paper). So Q-learning với LLM trong trò chơi rút vốn quỹ tương hỗ.

**Thực nghiệm đề xuất**
- *Câu hỏi*: khi chỉ cho xem chỉ số ẩn danh cuối 2022, xác suất rút do LLM đưa ra có tương quan với thay đổi tiền gửi Q1/2023 không? Có hơn hồi quy đơn giản không?
- *Dữ liệu*: Call Report tải hàng loạt từ FFIEC CDR (trang có mục "Call Reports, Single Period"). Biến: tiền gửi không bảo hiểm, lỗ chưa ghi nhận, vốn, quy mô.
- *Thiết kế*: 2×2 gồm tên thật/ẩn danh và số thật/số xáo trộn. Dùng mô hình mở cỡ vừa để cố định phiên bản.
- *Baseline*: hồi quy hoặc logit trên cùng các biến; tác tử theo luật.
- *Metric*: Spearman, AUROC cho nhóm rút mạnh nhất, độ hiệu chỉnh xác suất, độ nhạy với cách viết prompt.
- *Bác bỏ khi*: LLM ẩn danh không hơn hồi quy, hoặc lợi thế chỉ có khi lộ tên. Kết quả âm này vẫn đáng công bố.

**Khả thi.** Cao. Dữ liệu công khai, suy luận mô hình cỡ nhỏ vừa GPU Colab/Kaggle. Hạn chế thật:
- Call Report theo quý, nên chỉ thấy thay đổi ròng, không thấy run trong ngày.
- Ngân hàng đóng cửa trước ngày báo cáo sẽ thiếu số Q1/2023, đúng vào các ca quan trọng nhất. Phải xử lý riêng.
- Mô hình đã học về năm 2023, nên ẩn danh chỉ giảm chứ không xóa rò rỉ.

**Độ tin cậy: trung bình–cao.** Ba truy vấn không ra công trình trực tiếp. Chưa đọc toàn văn bản Management Science của Kazinnik.

---

## G5.3 — Tác tử AI khai thác smart contract: các benchmark trái ngược nhau

**Khoảng trống.** Kết quả lệch nhau rất xa, nhưng chưa tìm thấy thí nghiệm nào **thay đổi từng yếu tố một** để biết nguyên nhân: rò rỉ dữ liệu, lượng gợi ý, môi trường (chain trống hay fork mainnet), cách chấm (một phần hay toàn phần), hay độ khó.

**Loại.** Kết quả mâu thuẫn.

**Bằng chứng**
- `wang-2026-evmbench`: tác tử khai thác được từ đầu đến cuối. Tác giả nêu phần khai thác chỉ có 23 lỗ hổng và chạy trên chain trống.
- `xi-2024-pomabuster`: tấn công oracle nhiều giao dịch phổ biến hơn loại một giao dịch, trong khi benchmark tác tử gần như chỉ có loại sau.
- `zhou-2023-sok-defi-attacks`: 56% vụ không thực thi nguyên tử.
- Truy vấn (2026-12-25):
  - "AI agents exploit smart contracts benchmark 2025 2026 EVMbench SCONE-bench A1 exploit generation"
  - "AI agents smart contract exploit post-cutoff real incidents evaluation 2026 contamination open-weight models DeFiHackLabs"
  - "LLM agent smart contract audit exploit benchmark multiple trials variance confidence intervals open-source models temporal split 2026"

**Công trình gần nhất**
- Peng et al. 2026, Re-Evaluating EVMBench, arXiv 2603.10795 (preprint). 22 sự cố sau ngày phát hành mô hình: **0/110** lượt khai thác thành công, dù phát hiện tới 65%. Phần lớn cấu hình chỉ chạy một lần, không có khoảng tin cậy.
- CyberChainBench 2026, arXiv 2606.26216 (preprint). 541 sự cố, có mô hình mở. Sau cutoff, điểm khai thác của Opus 4.7 vẫn là **38,8%** (trước cutoff 44,9%). Con số này là điểm trung bình theo tỷ lệ lợi nhuận thu được, không phải tỷ lệ thành công như 0/110, nên hai bên chưa so trực tiếp được. Dù vậy khoảng cách vẫn rất lớn. Bài này đã lấp gap "tách theo cutoff" và "có mô hình mở".

**Thực nghiệm đề xuất**
- *Câu hỏi*: yếu tố nào giải thích phần lớn chênh lệch giữa 0% và khoảng 39%?
- *Dữ liệu*: DeFiHackLabs, mã của hai benchmark. CyberChainBench có 86 ca từ 2025 trở đi.
- *Thiết kế*: cùng mô hình, cùng ca, thay đổi lần lượt: cho/không cho địa chỉ và loại lỗ hổng, chấm một phần/toàn phần, giới hạn thời gian. Mỗi ô ít nhất 3 lần chạy. Chỉ dùng sự cố đã công bố, trên fork cô lập.
- *Baseline*: cấu hình gốc của hai bài.
- *Metric*: tỷ lệ thành công kèm khoảng tin cậy bootstrap theo ca; phân rã phương sai theo yếu tố.
- *Bác bỏ khi*: không yếu tố nào có hiệu ứng khác 0 sau khi hiệu chỉnh nhiều phép thử. Khi đó chênh lệch chủ yếu do tập ca.

**Khả thi.** Trung bình. CyberChainBench báo DeepSeek V4 tốn 0,37 USD/ca khai thác. Ước tính 86 ca × 4 điều kiện × 3 lần ≈ 380 USD, chưa tính archive RPC và lần chạy hỏng. Mô hình nhỏ chạy trên Kaggle có thể thất bại gần hết, nên không phân biệt được các điều kiện. Cách rẻ hơn là chỉ làm phần phát hiện (0,05 USD/ca).

**Độ tin cậy: trung bình–cao** về việc có mâu thuẫn, vì hai con số đọc trực tiếp từ hai bài. **Trung bình** về việc chưa ai phân rã.

---

## G5.4 — Dự báo depeg: có chuyển được sang sự kiện chưa thấy không

**Khoảng trống.** Chưa tìm thấy đánh giá **bỏ ra từng sự kiện** (leave-one-event-out) trên nhiều loại cơ chế (fiat, thế chấp crypto, thuật toán, tổng hợp), có so với baseline tầm thường và báo cáo số báo động giả.

**Loại.** Chưa thực nghiệm.

**Bằng chứng**
- `lee-2025-depeg-prediction`: ba mô hình ML, bốn đồng, 2022–2023. Abstract không nêu tách theo sự kiện.
- `fantazzini-2025-stablecoin-failure`: 98 đồng, nhưng nhãn là "chết hẳn", không phải depeg tạm thời.
- `zouari-2026-crisis-speed`: 44 đợt depeg, trung vị một ngày tới đỉnh. Cho thấy có đủ sự kiện để thử, và cửa sổ cảnh báo rất ngắn.
- Truy vấn (2026-12-25):
  - "stablecoin depeg early warning prediction on-chain data machine learning 2025 2026"
  - "stablecoin depeg prediction generalization across events out-of-sample leave-one-event-out Terra USDC USDe 2026"
  - "machine learning stablecoin depeg early warning cross-stablecoin transfer unseen event walk-forward evaluation"

**Công trình gần nhất**
- Cintra & Holloway 2023, arXiv 2306.10612 (preprint). Chỉnh trên UST 2022, phát hiện USDC 03/2023 sớm khoảng 5 giờ trước khi xuống dưới 0,99 USD. Đã có một phép chuyển sự kiện, nên gap **không phải** "chưa ai thử chuyển".
- Farzulla & Maksakov 2026, ASRI, arXiv 2602.03874 (preprint). Walk-forward bắt 4/4 khủng hoảng nhưng báo động giả nhiều; độ phân biệt không hơn riêng chỉ số VIX. Đây là cảnh báo quan trọng về baseline.
- StableEval Arena 2026, arXiv 2609.18949 (preprint). Tác tử LLM bỏ sót phần lớn ca nặng; tập tự nhiên chỉ có 21 ca căng thẳng trên ba đồng.
- Xiang et al. 2026, arXiv 2612.14298 (preprint). Đo dòng tiền theo vai trò quanh hai sự kiện, chưa phải mô hình dự báo.

**Thực nghiệm đề xuất**
- *Câu hỏi*: mô hình học từ các sự kiện khác có hơn luật "độ lệch giá hiện tại cộng biến động" không?
- *Dữ liệu*: giá theo giờ của các đồng, giao dịch mint/burn/chuyển on-chain, số dư pool DEX. Công khai, nhưng cần kiểm độ phủ và giới hạn API.
- *Thiết kế*: định nghĩa sự kiện trước khi xem kết quả. Bỏ ra từng sự kiện, rồi bỏ ra từng cơ chế. Có khoảng đệm thời gian để tránh rò rỉ.
- *Baseline*: luật ngưỡng, VIX, logistic; changepoint kiểu Cintra & Holloway.
- *Metric*: AUPRC, thời gian báo trước, số báo động giả mỗi tháng, chi phí theo quyết định rút.
- *Bác bỏ khi*: ML không hơn luật ngưỡng về AUPRC theo bootstrap cấp sự kiện.

**Khả thi.** Cao về tính toán. Giới hạn chính là số sự kiện độc lập, không phải số dòng dữ liệu. Phải tính khoảng tin cậy theo sự kiện.

**Độ tin cậy: trung bình.** Chủ đề đông người. Chưa đọc toàn văn Lee et al. để xem cách chia tập.

---

## G5.5 — Run 2023: bảng cân đối hay mô hình kinh doanh

**Khoảng trống.** Các lời giải thích cho run 2023 trái nhau. Chưa tìm thấy so sánh **dự báo ex ante, ngoài mẫu** giữa ba nhóm biến: bảng cân đối, mô hình kinh doanh, và giá trị deposit franchise, trên cùng một tập ngân hàng với dữ liệu công khai.

**Loại.** Kết quả mâu thuẫn.

**Bằng chứng**
- Phía bảng cân đối: `jiang-2024-fragility`, `drechsler-2026-deposit-franchise-runs`, `granja-2026-book-value`.
- Phía kênh khác: `cookson-2026-social-media` (mức chú ý trên Twitter).
- `correia-2025-failing-banks`: phá sản dự báo tốt bằng kế toán, nhưng bài nói rõ không nghiên cứu run không dẫn tới phá sản.
- `gupta-2025-text-failures`: ML phức tạp không hơn mô hình tuyến tính, nhưng chỉ thử trên 2007–2009.
- Truy vấn (2026-12-25):
  - "predicting deposit outflows March 2023 machine learning call report unrealized losses uninsured deposits which banks run out-of-sample early warning"
  - "2023 banking crisis which banks experienced runs business model versus balance sheet deposit outflow regression call report"
  - "social media attention bank run prediction versus fundamentals business model 2023 ex ante forecast horse race deposit outflows"

**Công trình gần nhất**
- Kelly & Rose 2025, Chicago Fed WP 2025-04 (working paper). Lập luận mô hình kinh doanh (crypto, venture capital) giải thích chính xác hơn. Chủ yếu là phân tích lịch sử, không phải so sánh dự báo.
- Cipriani et al. 2024, NY Fed Staff Report 1104 (working paper). Xác định 22 ngân hàng bị run bằng dữ liệu thanh toán. Theo Kelly & Rose, danh tính các ngân hàng được giữ kín, nên bên ngoài không dùng làm nhãn được.

**Thực nghiệm đề xuất**
- *Câu hỏi*: biến mô hình kinh doanh có thêm sức dự báo sau khi đã có tiền gửi không bảo hiểm, lỗ chưa ghi nhận và beta không?
- *Dữ liệu*: Call Report cuối 2022; nhãn là thay đổi tiền gửi Q1/2023 và lợi suất cổ phiếu tháng 3/2023 cho ngân hàng niêm yết. Biến kinh doanh lấy từ cơ cấu cho vay/tiền gửi và văn bản 10-K 2021–2022.
- *Baseline*: hai biến chuẩn và tương tác của chúng.
- *Metric*: AUPRC cho nhóm rút mạnh nhất, R² ngoài mẫu, kiểm định lồng nhau. Kiểm chuyển thời gian bằng các đợt căng thẳng cũ.
- *Bác bỏ khi*: thêm biến kinh doanh không cải thiện ngoài mẫu.

**Khả thi.** Cao, CPU là đủ. Nhưng chỉ có một cuộc khủng hoảng và rất ít ca nặng, nên dễ chọn biến kinh doanh theo kết quả đã biết. Phải khóa danh sách biến từ trước. Có thể ghép với G5.2 vì dùng chung dữ liệu.

**Độ tin cậy: trung bình.** Chủ đề được giới kinh tế học nghiên cứu dày; có thể đã có trong phụ lục của một bài chưa đọc toàn văn.

---

## G5.6 — ePBS và mức tập trung của builder

**Khoảng trống.** Chưa có đo lường thực nghiệm sau khi ePBS (EIP-7732) chạy trên mainnet, vì nó **chưa kích hoạt**. Trang ethereum.org (cập nhật 11/12/2026) ghi ngày dự kiến 26/01/2027, còn tùy thử nghiệm trên Hoodi.

**Loại.** Chưa thực nghiệm (đã có lý thuyết và mô phỏng).

**Bằng chứng**
- `heimbach-2023-pbs`, `yang-2025-builder-market`: builder tập trung mạnh trong cơ chế hiện tại.
- `wu-2025-cex-dex`: lợi nhuận searcher gắn với mức tích hợp với builder. `oz-2025-cross-chain-arbitrage`: tập trung cả ở arbitrage nhiều chain.
- Truy vấn (2026-12-25):
  - "Glamsterdam ePBS EIP-7732 activation mainnet 2026 builder centralization empirical results"
  - "EIP-7732 ePBS after mainnet activation measurement builder market share December 2026"

**Công trình gần nhất**
- Wang et al. 2026, arXiv 2601.12989 (preprint). Mô phỏng cho thấy ePBS **tăng** tập trung: Gini lợi nhuận từ 0,1749 lên 0,8358. Cần lưu ý mốc so sánh là PoS không có PBS, không phải MEV-Boost hiện nay.
- Zhang et al. 2026, arXiv 2605.04471 (preprint). Dữ liệu tới 08/2025; cho rằng tập trung là hệ quả của chính khung PBS.

**Thực nghiệm đề xuất**
- *Câu hỏi*: sau kích hoạt, HHI của builder, phần giá trị proposer nhận và tỷ lệ khối lỗi thay đổi thế nào?
- *Dữ liệu*: dữ liệu khối và beacon chain, API relay. Công khai.
- *Thiết kế*: đăng ký trước chỉ số và cửa sổ đo **trước** ngày kích hoạt. Interrupted time series, có kiểm soát biến động giá và khối lượng DEX.
- *Baseline*: ngoại suy xu hướng trước kích hoạt.
- *Bác bỏ khi*: thay đổi HHI nằm trong dải biến động của các ngày kích hoạt giả.

**Khả thi.** Tính toán nhẹ, nhưng phụ thuộc lịch Ethereum. Hãy thu thập dữ liệu nền ngay, và **không** đặt cả luận văn vào ngày 26/01/2027. Glamsterdam gồm nhiều thay đổi cùng lúc, nên khó quy nhân quả riêng cho ePBS.

**Độ tin cậy: cao** ở thời điểm tra. Sẽ hết hạn nhanh, vì nhiều nhóm cùng chờ sự kiện này.

---

## G5.7 — Token kho bạc Mỹ: ai rút, khi nào

**Khoảng trống.** Chưa tìm thấy nghiên cứu theo thời gian về việc **từng loại người nắm giữ** (giao thức DeFi, issuer stablecoin, tổ chức, cá nhân) đổi token kho bạc ra sao trong giai đoạn căng thẳng, và mức chồng lấn người nắm giữ giữa các sản phẩm.

**Loại.** Chưa thực nghiệm.

**Bằng chứng**
- `wang-2026-tokenized-treasuries`: một lát cắt; sản phẩm trung vị chỉ có 19 địa chỉ.
- `luo-2026-rwa-treasuries`: suy được vai trò địa chỉ, nhưng mục tiêu là phân loại.
- `mafrur-2026-tokenized-illiquid`: 9 token, khoảng 6 tháng; nêu thiếu dữ liệu quyền đổi và tập trung sở hữu.
- `ma-2026-stablecoin-runs`: kênh đổi tập trung ảnh hưởng rủi ro run, nhưng chỉ xét stablecoin.
- Truy vấn (2026-12-25):
  - "tokenized treasury BUIDL collateral DeFi lending risk redemption gate stress empirical paper 2026"
  - "tokenized treasury tokens holder overlap common ownership redemption run on-chain network BUIDL USDY"
  - "tokenized money market fund redemptions stress October 2025 April 2026 on-chain mint burn event study"

**Công trình gần nhất.** Lin et al. 2026, NBER WP 35412 (working paper). Dùng on-chain, TVL và sự kiện căng thẳng; thấy token kho bạc **hút** dòng tiền khi thị trường tránh rủi ro. Kết quả ở mức sản phẩm theo abstract. Chưa đọc toàn văn, nên phải kiểm xem có phân tích theo người nắm giữ không.

**Thực nghiệm đề xuất**
- *Câu hỏi*: dòng tiền ròng dương có che việc một nhóm cùng rút không?
- *Dữ liệu*: sự kiện mint, burn, transfer trên explorer; nhãn địa chỉ công khai.
- *Baseline*: phân tích dòng tiền gộp theo sản phẩm.
- *Metric*: xác suất đổi theo loại ví quanh sự kiện, mức chồng lấn, chỉ số tập trung.
- *Bác bỏ khi*: hành vi đổi không khác nhau giữa các nhóm.

**Khả thi.** Trung bình. Dữ liệu mở và nhỏ, nhưng ít người nắm giữ nên lực thống kê yếu. Ví lưu ký che người sở hữu thật. Nên định vị là nghiên cứu đo lường mô tả.

**Độ tin cậy: trung bình.** Có thể đổi thành thấp sau khi đọc toàn văn NBER WP 35412.

---

## G5.8 — Dữ liệu cho vay nonbank (NDFI) mới trong Call Report

**Khoảng trống.** Từ Q4/2024, Call Report tách khoản cho vay NDFI theo năm loại và có cam kết chưa giải ngân. Chưa tìm thấy bài nào kiểm xem các trường mới này **thêm thông tin** gì so với tổng NDFI cũ khi dự báo rủi ro từng ngân hàng.

**Loại.** Chưa thực nghiệm.

**Bằng chứng**
- `haque-2026-private-debt`: người vay nợ tư nhân rút hạn mức ngân hàng mạnh hơn khi gặp cú sốc, nhưng dùng dữ liệu không công khai.
- `cucic-2025-nonbank-mp`: vai trò nonbank trong truyền dẫn tiền tệ, dữ liệu Đan Mạch.
- Truy vấn (2026-12-25):
  - "call report loans to nondepository financial institutions new breakdown 2024Q4 private credit bank exposure contagion stress test paper 2026"
  - "bank NDFI exposure Call Report unfunded commitments bank stock returns drawdown risk First Brands Tricolor"
  - "bank lending to nondepository financial institutions paper 2026 bank-level Schedule RC-C NDFI loan categories risk determinants"

**Công trình gần nhất**
- Leigh, Levin & Talbi 2026, Boston Fed SRA Note 26-1 (ghi chú chính sách). Mô tả dữ liệu mới: 1,7 nghìn tỷ USD, 12% tổng cho vay ở Q1/2026. Nêu rõ một phần tăng là do phân loại lại, và ngân hàng dưới 10 tỷ USD không báo năm loại.
- Acharya et al. 2026, NY Fed Staff Report 1176 (working paper). Cho thấy cú sốc ở NBFI lan sang ngân hàng cấp hạn mức, dùng cả dữ liệu cấp khoản vay không công khai.

**Thực nghiệm đề xuất**
- *Câu hỏi*: cam kết chưa giải ngân theo loại có giải thích nợ quá hạn hoặc lợi suất cổ phiếu trong ngày có tin xấu về tín dụng tư nhân không?
- *Dữ liệu*: Call Report công khai và giá cổ phiếu.
- *Baseline*: tổng NDFI trên vốn, quy mô, tỷ lệ vốn.
- *Metric*: R² tăng thêm, kết quả event study, độ ổn định khi bỏ các quý phân loại lại.
- *Bác bỏ khi*: trường mới không thêm gì so với tổng.

**Khả thi.** Dữ liệu dễ lấy, CPU đủ. Nhưng chuỗi mới có khoảng 8 quý, chỉ gồm ngân hàng trên 10 tỷ USD, và không có danh tính bên vay. **Không** dựng được mạng lây lan thật từ nguồn này; mọi mạng phải là giả định.

**Độ tin cậy: trung bình–thấp.** Các cơ quan quản lý đang khai thác đúng dữ liệu này, nên gap có thể đóng sớm.

---

## Đã xét và loại hoặc thu hẹp

| Ý tưởng | Vì sao loại |
|---|---|
| Phát hiện tấn công bridge với sự cố chưa thấy | BridgeShield, arXiv 2508.20517 (preprint) báo cáo vẫn phát hiện được sự cố chưa thấy. `wu-2025-bridgeguard` cũng nêu phát hiện giao dịch tấn công chưa biết. |
| LLM có bầy đàn trong tài chính không | Đã có Hansen & Lee 2025, FEDS 2025-090 (working paper): ít bầy đàn hơn người; và Hashemi et al. 2026, arXiv 2610.30769 (preprint): dễ bầy đàn hơn người, nhưng ở bài toán gợi ý nhạc. Mâu thuẫn thú vị, song đã đông người. |
| Mạng phơi nhiễm giữa các giao thức DeFi | Đã có DeXposure-FM, arXiv 2602.03981 (preprint), công bố mô hình và mã. |
| Thanh khoản của RWA nói chung | `mafrur-2026-tokenized-illiquid` và `wang-2026-tokenized-treasuries` đã phủ. Thu hẹp thành G5.7. |
| Stablecoin có làm giảm tiền gửi và cho vay | Chưa ngã ngũ, nhưng Lee & Tou 2026, NY Fed Staff Report 1185 (working paper) phải nối on-chain với dữ liệu thanh toán liên ngân hàng cấp giao dịch. Nhóm sinh viên không có dữ liệu này. |
| Tác động của CBDC đang chạy lên tiền gửi | Di Maggio et al. 2024, NBER WP 32457 (working paper) đã làm với Ấn Độ: tiền gửi bán lẻ giảm 2,7%. Dữ liệu ngân hàng không công khai. |
| BigTech lending và open banking | Dữ liệu người vay của nền tảng không công khai (`hau-2024-fintech-credit`, `ghosh-2025-cashless`), khó tái lập. |
