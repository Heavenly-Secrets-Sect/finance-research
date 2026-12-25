# 04. Tài chính doanh nghiệp và tài chính bền vững

Tra cứu đến ngày 2026-12-25. Danh mục có 40 paper đã xuất bản: 7 paper năm 2023, 9 năm 2024, 9 năm 2025 và 15 năm 2026.

Mã trong ngoặc `[...]` là `key` trong `papers.json`. Khoảng trống nghiên cứu nằm ở `gaps.md`.

## Tóm tắt

1. **Phần bù carbon chưa có kết luận chung.** Kết quả đổi theo nguồn phát thải, thang đo và thời điểm dữ liệu được công bố.
2. **Hành động xanh thường không kéo theo giảm phát thải.** Bằng chứng có ở bán nhà máy, trái phiếu xanh, tín dụng ngân hàng và carbon offset.
3. **Số phát thải tự công bố hay bị sửa.** Ở doanh nghiệp lớn của Mỹ, khai thấp xảy ra nhiều gấp đôi khai cao.
4. **LLM chưa giỏi phát hiện gian lận báo cáo tài chính.** Trên benchmark Nhật Bản, Random Forest vẫn đứng đầu. Trên 10-K của Mỹ, mô hình đọc văn bản kém mô hình dùng dữ liệu bảng.
5. **Việc còn nhiều chỗ cho nhóm CS là đo lường và kiểm chứng.** Nhãn, độ trễ của nhãn và phiên bản số liệu là điểm yếu chung của nhiều dòng nghiên cứu.

## Bối cảnh

Tài chính doanh nghiệp hỏi ba câu: doanh nghiệp lấy vốn ở đâu, đầu tư vào gì, và ai giám sát họ. Tài chính bền vững thêm một câu: thị trường vốn có làm doanh nghiệp bớt gây hại không.

Hai thay đổi định hình giai đoạn 2023–2026:

- **AI đóng cả hai vai.** AI là tài sản doanh nghiệp đầu tư, đồng thời là người đọc báo cáo của họ.
- **Dữ liệu văn bản trở thành thước đo chuẩn.** Earnings call, 10-K và báo cáo bền vững được dùng để đo rủi ro khí hậu, thiên nhiên và greenwashing.

Mốc trước 2023 cần biết (không nằm trong danh mục):

- Berg, Kölbel và Rigobon (Review of Finance, 2022) phân rã bất đồng xếp hạng ESG: 56% do cách đo, 38% do phạm vi, 6% do trọng số.
- Bolton và Kacperczyk (Journal of Financial Economics, 2021) mở đầu tranh luận về phần bù carbon.

## Các dòng nghiên cứu

### 1. AI, giá trị doanh nghiệp và công bố thông tin

- Đầu tư AI đi cùng tăng trưởng doanh thu, lao động và định giá. Kênh chính là đổi mới sản phẩm, lợi ích dồn về doanh nghiệp lớn [babina-2024-ai].
- Danh mục mua doanh nghiệp có lao động tiếp xúc nhiều với Generative AI và bán nhóm ngược lại lãi 5% trong hai tuần sau khi ChatGPT ra mắt. Bằng chứng nghiêng về thay thế lao động [eisfeldt-2026-genai].
- Doanh nghiệp điều chỉnh cách viết khi biết máy đọc hồ sơ của mình [cao-2023-machine].

Hai paper đầu đo hai thứ khác nhau. Babina đo lao động AI đã tuyển, Eisfeldt đo mức công việc *có thể* bị AI ảnh hưởng. Không nên dùng thay cho nhau.

### 2. Gian lận báo cáo tài chính

- Chỉ khoảng một phần ba gian lận bị phát hiện trong điều kiện bình thường. Ước tính 10% doanh nghiệp đại chúng lớn ở Mỹ gian lận mỗi năm [dyck-2023-pervasive].
- Gian lận chưa bị phát hiện có xu hướng lớn dần, nên phân phối quy mô có đuôi nặng [cheynel-2024-powerlaw].
- Bộ dữ liệu 10-K kèm nhãn AAER cho thấy văn bản MD&A chỉ đạt AUC khoảng 0,52–0,68, thấp hơn dữ liệu bảng (0,71–0,72) [amin-2025-fraud].
- Trên báo cáo Nhật Bản, LLM mạnh nhất chỉ nhỉnh hơn logistic regression, và Random Forest đứng đầu [sugiura-2026-edinet].
- Bài tổng quan ba thập kỷ kết luận mô hình thất bại phần lớn vì sai lệch trong dữ liệu và đánh giá [cai-2026-fraudreview].

Hệ quả thực hành: nhãn "không gian lận" thực ra là "chưa bị phát hiện". Accuracy cao trên dữ liệu lệch lớp không nói lên điều gì.

### 3. Cấu trúc vốn, M&A, PE/VC và private credit

- Doanh nghiệp khó thay đổi quy mô dùng ít nợ hơn [gu-2026-inflexibility].
- Về lý thuyết, trái phiếu xanh lãi suất thấp không giảm chi phí vốn chung, vì các chứng khoán còn lại trở nên "nâu" hơn. Thực tế có dấu hiệu lệch khỏi định lý này [feldhutter-2024-esgmm].
- Giá mua đòi hỏi ROE cải thiện quá nhiều là dấu hiệu sớm của thương vụ M&A kém [ellahie-2024-ma].
- Tác động việc làm của buyout trái chiều: giảm 12% với doanh nghiệp đại chúng, tăng 15% với doanh nghiệp tư nhân [davis-2025-buyouts].
- Cắt nguồn vốn VC ở một vùng làm startup nhận ít vốn hơn và rời đi [chen-2025-vc].
- Nhà bảo trợ PE làm thay một phần việc giám sát của ngân hàng, nhờ đó phi ngân hàng cho vay nhiều hơn [haque-2026-pe].
- Direct lender dùng covenant và giám sát chủ động, giống ngân hàng hơn là nhà đầu tư thụ động [jang-2026-direct].

### 4. Rủi ro khí hậu và phần bù carbon

| Paper | Kết luận | Lựa chọn dữ liệu quyết định |
|---|---|---|
| [bolton-2023-global] | Có phần bù dương ở phần lớn các nước | Mức và tăng trưởng phát thải |
| [aswani-2023-carbon] | Quan hệ biến mất | Dùng số tự công bố hoặc cường độ phát thải |
| [zhang-2024-carbon] | Âm ở Mỹ, không có ý nghĩa toàn cầu | Tính độ trễ công bố dữ liệu |

Bolton và Kacperczyk đã phản bác Aswani và cộng sự bằng một bài Comment trên Review of Finance. Tranh luận vì vậy còn mở.

Về đo lường, có hai thước đo từ earnings call: một dùng học máy tìm từ khóa [sautner-2023-firm], một dùng từ điển tách rủi ro vật lý với chuyển dịch [li-2024-climate].

Về tác động thực, ngân hàng cam kết khí hậu cho doanh nghiệp phát thải cao vay ít hơn. Những doanh nghiệp này co lại nhưng phát thải không giảm [kacperczyk-2026-bank].

### 5. ESG, xếp hạng và dòng tiền

- Thêm một tổ chức xếp hạng làm bất đồng cùng phạm vi giảm và chất lượng dự báo tăng [chen-2025-rating].
- Cổ phiếu ESG thắng thị trường giai đoạn 2012–2023 là nhờ dòng tiền đẩy giá. Mỗi đô la chảy vào làm vốn hóa nhóm này tăng 0,8 đô la [beck-2026-flow].

Bài học: lợi suất ESG trong quá khứ không phải bằng chứng cho lợi suất kỳ vọng.

### 6. Trái phiếu xanh và greenium

- Greenium khoảng 8,2 điểm cơ bản, tập trung ở tổ chức phát hành tài chính. Doanh nghiệp phát thải cao không giảm phát thải đáng kể sau khi phát hành [aswani-2026-greenbonds].
- Greenium đến từ nhóm nhà đầu tư chú trọng ESG, vốn ít nhạy cảm với giá [wang-2026-greenium].

### 7. Greenwashing

Bằng chứng kinh tế:

- Bán nhà máy ô nhiễm giúp bên bán có điểm ESG cao hơn, nhưng ô nhiễm không giảm [duchin-2024-pollution].
- Sau khi bị hạ xếp hạng ESG, doanh nghiệp khó tự giảm phát thải mua thêm offset. Nhóm ít bị giám sát chọn loại rẻ, chất lượng thấp [kim-2026-offsets].
- Doanh nghiệp cam kết giảm phát thải có giảm thật, nhưng họ vốn đã phát thải thấp [bolton-2026-commitments].

Bằng chứng từ văn bản:

- Phát ngôn khí hậu thiếu cụ thể đi cùng phát thải tăng nhanh hơn và nhiều tin xấu hơn [bingler-2024-cheap].
- Doanh nghiệp vi phạm môi trường viết báo cáo CSR dài, tích cực và khó đọc hơn [gorovaia-2024-csr].

Công cụ NLP:

- Phát hiện mục tiêu net zero [schimanski-2023-netzero].
- Đánh giá mức tham gia chính sách khí hậu [morio-2023-policy].
- LLM vừa chấm vừa tô xanh báo cáo; so sánh cặp bền hơn chấm điểm số [chuang-2025-judging].

### 8. Đa dạng sinh học

- Rủi ro đa dạng sinh học đã có dấu vết trong giá cổ phiếu [giglio-2025-biodiversity] và chênh lệch lợi suất trái phiếu sau COP15 [soylemezgil-2026-bonds].
- Doanh nghiệp phụ thuộc nhiều vào thiên nhiên lại hiếm khi nói về điều đó. Tương quan với lượng nhắc trong earnings call dưới 0,05 [garel-2025-nature].
- Vốn tư nhân tự tìm đến dự án có rủi ro-lợi suất tốt. Các dự án còn lại cần blended finance [flammer-2025-biodiversity].

### 9. Dữ liệu phát thải

- Số liệu tự công bố của 266 doanh nghiệp lớn ở Mỹ thường bị sửa, và phần khai thấp là 135 triệu tấn [cohen-2026-revisions].
- Có bộ chuẩn 139 báo cáo để kiểm mô hình trích xuất [beck-2025-ghg].
- Scope3Trace giữ cả số ban đầu lẫn số sửa, kèm trang bằng chứng. Hiện mới có 36 cặp doanh nghiệp-năm nhiều phiên bản [zheng-2026-scope3trace].

## Đồng thuận và mâu thuẫn

**Khá thống nhất** (nhiều paper độc lập cùng hướng):

- Tín hiệu xanh và kết quả môi trường thường lệch nhau.
- Công bố bằng lời phụ thuộc động cơ của doanh nghiệp, nên im lặng không có nghĩa là không có rủi ro.
- Gian lận quan sát được chỉ là một phần của gian lận thực.

**Còn mâu thuẫn:**

- Có phần bù carbon hay không (mục 4).
- Áp lực tài chính có giảm phát thải không. Doanh nghiệp cam kết có giảm [bolton-2026-commitments], nhưng siết tín dụng thì không [kacperczyk-2026-bank].
- Bất đồng xếp hạng ESG tốt hay xấu. Cạnh tranh làm bất đồng giảm và chất lượng tăng [chen-2025-rating], nhưng mô hình lý thuyết của Azarmsa và Shapiro (Journal of Finance, 2026, doi 10.1111/jofi.70078, ngoài danh mục) cho thấy chuyên môn hóa tốt cho thông tin cũng làm bất đồng tăng.

## Dữ liệu dùng được

| Nguồn | Nội dung | Truy cập |
|---|---|---|
| SEC EDGAR | 10-K, 10-Q, 8-K, XBRL | Miễn phí |
| SEC BDC Data Sets | Danh mục khoản vay của BDC, dạng XBRL | Miễn phí |
| EDGAR Log File | Lượt tải hồ sơ; có 2003–06/2017 và 05/2020–06/2025, thiếu đoạn giữa | Miễn phí |
| EPA ECHO, TRI, GHGRP | Vi phạm, chất độc và phát thải theo cơ sở ở Mỹ | Miễn phí |
| Amin & Aßenmacher (Zenodo 17121948) | MD&A kèm nhãn AAER | Miễn phí |
| EDINET-Bench | Báo cáo Nhật Bản, có nhãn gian lận | Miễn phí |
| Scope3Trace, Beck et al. | Phát thải trích từ báo cáo bền vững | Công khai |
| Thước đo của Giglio et al. | Exposure đa dạng sinh học | Công khai |
| CRSP, Compustat, Trucost, MSCI, LSEG | Giá, kế toán, phát thải, xếp hạng | Trả phí |
| Revelio/LinkedIn, PitchBook, Preqin | Nhân sự, PE/VC | Trả phí |

Chưa tải bộ nào về để kiểm chất lượng. Cần đọc điều khoản sử dụng trước khi dùng.

## Xu hướng theo năm

- **2023:** chuẩn hóa thước đo từ văn bản và tranh luận phần bù carbon.
- **2024:** soi lại kết quả cũ (độ trễ dữ liệu, cheap talk) và theo dõi hành động thực.
- **2025:** đa dạng sinh học thành chủ đề riêng trên Review of Finance; xuất hiện benchmark công khai cho gian lận và phát thải.
- **2026:** AI và private credit lên tạp chí hàng đầu; nhiều paper đo hệ quả thực thay vì chỉ đo giá.

Nhận xét này dựa trên 40 paper đã chọn, không phải thống kê toàn ngành.

## Giới hạn của khảo sát

- Chỉ 5 paper được mở toàn văn và đọc các phần chính cùng phần hạn chế: `amin-2025-fraud`, `chuang-2025-judging`, `garel-2025-nature`, `zheng-2026-scope3trace`, `sugiura-2026-edinet`. Các paper còn lại đọc ở mức abstract.
- `jang-2026-direct` và `cohen-2026-revisions`: trang tạp chí không mở được. Nội dung lấy từ abstract luận án và bài tóm tắt của Harvard Business School.
- Danh mục nghiêng về Mỹ và các tạp chí tài chính tiếng Anh. Việt Nam thuộc chủ đề 06.
- Preprint và working paper chỉ xuất hiện trong `gaps.md`.
