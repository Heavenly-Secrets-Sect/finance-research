# Tổng hợp: xu hướng và xếp hạng gap

Ngày tra: 2026-12-25. Trang này nối sáu chủ đề lại với nhau. Chi tiết, truy vấn và công trình gần nhất nằm trong `gaps.md` của từng chủ đề.

## Các xu hướng lặp lại ở nhiều chủ đề

**1. Trọng tâm chuyển từ mô hình mới sang kiểm tra lại mô hình cũ.** Nhiều paper 2025–2026 cho thấy lợi thế đã công bố nhỏ đi khi đánh giá dài hơn, rộng hơn hoặc với baseline tốt hơn.
- Agent giao dịch LLM: `li-2026-finsaber` (01).
- Foundation model dự báo biến động: `zhong-2026-kronos-volatility`, `chassot-2026-hard` (02).
- Tabular foundation model ở dữ liệu lớn hoặc không IID: `purucker-2026-beyondarena` (03).

**2. Rò rỉ thời gian là lỗi chung.** Nó xuất hiện dưới ba dạng: chia tập ngẫu nhiên (`xue-2026-temporal-leakage`, 01), mô hình nhớ sẵn tương lai (`li-2026-fincad`, 01), và dùng số liệu trước ngày công bố (`zhang-2024-carbon`, 04).

**3. Nhãn không phải sự thật.** Gian lận chưa bị phát hiện bị coi là sạch (`dyck-2023-pervasive`, 04). Hồ sơ bị từ chối không có nhãn (`kozodoi-2025-sampling-bias`, 03). Phát thải tự khai hay bị sửa (`cohen-2026-revisions`, 04).

**4. Chi phí và ràng buộc thực thi đổi kết luận.** Thấy ở factor (`detzel-2023-costs`, 02) và ở các nghiên cứu dự báo cổ phiếu Việt Nam bỏ qua chi phí (`nguyen-2025-vn100-dl`, 06).

**5. Dữ liệu tổng hợp chống đỡ nhiều kết luận.** Rõ nhất là AML (`chen-2026-transxion`, 03). Chưa rõ kết luận có chuyển được sang bộ sinh khác hay dữ liệu thật.

**6. Tiếng Anh và thị trường Mỹ chiếm ưu thế.** Chênh lệch đa ngữ đã được đo (`peng-2026-multifinben`, 01) nhưng chưa tách được nguyên nhân.

Đây là nhận xét trên danh mục đã chọn, không phải thống kê toàn ngành.

## Xếp hạng gap

Thứ tự là **đánh giá của người tổng hợp**, dựa trên ba tiêu chí: độ tin cậy của gap, khả năng làm được bằng dữ liệu công khai với GPU Colab/Kaggle, và giá trị của kết quả kể cả khi giả thuyết bị bác bỏ.

| Hạng | Gap | Vì sao đáng làm | Rủi ro chính | Tin cậy |
|---:|---|---|---|---|
| 1 | [G6.1](../topics/06-viet-nam-hanh-vi-ho-gia-dinh/gaps.md) Siết biên độ khi 299 mã HNX sang HOSE | Sự kiện chưa xảy ra, bắt buộc với mọi mã, chỉ cần CPU | Nhiều thay đổi cùng ngày; **phải lưu dữ liệu trước 28/12/2026** | cao |
| 2 | [G6.2](../topics/06-viet-nam-hanh-vi-ho-gia-dinh/gaps.md) Benchmark cổ phiếu Việt Nam có đủ ràng buộc giao dịch | Dùng lại được, sửa lỗi chung của các bài trước | Khó có dữ liệu mã đã hủy niêm yết | cao |
| 3 | [G3.1](../topics/03-tin-dung-gian-lan-aml/gaps.md) Mức xác suất vỡ nợ của tabular foundation model theo thời gian | Câu hỏi hẹp, dữ liệu công khai | Một nhóm khác đã ghi việc này vào lộ trình | cao |
| 4 | [G1.1](../topics/01-llm-nlp-tai-chinh/gaps.md) Tách ảnh hưởng ngôn ngữ bằng báo cáo song song | Thiết kế ghép cặp sạch, đã thấy dữ liệu | Nhãn iXBRL giữa hai bản có thể khác nhau | trung bình–cao |
| 5 | [G5.2](../topics/05-ngan-hang-fintech-crypto/gaps.md) Người gửi tiền LLM so với dòng tiền gửi thật | Rẻ, gọn, kết quả âm vẫn có ích | Dữ liệu theo quý; mô hình đã biết năm 2023 | trung bình–cao |
| 6 | [G3.2](../topics/03-tin-dung-gian-lan-aml/gaps.md) Kết luận AML có giữ được giữa các bộ sinh | Kiểm nền tảng của cả một dòng nghiên cứu | Không nói gì được về ngân hàng thật | trung bình–cao |
| 7 | [G1.2](../topics/01-llm-nlp-tai-chinh/gaps.md) RAG chọn đúng phiên bản số liệu theo ngày | Lỗi thực tế, dựng được nhãn tự động | Số ca trình bày lại có thể ít | trung bình–cao |
| 8 | [G4.1](../topics/04-tai-chinh-doanh-nghiep-esg/gaps.md) LLM phát hiện gian lận hay chỉ nhớ vụ án | Dữ liệu công khai hoàn toàn | Ít vụ: tập test văn bản có 64 vụ | trung bình–cao |
| 9 | [G2.1](../topics/02-dinh-gia-du-bao-giao-dich/gaps.md) Deep hedging có no-trade band trên quyền chọn thật | Mạng nhỏ, baseline cổ điển rõ ràng | Ít ngày độc lập, file lớn | trung bình–cao |
| 10 | [G1.3](../topics/01-llm-nlp-tai-chinh/gaps.md) So các cách giảm look-ahead bias | Có mô hình theo mốc năm để làm chuẩn | Tín hiệu lợi suất yếu | trung bình–cao |

**Dễ khởi động nhất:** [G6.3](../topics/06-viet-nam-hanh-vi-ho-gia-dinh/gaps.md) (biên độ giá làm lệch thước đo herding). Phần mô phỏng không cần dữ liệu thị trường. Phải đọc toàn văn Dang và Lin (2016) trước.

**Đóng góp lớn nhưng nặng dữ liệu:** [G5.1](../topics/05-ngan-hang-fintech-crypto/gaps.md) (stress test DeFi nhiều tài sản, nhiều giao thức) và [G4.2](../topics/04-tai-chinh-doanh-nghiep-esg/gaps.md) (phần bù carbon với số phát thải lần đầu).

### Gợi ý ghép

- **G6.1 + G6.2 + G6.3** dùng chung dữ liệu giá Việt Nam, có thể thành một chuỗi bài.
- **G5.2 + G5.5** dùng chung Call Report.
- **G1.3 + G4.1** dùng chung kỹ thuật kiểm trí nhớ của LLM.

## Trước khi chốt một gap

1. Đọc toàn văn mọi công trình ở mục "Công trình gần nhất". Phần lớn mới được đọc ở mức abstract.
2. Tra lại phản chứng, gồm Google Scholar và SSRN. Nhiều gap đã bị thu hẹp ngay trong lần khảo sát này; ví dụ G2.2 bị bác phần lớn bởi `zhong-2026-kronos-volatility`.
3. Tải thử một phần dữ liệu và đếm số quan sát dùng được. Chưa có thực nghiệm nào được chạy trong repo này.
4. Kiểm giấy phép và điều khoản của dữ liệu.
