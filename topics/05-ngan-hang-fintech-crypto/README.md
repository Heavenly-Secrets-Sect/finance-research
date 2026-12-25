# Ngân hàng, fintech và crypto (2023–2026)

Khảo sát này gồm 40 paper đã xuất bản ở tạp chí hoặc hội nghị. Ngày tra: 2026-12-25. Chi tiết từng paper nằm trong `papers.json`; hướng nghiên cứu còn trống nằm trong `gaps.md`.

**Mức đọc.** Chỉ đọc abstract; ba paper có đọc thêm phần kết luận hoặc hạn chế (`correia-2025-failing-banks`, `wang-2026-evmbench`, `mafrur-2026-tokenized-illiquid`). Các nhận định dưới đây vì thế ở mức kết quả chính, không đi sâu vào độ chắc của phương pháp.

## 1. Bối cảnh

Ba chuyển động định hình giai đoạn này:

1. **Khủng hoảng ngân hàng khu vực Mỹ 03/2023.** Lãi suất tăng làm giảm giá trị tài sản dài hạn. Người gửi tiền không được bảo hiểm rút rất nhanh. Silicon Valley Bank (SVB) là ca điển hình.
2. **Crypto nối chặt hơn với tài chính truyền thống.** Stablecoin giữ dự trữ bằng USD và kho bạc. Token kho bạc Mỹ xuất hiện. DeFi lending chuyển sang vay vòng lặp.
3. **AI đi vào hai phía.** Vừa là công cụ mô phỏng và kiểm toán, vừa là nguồn rủi ro mới.

Điểm chung là **run**: ai cũng muốn rút trước người khác. Cơ chế này lặp lại ở ngân hàng, stablecoin và DeFi. Khác biệt lớn là tốc độ. Trung vị thời gian tới đỉnh căng thẳng là 1 ngày với stablecoin, 9 ngày với ngân hàng và 20 ngày với prime MMF (`zouari-2026-crisis-speed`).

## 2. Thuật ngữ nhanh

| Thuật ngữ | Nghĩa ngắn |
|---|---|
| Uninsured deposits | Tiền gửi vượt mức bảo hiểm, dễ rút khi có tin xấu |
| Deposit beta | Phần thay đổi lãi suất chính sách được chuyển vào lãi suất tiền gửi |
| Deposit franchise | Giá trị ngân hàng có được nhờ trả lãi tiền gửi thấp hơn thị trường |
| HTM | Chứng khoán ghi "giữ đến đáo hạn", không phải ghi lỗ theo giá thị trường |
| NBFI / NDFI | Trung gian tài chính ngoài ngân hàng: quỹ, tín dụng tư nhân... |
| Depeg | Stablecoin lệch khỏi mốc 1 USD |
| MEV | Giá trị rút được nhờ sắp xếp thứ tự giao dịch trong khối |
| PBS / ePBS | Tách người dựng khối và người đề xuất khối; ePBS là bản nằm trong giao thức |
| Looping | Thế chấp, vay, mua thêm tài sản thế chấp, rồi lặp lại |

## 3. Các dòng nghiên cứu

### 3.1. Ngân hàng: lãi suất, tiền gửi và run

- **Lỗ lãi suất.** Từ Q1/2022 đến Q1/2023, giá trị thị trường của tài sản ngân hàng Mỹ giảm trung bình 10%, khoảng 2 nghìn tỷ USD (`jiang-2024-fragility`).
- **Tài sản thanh khoản vẫn có thể bị run.** Giá trị deposit franchise cao khi lãi suất cao, nhưng mất ngay khi người gửi rời đi (`drechsler-2026-deposit-franchise-runs`).
- **Tiền gửi phòng hộ kém hơn tưởng.** Deposit beta tăng theo lãi suất (`emin-2025-deposit-betas`).
- **Phòng hộ ít, dùng kế toán nhiều.** Chỉ khoảng 6% tài sản được phòng hộ bằng phái sinh; khoảng 700 tỷ USD chứng khoán được chuyển sang HTM (`granja-2026-book-value`).
- **Mạng xã hội khuếch đại.** Ngân hàng hiện diện nhiều trên Twitter mất thêm 4,3 điểm phần trăm vốn hóa. Yếu tố chính là mức chú ý, không phải sentiment tiêu cực (`cookson-2026-social-media`).
- **Nhìn dài hạn.** Phá sản ngân hàng 1863–2024 dự báo được bằng chỉ tiêu kế toán đơn giản (`correia-2025-failing-banks`).

### 3.2. Nonbank và truyền dẫn tiền tệ

- Khi tiền tệ thắt chặt, nonbank ở Đan Mạch tăng cho vay và làm yếu tác động của chính sách (`cucic-2025-nonbank-mp`).
- Tín dụng fintech ở 19 nước cũng phản ứng yếu hơn tín dụng ngân hàng (`cornelli-2024-fintech-mp`).
- Nợ tư nhân không thay thế hẳn ngân hàng. Nó thay khoản vay kỳ hạn, nhưng làm người vay dựa nhiều hơn vào hạn mức tín dụng ngân hàng (`haque-2026-private-debt`). Rủi ro thanh khoản vì vậy quay về ngân hàng.

### 3.3. AI và ổn định tài chính

Mảng này còn ít bài đã qua bình duyệt:

- Lý thuyết: AI làm khủng hoảng nhanh và nặng hơn, qua dữ liệu chung, tốc độ và tính bổ sung chiến lược (`danielsson-2025-ai-crises`).
- Mô phỏng: người gửi tiền do LLM đóng vai giúp thử thông điệp trấn an (`kazinnik-2026-bank-run-interrupted`).

Có nhiều preprint mới trong 2026, kết quả chưa thống nhất. Xem `gaps.md`, mục G5.2.

### 3.4. Fintech, BigTech, open banking

- Tín dụng dựa trên dữ liệu nền tảng giúp người bán nhỏ tăng trưởng, nhất là người ít tài sản thế chấp (`hau-2024-fintech-credit`).
- Dấu vết thanh toán không tiền mặt cũng là tín hiệu tín dụng (`ghosh-2025-cashless`).
- Fintech/BigTech credit có vẻ bổ sung hơn là thay thế, theo dữ liệu 79 nước tới 2018 (`cornelli-2023-bigtech-drivers`).
- Open banking có hai mặt. Lý thuyết cảnh báo người vay có thể thiệt nếu fintech được lợi thế quá mức (`he-2023-open-banking`). Thực nghiệm thấy fintech gia nhập nhiều hơn và SME có thêm quan hệ vay (`babina-2025-open-banking`).

### 3.5. CBDC

- Ngân hàng không nhất thiết bị thu hẹp. Nếu thị trường tiền gửi kém cạnh tranh, CBDC có thể làm cho vay tăng 1,57% (`chiu-2023-cbdc-market-power`).
- Lượng tối ưu cho khu vực euro ước tính 15–45% GDP quý (`burlon-2024-optimal-cbdc`).
- Cầu rất khó đoán: 4–52% tài sản thanh khoản, và dưới 20% nếu ngân hàng phản ứng (`li-2023-cbdc-demand`).

Cả ba đều dựa vào mô hình, khảo sát hoặc tin tức. Trong danh mục này chưa có bài đã xuất bản dùng dữ liệu CBDC đang vận hành.

### 3.6. Stablecoin

- **Đánh đổi giữa ổn định giá và rủi ro run.** Tether trung bình chỉ cho 6 tác nhân mỗi tháng đổi ra tiền. Mở rộng arbitrage giúp giá ổn định hơn, nhưng làm run dễ xảy ra hơn (`ma-2026-stablecoin-runs`).
- **Minh bạch không đủ để công bằng.** Ở Terra, nhà đầu tư lớn đọc tín hiệu on-chain và thoát trước (`liu-2026-terra`).
- **So với quỹ thị trường tiền tệ.** Cấu trúc giống, nhưng stablecoin biến động hơn và kém minh bạch hơn (`oefele-2024-stablecoin-mmf`).
- **Dự báo.** Có mô hình cho depeg của bốn đồng lớn (`lee-2025-depeg-prediction`) và cho khả năng "chết" của 98 đồng (`fantazzini-2025-stablecoin-failure`).

### 3.7. DeFi lending và DEX

- Người gửi vào Aave V2 tìm lợi suất; người vay chủ yếu đầu cơ (`cornelli-2025-aave`).
- Mô phỏng với stETH cho thấy chiến lược vay vòng lặp (looping) có thể khuếch đại thanh lý dây chuyền (`xiong-2025-leverage-staking`).
- AMM có thể vượt sổ lệnh trong một số điều kiện (`lehar-2025-uniswap`).

### 3.8. MEV

Kết quả lặp lại ở mọi nghiên cứu là **tập trung**:

| Đối tượng | Mức tập trung | Nguồn |
|---|---|---|
| Builder Ethereum | 2 builder tạo hơn 85% số khối | `yang-2025-builder-market` |
| Arbitrage CEX-DEX | 3 searcher chiếm ba phần tư giá trị | `wu-2025-cex-dex` |
| Arbitrage nhiều chain | 5 địa chỉ làm hơn nửa số giao dịch | `oz-2025-cross-chain-arbitrage` |

PBS còn có xu hướng làm tăng kiểm duyệt thay vì giảm (`heimbach-2023-pbs`).

### 3.9. An toàn smart contract và bridge

- 181 sự cố từ 2018 đến 2022 gây thiệt hại ít nhất 3,24 tỷ USD. Hơn nửa số vụ không thực thi nguyên tử, nên còn thời gian để cứu (`zhou-2023-sok-defi-attacks`).
- Tấn công oracle qua nhiều giao dịch đã phổ biến hơn loại một giao dịch (`xi-2024-pomabuster`).
- Tấn công bridge gây thiệt hại gần 4,3 tỷ USD từ 2021 (`wu-2025-bridgeguard`).
- Tác tử AI đã tự khai thác được một phần lỗ hổng trong benchmark (`wang-2026-evmbench`). Kết quả này đang bị tranh luận; xem G5.3.

### 3.10. Tokenization

- Token hóa **không** tự tạo ra thanh khoản. Token vàng được giao dịch đều hơn nhiều token kho bạc và tín dụng tư nhân (`mafrur-2026-tokenized-illiquid`).
- Thị trường token kho bạc rất tập trung: 4 sản phẩm chiếm 59,2% tài sản; sản phẩm trung vị có 19 địa chỉ (`wang-2026-tokenized-treasuries`).
- Có thể giải mã lời gọi contract để suy vai trò địa chỉ (`luo-2026-rwa-treasuries`).

## 4. Đồng thuận và mâu thuẫn

**Khá thống nhất**
- Tiền gửi không bảo hiểm cộng với lỗ lãi suất làm ngân hàng dễ tổn thương.
- Nonbank và fintech phản ứng với chính sách tiền tệ khác ngân hàng.
- MEV và token kho bạc đều tập trung vào ít tác nhân.
- Token hóa khác với thanh khoản.

**Chưa thống nhất**

| Câu hỏi | Một phía | Phía kia |
|---|---|---|
| Run là do nền tảng xấu hay do phối hợp? | Nền tảng: `correia-2025-failing-banks` | Run tự hiện thực và mạng xã hội: `jiang-2024-fragility`, `cookson-2026-social-media` |
| CBDC làm co hay giãn ngân hàng? | Giãn khi có market power: `chiu-2023-cbdc-market-power` | Có tác động thu hẹp trung gian: `burlon-2024-optimal-cbdc` |
| Open banking có lợi cho người vay? | Phần lớn có: `babina-2025-open-banking` | Có thể hại: `he-2023-open-banking` |
| ML phức tạp có đáng dùng? | Không hơn mô hình tuyến tính với phá sản ngân hàng: `gupta-2025-text-failures` | Được đề xuất cho depeg: `lee-2025-depeg-prediction` |

Hai phía không phải lúc nào cũng loại trừ nhau. Ví dụ, `correia-2025-failing-banks` chỉ xét run dẫn tới phá sản, nên không phủ định run hoảng loạn ở ngân hàng còn sống.

## 5. Dữ liệu dùng được

| Nguồn | Nội dung | Lưu ý |
|---|---|---|
| [FFIEC CDR](https://cdr.ffiec.gov/public/PWS/DownloadBulkData.aspx) | Call Report và UBPR, tải hàng loạt | Theo quý; không thấy run trong ngày |
| Event log Ethereum và L2 | Vị thế, thanh lý, mint/burn | Cần archive node hoặc nền tảng truy vấn |
| Dune Analytics | Truy vấn on-chain | Cần kiểm hạn mức |
| RWA.xyz, Etherscan | Token kho bạc, vàng, tín dụng | `mafrur-2026-tokenized-illiquid` dùng; lịch sử ngắn |
| DeFiHackLabs | Tái hiện các vụ tấn công DeFi | Có thể đã nằm trong dữ liệu huấn luyện của LLM |

Không có sẵn cho nhóm sinh viên: dữ liệu thanh toán liên ngân hàng, sổ đăng ký tín dụng, dữ liệu khoản vay của nền tảng BigTech.

## 6. Xu hướng theo năm

| Năm | Số paper | Trọng tâm trong danh mục |
|---|---|---|
| 2023 | 6 | CBDC lý thuyết, open banking, đo PBS, hệ thống hóa tấn công DeFi |
| 2024 | 6 | Rủi ro lãi suất sau SVB, tín dụng fintech, so stablecoin với MMF |
| 2025 | 16 | Phá sản ngân hàng dài hạn, dự báo depeg, MEV, bridge, AI và khủng hoảng |
| 2026 | 12 | Run trên deposit franchise, Terra, token kho bạc, tác tử AI |

Số lượng phản ánh cách chọn paper, không phải sản lượng của cả lĩnh vực.

Hướng dịch chuyển: từ "vì sao SVB sụp" sang "run lan giữa các hệ thống thế nào", và từ mô hình CBDC sang dữ liệu stablecoin và token kho bạc.

## 7. Giới hạn của khảo sát

- Chỉ nhận paper đã xuất bản, nên thiếu nhiều kết quả mới còn ở dạng working paper. Các công trình đó chỉ được nhắc trong `gaps.md`.
- Tìm kiếm bằng OpenAlex, Crossref, IDEAS và web, chủ yếu tiếng Anh. Không rà hết từng số tạp chí.
- `wang-2026-evmbench` không có DOI vì PMLR không cấp; có trang chính thức ở PMLR 306.
- Thanh toán tức thời và bank run ở thị trường mới nổi còn mỏng, vì các bài chính tìm được vẫn là working paper.
