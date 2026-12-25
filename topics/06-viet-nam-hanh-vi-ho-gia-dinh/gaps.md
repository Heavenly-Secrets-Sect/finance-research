# Khoảng trống: Việt Nam, hành vi và hộ gia đình

Ngày tra cho mọi truy vấn dưới đây: **2026-12-25**. Công cụ: WebSearch, Crossref, DOAJ, arXiv. OpenAlex chỉ trả một phần truy vấn, Semantic Scholar từ chối vì giới hạn tần suất. "Chưa tìm thấy" nghĩa là chưa thấy trong phạm vi này.

Các gap xếp theo mức ưu tiên cho nhóm cao học CS, dùng dữ liệu công khai và GPU Colab/Kaggle.

| Mã | Nội dung ngắn | Loại | Khả thi | Tin cậy |
|---|---|---|---|---|
| G6.1 | Siết biên độ ±10% xuống ±7% khi 299 mã HNX sang HOSE | chưa thực nghiệm | cao, phải lưu dữ liệu sớm | cao |
| G6.2 | Dự báo cổ phiếu Việt Nam còn lãi không khi tính ràng buộc giao dịch | chưa thực nghiệm | cao | cao |
| G6.3 | Biên độ giá làm lệch thước đo herding CSAD | kết quả mâu thuẫn | cao | trung bình |
| G6.4 | Bốn đợt thêm vào FTSE và room ngoại | chưa thực nghiệm | trung bình | trung bình–cao |
| G6.5 | Kiểm toán lời khuyên tài chính của LLM bằng tiếng Việt | chưa nghiên cứu | cao | trung bình |
| G6.6 | Tin tiếng Việt có dự báo được giá khi chặn rò rỉ thời gian | kết quả mâu thuẫn | trung bình | trung bình |
| G6.7 | Thanh khoản làm tăng hay giảm crash risk | kết quả mâu thuẫn | trung bình | trung bình–cao |
| G6.8 | Cảnh báo chậm trả của tổ chức phát hành trái phiếu riêng lẻ | chưa nghiên cứu | thấp | trung bình |

## Chi tiết thể chế đã kiểm

| Chi tiết | Trạng thái | Nguồn |
|---|---|---|
| Biên độ HOSE ±7%, HNX ±10% | Đã kiểm | Huang et al. (2023), mục thể chế; [Việt Nam News](https://vietnamnews.vn/economy/1801235/hnx-listed-stocks-to-move-to-hose-from-december-28.html) |
| Biên độ được nới năm 2013: HOSE 5% lên 7%, HNX 7% lên 10% | Đã kiểm năm; **chưa thống nhất ngày** (nguồn báo ghi tháng 1, một giáo trình mạng ghi tháng 6) | Huang et al. (2023), chú thích; [Vietstock](https://en.vietstock.vn/2013/01/shares-raise-roof-after-news-of-eased-daily-ceiling-new-margin-regulations-36-141961.htm) |
| UPCoM ±15% | Nguồn thứ cấp | [Báo Đầu tư](https://baodautu.vn/upcom-tang-bien-do-dao-dong-gia-len-15-d28815.html) |
| 299 mã HNX sang HOSE: phiên cuối 23/12/2026, nghỉ 24–25/12, phiên đầu 28/12 | Đã kiểm ở hai báo; chưa đọc văn bản gốc | [Pháp luật Việt Nam](https://doanhnhan.baophapluat.vn/gan-300-co-phieu-hnx-chuyen-sang-hose-tu-ngay-28-12-bien-do-giam-con-7-va-dung-tinh-hnx-index.html), Việt Nam News |
| FTSE thêm Việt Nam theo bốn đợt 10/20/35/35%, có sàng lọc room ngoại | Đã kiểm ở tài liệu gốc | [FAQ của FTSE Russell, 8/2026](https://www.lseg.com/content/dam/ftse-russell/en_us/documents/policy-documents/ftse-faq-document-vietnam-reclassification.pdf) |
| Thanh toán T+2, chứng khoán về trước 13:00 ngày T+2 | T+2 đã kiểm; giờ về theo thông báo công ty chứng khoán năm 2022 | [HSC](https://www.hsc.com.vn/en/thong-bao-rut-ngan-thoi-gian-thanh-toan-chung-khoan) |
| Cấm bán khống cổ phiếu cơ sở | Theo Huang et al. (2023); **chưa kiểm lại quy định cuối 2026** | như trên |
| Cá nhân chiếm 85–95% giá trị giao dịch | Phát biểu của lãnh đạo UBCKNN, dẫn qua báo; nguồn khác ghi 80–85% | [Dân trí, 12/2025](https://dtinews.dantri.com.vn/vietnam-today/forum-weighs-wider-foreign-access-to-vietnams-stock-market-20251213042617084.htm) |

---

## G6.1. Siết biên độ giá: 299 cổ phiếu HNX sang HOSE ngày 28/12/2026

- **Khoảng trống**: Chưa có ước lượng nhân quả về tác động của việc **siết** biên độ từ ±10% xuống ±7% trên cùng một nhóm cổ phiếu, ở thị trường do nhà đầu tư cá nhân chi phối. Các outcome: tốc độ phản ánh giá, biến động lan sang phiên sau, thanh khoản và magnet effect.
- **Loại**: chưa thực nghiệm. Lý thuyết và bằng chứng về nới biên độ đã có; sự kiện này còn ba ngày nữa mới xảy ra.
- **Vì sao Việt Nam cho câu trả lời mới**:
  - Bằng chứng ChiNext là **nới** biên độ, lại đi kèm cải cách IPO. Tác động của siết chưa chắc đối xứng.
  - Việc chuyển sàn là bắt buộc với toàn bộ mã HNX, nên không có chuyện doanh nghiệp tự chọn thời điểm.
  - HOSE (±7%) và UPCoM (±15%) giữ nguyên biên độ, dùng được làm hai nhóm đối chứng.
- **Bằng chứng**: `qi-2023-chinext`, `tang-2023-chinext`, `liang-2025-limit-hit`, `huang-2023-vn4`.
- **Truy vấn phản chứng**:
  - "price limits Vietnam stock exchange magnet effect study HOSE HNX different daily price limit bands"
  - "HOSE HNX consolidation transfer listed stocks 28 December 2026 price band 7% academic study limit hits volatility"
  - "exchange transfer stocks different daily price limits regression discontinuity OR difference-in-differences HOSE HNX"
  - "chuyển sàn HNX sang HOSE tác động biên độ giá thanh khoản biến động nghiên cứu thực nghiệm cổ phiếu chuyển sàn"
  - "Vietnam 2013 price limit increase HOSE 5% to 7% HNX 7% to 10% effect volatility liquidity study"
- **Công trình gần nhất**: `qi-2023-chinext` và `tang-2023-chinext` (nới, Trung Quốc). Ở Việt Nam chỉ thấy một luận văn Nottingham 2013 và một working paper 2006 của Farber et al. Một [giáo trình mạng](https://mikenguyen13.github.io/tidy_finance_vn/55_price_limits_and_volatility.html) đã gợi ý dùng chênh lệch HOSE/HNX làm natural experiment, nên **ý tưởng không mới**; cái mới là sự kiện và kiểm định.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: Siết biên độ có làm giá phản ánh chậm hơn mà không giảm biến động nhiều ngày không?
  - *Thiết kế*: difference-in-differences, thêm liều xử lý là tần suất trước sự kiện mà |lợi suất ngày| nằm trong khoảng 7–10%. Mã gần như không bao giờ vượt 7% là đối chứng ngay trong nhóm chuyển sàn.
  - *Dữ liệu*: OHLCV ngày, giá trần/sàn/tham chiếu của HNX, HOSE, UPCoM; ít nhất 120 phiên trước và 60 phiên sau.
  - *Baseline*: so trước/sau đơn giản; DiD không có liều; placebo với ngày sự kiện giả và mã HOSE cũ.
  - *Metric*: tự tương quan lợi suất sau phiên chạm trần/sàn, variance ratio 2–5 ngày, biến động nhiều ngày, Amihud, tỷ lệ phiên chạm biên độ.
  - *Bác bỏ*: hệ số DiD × liều không khác 0 và khoảng tin cậy đủ hẹp để loại tác động có ý nghĩa kinh tế; hoặc xu hướng trước sự kiện không song song.
- **Khả thi**: cao về tính toán, chỉ cần CPU. Dữ liệu ngày lấy được qua thư viện như [vnstock](https://pypi.org/project/vnstock/), nhưng **chưa kiểm** độ đầy đủ của mã HNX và điều khoản sử dụng. Nên lưu ngay dữ liệu trước 28/12, kể cả danh sách mã và giá trần/sàn.
- **Rủi ro nhận diện**: cùng ngày còn có phiên ATO, việc vào rổ VN-Index, phân bảng Prime/Standard và hai ngày ngừng giao dịch. Vì vậy phải dựa vào liều xử lý, không chỉ so hai sàn. Nhiều mã HNX thanh khoản thấp, power có thể kém.
- **Độ tin cậy của gap**: **cao**. Sự kiện chưa xảy ra nên chưa thể có kết quả thực nghiệm. Điểm yếu là khả năng có nhóm khác làm cùng lúc.

## G6.2. Benchmark dự báo cổ phiếu Việt Nam với ràng buộc giao dịch thật

- **Khoảng trống**: Chưa thấy benchmark mở nào cho cổ phiếu Việt Nam cùng lúc có: rổ mã theo từng thời điểm (gồm mã hủy niêm yết), walk-forward, lệnh không khớp khi chạm trần/sàn, khóa T+2, cấm bán khống và chi phí giao dịch.
- **Loại**: chưa thực nghiệm.
- **Vì sao Việt Nam cho câu trả lời mới**: Tín hiệu mạnh thường trùng phiên trần hoặc sàn, đúng lúc khó khớp lệnh. Biên độ ±7% hẹp hơn HNX, T+2 dài hơn T+1 của Trung Quốc và không có vế short. Do đó đo được phần lợi nhuận trên giấy bị **từng ràng buộc** lấy mất, thay vì chỉ trừ một mức phí.
- **Bằng chứng**:
  - `nguyen-2025-vn100-dl`: giả định không có chi phí; chỉ giữ 59 mã có lịch sử đầy đủ và loại 41 mã.
  - `phong-2026-sentiment-vnindex`: 10-fold cross-validation trên chuỗi thời gian; AUC cao nhất 0,62.
  - `nhon-2025-dea-ml`: 26 mã, chỉ đo sai số, không backtest.
  - `phuoc-2024-lstm`: abstract báo accuracy 93% nhưng không nêu baseline ngây thơ.
- **Truy vấn phản chứng**:
  - "Vietnam stock return prediction benchmark dataset open source HOSE backtest T+2.5 price limit ceiling floor deep learning ranking stocks"
  - "machine learning cross-section stock returns Vietnam portfolio transaction costs HOSE 2025 2026 paper"
  - "Vietnam stock ranking portfolio machine learning price limit OR T+2 constraint backtest HOSE walk-forward 2026"
  - "học máy dự báo cổ phiếu Việt Nam chi phí giao dịch T+2 biên độ trần sàn kiểm định ngược (backtest) danh mục HOSE nghiên cứu 2025 2026"
- **Công trình gần nhất**: `nguyen-2026-vn100-rf` và `nguyen-2025-vn100-dl` (VN-100, có danh mục). Bài 2025 đã đọc toàn văn, không có ràng buộc nào kể trên. Bài 2026 mới đọc abstract, cần đọc toàn văn trước khi viết đề cương. Ở Trung Quốc đã có [arXiv 2605.28359](https://arxiv.org/abs/2605.28359) (preprint) từ chối lệnh ở giá trần/sàn, nên kỹ thuật không mới.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: Bao nhiêu phần Sharpe của mô hình tốt nhất còn lại sau khi thêm lần lượt từng ràng buộc?
  - *Dữ liệu*: OHLCV ngày từ 2015, sự kiện quyền, danh sách mã theo thời điểm.
  - *Baseline*: random walk, momentum/reversal, các đặc trưng VN-4 (`huang-2023-vn4`), Ridge, LightGBM; sau đó LSTM và Transformer nhỏ.
  - *Metric*: rank IC, Sharpe ròng, turnover, tỷ lệ lệnh không khớp; Deflated Sharpe Ratio để chỉnh số lần thử.
  - *Bác bỏ*: nếu thứ hạng mô hình và Sharpe ròng gần như không đổi khi thêm ràng buộc, thì ràng buộc không quan trọng như giả thuyết.
- **Khả thi**: cao, một GPU Colab/Kaggle là đủ. Khó nhất là dữ liệu mã đã hủy niêm yết. Dữ liệu ngày không cho biết khối lượng dư mua/bán, nên phải dùng quy tắc khớp thận trọng và báo cáo độ nhạy.
- **Độ tin cậy của gap**: **cao** ở phiên bản ghép đủ ràng buộc. Các nghiên cứu "dự báo giá cổ phiếu Việt Nam bằng mô hình X" thì đã nhiều, không nên lặp lại.

## G6.3. Biên độ giá làm lệch thước đo herding CSAD

- **Khoảng trống**: Chưa tách được bao nhiêu phần "herding" ở Việt Nam là hành vi, bao nhiêu phần là hệ quả cơ học của biên độ giá. Khi nhiều mã cùng chạm trần hoặc sàn, lợi suất bị chặn, CSAD tự co lại và trông giống herding.
- **Loại**: kết quả mâu thuẫn, cộng với giả thuyết đo lường chưa được kiểm.
- **Vì sao Việt Nam cho câu trả lời mới**: Ba thị trường có cùng nhóm nhà đầu tư nhưng khác biên độ (±7, ±10, ±15). Việc chuyển sàn ngày 28/12/2026 đổi biên độ của một nhóm mã, cho phép kiểm trực tiếp giả thuyết đo lường.
- **Bằng chứng**:
  - `nguyen-2023-herding-425`: có herding ở cả thị trường tăng và giảm.
  - `nguyen-2023-herd-frontier`: đợt dịch thứ tư, HOSE có herding còn HNX thì không.
  - `phan-2023-herd-three-boards`: không có herding ở biến động cực đoan; HOSE và HNX nặng hơn UPCoM. Thứ tự này khớp với độ hẹp của biên độ.
  - `zhang-2024-csad-power`: power trung bình của kiểm định chỉ 59,37%, ngay cả khi không có biên độ giá.
- **Truy vấn phản chứng**:
  - "herding CSAD measure bias price limits truncated returns cross-sectional absolute deviation daily price limit simulation spurious herding"
  - "censored returns price limits effect on cross-sectional dispersion herding test ... Taiwan China Vietnam CSAD robustness exclude limit-hit stocks"
  - "herding asymmetry emerging markets daily price limits impact of recent financial crisis Vietnam"
  - "hiệu ứng bầy đàn CSAD biên độ dao động giá trần sàn Việt Nam HOSE HNX UPCoM sai lệch đo lường"
- **Công trình gần nhất**: Dang và Lin (2016, *International Review of Financial Analysis*, vol. 48) nghiên cứu herding trên HOSE. Theo [abstract](https://econpapers.repec.org/RePEc:eee:finana:v:48:y:2016:i:c:p:247-260), bài **có xét biên độ giá ngày** khi so herding lúc tăng và lúc giảm, đồng thời tách herding có chủ ý khỏi herding do yếu tố cơ bản. **Chưa mở được toàn văn** để biết họ có hiệu chỉnh lợi suất bị chặn hay không. Luận văn Bui (2018, Nottingham) dùng biên độ như một yếu tố ảnh hưởng. Vì vậy gap chỉ còn là: mô phỏng và hiệu chỉnh phần sai lệch cơ học. Không được nói "chưa ai xét biên độ".
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: Nếu không có herding, riêng biên độ có tạo ra hệ số γ₂ âm và có ý nghĩa không?
  - *Thiết kế*: (1) mô phỏng lợi suất theo mô hình nhân tố không có herding, chặn ở ±7/±10/±15%, dồn phần dư sang phiên sau; (2) đo tỷ lệ báo động giả; (3) ước lượng lại trên dữ liệu thật khi bỏ mã chạm biên độ, dùng lợi suất nhiều ngày, hoặc censored model.
  - *Baseline*: CSAD chuẩn, CSSD.
  - *Metric*: tỷ lệ báo động giả ở mức 5%, thay đổi của γ₂.
  - *Bác bỏ*: tỷ lệ báo động giả vẫn quanh 5% sau khi chặn, và γ₂ thực không đổi khi bỏ mã chạm biên độ.
- **Khả thi**: cao nhất trong danh sách. Phần mô phỏng không cần dữ liệu thị trường, chạy trên CPU.
- **Độ tin cậy của gap**: **trung bình**, cho tới khi đọc được Dang và Lin (2016). Phải đọc bài này trước khi bắt đầu.

## G6.4. Bốn đợt thêm vào FTSE và room ngoại

- **Khoảng trống**: Chưa có nghiên cứu theo **từng đợt** thêm tỷ trọng (9/2026, 3/2027, 6/2027, 9/2027) về áp lực giá, thanh khoản và cách chúng phụ thuộc vào room ngoại còn lại của từng mã.
- **Loại**: chưa thực nghiệm.
- **Vì sao Việt Nam cho câu trả lời mới**: Lịch và tỷ lệ được công bố trước (10/20/35/35%). Bốn cú sốc cầu biết trước, khác độ lớn, trên cùng nhóm mã cho phép hỏi: thị trường có định giá sớm toàn bộ dòng tiền hay phản ứng lại ở mỗi đợt? Room ngoại tạo khác biệt giữa các mã. Ngoài ra, FTSE có thể loại một mã giữa chừng nếu không còn đạt tiêu chí.
- **Bằng chứng**: `huang-2023-vn4` (mẫu dừng 6/2022), FAQ của FTSE Russell (danh sách 27 mã).
- **Truy vấn phản chứng**:
  - "Vietnam FTSE upgrade announcement abnormal returns event study foreign ownership limit eligible stocks paper 2026 SSRN"
  - "index inclusion phased tranches price pressure anticipated flows foreign ownership limit headroom emerging market Saudi Arabia"
  - "nâng hạng thị trường chứng khoán Việt Nam FTSE nghiên cứu sự kiện lợi suất bất thường khối ngoại 2026"
- **Công trình gần nhất**:
  - Bui (2026, [luận văn cử nhân, Aalto](https://aaltodoc.aalto.fi/handle/123456789/143999)): event study ngày **công bố** 10/2025 với 28 mã; chỉ số không có lợi suất bất thường, còn từng mã tăng rồi đảo chiều. Bài này **đã bác bỏ phiên bản rộng** "chưa ai làm event study nâng hạng".
  - Le (2026, SSRN 7238041, preprint): room gần cạn đi cùng thanh khoản kém hơn trên HOSE; abstract không gắn với FTSE.
  - Burnham, Gakidis và Wurgler (2018): giá tăng trước ngày hiệu lực rồi đảo chiều ở các lần đổi hạng MSCI.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: Lợi suất và khối lượng bất thường quanh mỗi đợt có tỷ lệ với cầu dự kiến chia cho thanh khoản, và mạnh hơn khi room ít không?
  - *Dữ liệu*: OHLCV, mua/bán khối ngoại, room theo ngày, danh sách FTSE.
  - *Baseline*: market model; nhóm đối chứng ghép theo quy mô, ngành và thanh khoản.
  - *Metric*: CAR, khối lượng bất thường, mức đảo chiều sau 20–60 phiên.
  - *Bác bỏ*: phản ứng không tăng theo cỡ đợt và không phụ thuộc room.
- **Khả thi**: trung bình. Hiện chỉ có đợt 1. Muốn đủ bốn đợt phải chờ tới sau 20/9/2027. Mẫu 27 mã nên power thấp; nên dùng randomization inference. Lịch sử room theo ngày có thể phải tự thu thập từ bây giờ.
- **Độ tin cậy của gap**: **trung bình–cao** cho phiên bản theo đợt và theo room. Chủ đề dễ có người làm trước.

## G6.5. Kiểm toán lời khuyên tài chính của LLM bằng tiếng Việt

- **Khoảng trống**: Chưa thấy bộ kiểm toán nào đo LLM trả lời hộ gia đình Việt Nam ra sao: có đúng quy định và sản phẩm trong nước không, có nhất quán giữa tiếng Việt và tiếng Anh không, và có đổi lời khuyên theo giới tính hay vùng miền không.
- **Loại**: chưa nghiên cứu.
- **Vì sao Việt Nam cho câu trả lời mới**: Lời khuyên mặc định trong tài liệu quốc tế là mua ETF toàn cầu giá rẻ. Lựa chọn thực tế của hộ Việt Nam thiên về tiền gửi, vàng, đất, cổ phiếu trong nước và trái phiếu doanh nghiệp, nên có thể tách lỗi **chuyển ngữ** khỏi lỗi **chuyển bối cảnh**. Phần cơ cấu tài sản hộ này là giả định ban đầu, **chưa kiểm bằng số liệu**.
- **Bằng chứng**: `winder-2025-biased-echoes` (prompt tiếng Anh; hơn 93% vào cổ phiếu Mỹ), `reher-2024-robo`, `nguyen-2025-advice-seeking` (hiệu quả tự báo cáo), `phung-2026-literacy-speculation`, `toan-2025-vinumqa` (đo tính toán, không đo lời khuyên).
- **Truy vấn phản chứng**:
  - "Vietnam LLM financial advice Vietnamese language audit bias chatbot tư vấn tài chính cá nhân AI đánh giá chất lượng lời khuyên ..."
  - "auditing LLM financial advice low-resource languages Southeast Asia multilingual investment advice consistency Vietnamese Indonesian Thai 2026"
  - "đánh giá mô hình ngôn ngữ lớn tư vấn tài chính cá nhân tiếng Việt thiên lệch lời khuyên đầu tư vàng tiết kiệm chứng khoán ..."
- **Công trình gần nhất** (đều là preprint/working paper):
  - IFAAB, Mahajan (2026, arXiv 2610.38239, preprint): 31.734 câu trả lời của GPT-4o cho persona Ấn Độ. Rất gần về thiết kế; chỉ "đổi sang Việt Nam" thì đóng góp yếu.
  - "Same Person, Different Advice" (2026, arXiv 2610.23060, preprint): đo độ ổn định, tiếng Anh, dữ liệu Mỹ và Úc.
  - Choukhmane et al. (2026, NBER w35574, working paper): mô phỏng hệ quả vòng đời, người Mỹ.
  - Baldinger (2026, arXiv 2612.17424, preprint): nối prompt với giao dịch thật.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: Giữ nguyên hồ sơ, đổi ngôn ngữ prompt và đổi nước cư trú có làm phân bổ tài sản và tỷ lệ lỗi thực tế thay đổi không?
  - *Thiết kế*: factorial 2 × 2 (ngôn ngữ × bối cảnh), nhân với persona; lặp nhiều lần mỗi ô.
  - *Dữ liệu*: tự tạo hồ sơ; một bộ câu hỏi có đáp án theo luật và biểu phí (thuế bán cổ phiếu, bảo hiểm tiền gửi, điều kiện mua trái phiếu riêng lẻ), hai người gán nhãn.
  - *Baseline*: prompt tiếng Anh; mô hình mở đa ngôn ngữ; RAG trên văn bản pháp luật.
  - *Metric*: tỷ lệ lỗi thực tế, chênh lệch phân bổ, phương sai giữa các lần lặp, kappa.
  - *Bác bỏ*: chênh lệch do ngôn ngữ và bối cảnh không vượt dao động giữa các lần lặp.
- **Khả thi**: cao. Mô hình mở cỡ 7–8B lượng tử hóa chạy được trên Colab/Kaggle; API thương mại tốn phí. Phần khó là đáp án chuẩn, cần người hiểu luật rà soát. Quy định đổi nhanh nên phải ghi ngày.
- **Độ tin cậy của gap**: **trung bình**. Mảng này tăng rất nhanh trong 2026.

## G6.6. Tin tiếng Việt có dự báo được giá khi chặn rò rỉ thời gian?

- **Khoảng trống**: Chưa thấy kiểm định nào ở cấp cổ phiếu dùng dấu thời gian đến phút, chia theo thời gian, và kiểm xem LLM có "nhớ" kết quả tương lai của tin tiếng Việt hay không.
- **Loại**: kết quả mâu thuẫn.
- **Vì sao Việt Nam cho câu trả lời mới**: Biên độ có thể kéo phản ứng với tin mạnh sang phiên sau. Khi đó dự báo được giá **không** đồng nghĩa với kiếm được lời. Cần tách "giá phản ánh chậm vì biên độ" khỏi "nhà đầu tư phản ứng chậm".
- **Bằng chứng**: `vu-2023-phobert-news` không thấy lợi suất trung bình đổi quanh tin. `phong-2026-sentiment-vnindex` kết luận cảm xúc giúp dự báo, nhưng AUC tối đa 0,62 và dùng 10-fold. `nguyen-2026-vifinclass` có dữ liệu tin nhưng không nối với giá.
- **Truy vấn phản chứng**:
  - "Vietnam news sentiment LLM stock return prediction look-ahead bias point-in-time CafeF Vietstock dataset 2026"
  - "Vietnamese stock movement prediction news LLM conference paper 2025 ACL OR PACLIC OR KSE OR SOICT dataset VN30"
  - "tin tức tài chính CafeF mô hình ngôn ngữ lớn dự báo lợi suất cổ phiếu Việt Nam cảm xúc tin tức nghiên cứu 2026"
- **Công trình gần nhất**:
  - Một bài trên Tạp chí Công Thương dùng PhoBERT, tin CafeF và Sentiment-GARCH cho cổ phiếu HOSE 2019–2026. Mới xem mô tả, chưa đọc toàn văn.
  - `nguyen-2025-tprr-crash` (KSE 2025): LLM dự báo sụp giá **danh mục** từ tin tiếng Việt, AUROC 0,781 so với 0,738. Đây không phải dự báo cấp cổ phiếu, giai đoạn chỉ hơn ba tháng, và abstract không đề cập kiểm tra trí nhớ của LLM. Vì vậy gap còn, nhưng không được nói "chưa ai dùng LLM với tin tiếng Việt để dự báo giá".
  - Ngoài Việt Nam: arXiv 2309.17322 (preprint) dùng cách ẩn tên công ty để đo look-ahead bias.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: Sau khi chặn rò rỉ, tín hiệu tin có thêm rank IC so với chỉ dùng giá không, và phần đó có nằm ở phiên chạm biên độ không?
  - *Dữ liệu*: tin có giờ đăng, giá ngày; tập kiểm tra nằm sau ngày cắt dữ liệu huấn luyện của LLM.
  - *Baseline*: chỉ giá; từ điển; PhoBERT; LLM với tên công ty bị ẩn.
  - *Metric*: rank IC ngoài mẫu, chênh lệch có/không ẩn tên, lợi nhuận ròng theo khung G6.2.
  - *Bác bỏ*: IC tăng thêm không khác 0 sau block bootstrap.
- **Khả thi**: trung bình. Tính toán vừa sức Colab/Kaggle. Rào cản là bản quyền và điều khoản thu thập tin; có thể chỉ công bố URL, giờ đăng và nhãn.
- **Độ tin cậy của gap**: **trung bình**, vì hai công trình gần nhất mới đọc ở mức abstract hoặc mô tả.

## G6.7. Thanh khoản làm tăng hay giảm rủi ro sụp giá?

- **Khoảng trống**: Ba bài cùng thị trường cho kết luận khác dấu, chưa thấy bài nào tái lập trên cùng mẫu và kiểm tra vai trò của biên độ giá trong thước đo.
- **Loại**: kết quả mâu thuẫn.
- **Vì sao Việt Nam cho câu trả lời mới**: NCSKEW và DUVOL đo độ lệch của lợi suất. Biên độ chia nhỏ một cú sập thành nhiều phiên sàn, đồng thời làm Amihud tăng vì khối lượng cạn. Hai biến vì vậy có thể liên hệ với nhau một cách cơ học. Mức chặn khác nhau giữa HOSE và HNX giúp kiểm điều này.
- **Bằng chứng**: `dinh-2023-liquidity-crash` (thanh khoản làm **giảm** rủi ro), `nguyen-2024-blockholders` (làm **tăng**), `tran-2026-crash-ml` (thanh khoản kém là yếu tố hàng đầu của crash risk).
- **Truy vấn phản chứng**:
  - "stock liquidity crash risk Vietnam conflicting evidence replication price limits frontier market 2025 2026"
  - "Vietnam margin lending stock crash" và "Vietnam stock price crash herding COVID frontier market" (Crossref)
  - "rủi ro sụp giá cổ phiếu thanh khoản Việt Nam NCSKEW DUVOL biên độ giá nghiên cứu 2025 2026" (chỉ ra tin báo chí)
- **Công trình gần nhất**: Manh et al. (2025, *Asian Journal of Economic Modelling*), HOSE 2016–2022, cũng cho dấu âm. Bài này thêm một phiếu, không giải thích mâu thuẫn.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: Dấu của hệ số phụ thuộc vào mẫu, thước đo hay biên độ giá?
  - *Thiết kế*: tái lập cả hai đặc tả trên một mẫu chung; specification curve; thay lợi suất tuần bằng lợi suất gộp qua chuỗi phiên sàn; mô phỏng như G6.3.
  - *Dữ liệu*: giá, khối lượng, báo cáo tài chính năm; sở hữu tổ chức.
  - *Baseline*: hai đặc tả gốc.
  - *Metric*: tỷ lệ đặc tả dương/âm và có ý nghĩa.
  - *Bác bỏ*: dấu ổn định qua mọi đặc tả, tức mâu thuẫn chỉ do mẫu.
- **Khả thi**: trung bình. CPU là đủ. Dữ liệu sở hữu tổ chức thường nằm trong gói trả phí như FiinGroup.
- **Độ tin cậy của gap**: **trung bình–cao**. Mâu thuẫn thấy rõ ngay ở abstract; cơ chế biên độ vẫn là giả thuyết của nhóm soạn.

## G6.8. Cảnh báo chậm trả của tổ chức phát hành trái phiếu riêng lẻ

- **Khoảng trống**: Mô hình distress ở Việt Nam học trên công ty **niêm yết**. Chưa thấy mô hình dự báo chậm trả gốc/lãi cho tổ chức phát hành riêng lẻ **chưa niêm yết**.
- **Loại**: chưa nghiên cứu.
- **Vì sao Việt Nam cho câu trả lời mới**: Phát hành riêng lẻ vẫn chiếm phần lớn (64,5% giá trị phát hành quý 1/2026, theo [VnEconomy](https://vneconomy.vn/128-nghin-ty-dong-trai-phieu-co-van-de-trong-quy-12026-chu-yeu-o-nhom-bat-dong-san.htm)). Câu hỏi có giá trị chung là: mô hình học từ công ty niêm yết có chuyển được sang công ty ít thông tin hơn không?
- **Bằng chứng**: `nam-2026-distress` (chỉ niêm yết), `nghiem-2026-bond-em` (coupon lúc phát hành), `nguyen-2024-realestate-bond` (54 quan sát quý, dữ liệu gộp).
- **Truy vấn phản chứng**:
  - "Vietnam corporate bond default prediction private placement issuers late payment machine learning study chậm trả trái phiếu doanh nghiệp dự báo vỡ nợ"
  - "Vietnam corporate bond market crisis 2022 Van Thinh Phat Decree 65 empirical study stock returns banks spillover journal"
  - "trái phiếu doanh nghiệp riêng lẻ Việt Nam nghiên cứu định lượng chậm trả tổ chức phát hành mô hình dự báo HNX công bố thông tin 2025 2026 tạp chí"
- **Công trình gần nhất**: `nam-2026-distress`; Tran et al. (2022, *Data*) cũng dùng công ty niêm yết và gợi ý ứng dụng cho tổ chức phát hành trái phiếu.
- **Thực nghiệm đề xuất**:
  - *Câu hỏi*: Mô hình học trên công ty niêm yết giữ được bao nhiêu precision ở nhóm chưa niêm yết?
  - *Dữ liệu*: công bố thông tin trái phiếu và thông báo chậm trả, ghép thủ công với đặc điểm lô phát hành.
  - *Baseline*: logistic với kỳ hạn, coupon, ngành; random forest của `nam-2026-distress`.
  - *Metric*: PR-AUC, precision ở top 10%, Brier score; chia theo thời gian.
  - *Bác bỏ*: mô hình chuyển giao không hơn logistic chỉ dùng đặc điểm lô.
- **Khả thi**: **thấp**. Chưa xác nhận dữ liệu tải được hàng loạt; báo cáo tài chính công ty chưa niêm yết thiếu nhiều; chậm trả tập trung ở bất động sản và năng lượng nên dễ chỉ học ra ngành. Cần thử thu thập 50 tổ chức phát hành trước khi quyết định.
- **Độ tin cậy của gap**: **trung bình**.

---

## Ý tưởng đã loại hoặc thu hẹp

- **"Chưa có event study về nâng hạng FTSE"**: bị bác bởi luận văn Aalto 2026; thu hẹp thành G6.4.
- **"Chưa ai nghiên cứu room ngoại và thanh khoản"**: bị bác bởi Le (2026, preprint); chỉ giữ trong G6.4.
- **"Chưa có benchmark tài chính tiếng Việt"**: bị bác bởi `toan-2025-vinumqa`, `nguyen-2026-vifinclass`, `nguyen-2025-finstat2sql` và ViFinFactCheck (arXiv 2612.09879, preprint; 10.034 cặp claim–evidence).
- **Mobile Money và hộ gia đình**: khung pháp lý lâu dài có hiệu lực từ 1/1/2026 và tăng hạn mức gấp mười. Nhưng chính sách áp dụng đồng loạt, Global Findex là cắt ngang, chưa thấy nhóm đối chứng đáng tin. Không đủ thành gap khả thi.
- **T+2 sang T+0**: đã có `bhanu-2024-t1-india`; Việt Nam mới ở mức nghiên cứu chính sách, chưa có sự kiện để kiểm.
