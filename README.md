# finance-research

Khảo sát nghiên cứu trong lĩnh vực tài chính, giai đoạn **2023–2026**: danh mục paper, tổng quan theo chủ đề, và các khoảng trống (gap) chưa được nghiên cứu hoặc thực nghiệm.

- **244 paper** đã đăng ở tạp chí hoặc hội nghị, chia sáu chủ đề. Không nhận preprint và working paper.
- **48 gap**, mỗi gap có truy vấn tìm phản chứng, công trình gần nhất, thực nghiệm đề xuất và tiêu chí bác bỏ.
- Ngày tra: 2026-12-25.

**Bắt đầu ở đây:** [Tổng hợp xu hướng và xếp hạng gap](docs/tong-hop.md)

## Chủ đề

| # | Chủ đề | Paper | Gap |
|---|---|---|---|
| 01 | [LLM và NLP tài chính](topics/01-llm-nlp-tai-chinh/README.md) | [danh mục](topics/01-llm-nlp-tai-chinh/papers.md) | [gap](topics/01-llm-nlp-tai-chinh/gaps.md) |
| 02 | [Định giá tài sản, dự báo và giao dịch](topics/02-dinh-gia-du-bao-giao-dich/README.md) | [danh mục](topics/02-dinh-gia-du-bao-giao-dich/papers.md) | [gap](topics/02-dinh-gia-du-bao-giao-dich/gaps.md) |
| 03 | [Tín dụng, gian lận và chống rửa tiền](topics/03-tin-dung-gian-lan-aml/README.md) | [danh mục](topics/03-tin-dung-gian-lan-aml/papers.md) | [gap](topics/03-tin-dung-gian-lan-aml/gaps.md) |
| 04 | [Tài chính doanh nghiệp và ESG](topics/04-tai-chinh-doanh-nghiep-esg/README.md) | [danh mục](topics/04-tai-chinh-doanh-nghiep-esg/papers.md) | [gap](topics/04-tai-chinh-doanh-nghiep-esg/gaps.md) |
| 05 | [Ngân hàng, fintech và crypto](topics/05-ngan-hang-fintech-crypto/README.md) | [danh mục](topics/05-ngan-hang-fintech-crypto/papers.md) | [gap](topics/05-ngan-hang-fintech-crypto/gaps.md) |
| 06 | [Việt Nam, hành vi và hộ gia đình](topics/06-viet-nam-hanh-vi-ho-gia-dinh/README.md) | [danh mục](topics/06-viet-nam-hanh-vi-ho-gia-dinh/papers.md) | [gap](topics/06-viet-nam-hanh-vi-ho-gia-dinh/gaps.md) |

Số lượng theo năm: [docs/thong-ke-paper.md](docs/thong-ke-paper.md). Quy ước: [docs/quy-uoc.md](docs/quy-uoc.md).

## Mức độ tin cậy

- **Metadata:** mọi DOI được đối chiếu với bản ghi của nhà xuất bản. Paper không có DOI được kiểm qua trang chính thức của hội nghị.
- **Nội dung:** phần lớn paper **mới đọc ở mức abstract**. Mỗi paper ghi rõ mức đọc. Hãy đọc toàn văn trước khi trích dẫn.
- **Gap:** "chưa thấy" chỉ đúng trong phạm vi các truy vấn đã ghi, không chứng minh là chưa ai làm.
- **Độ phủ:** đây là danh mục chọn lọc, không phải systematic review.
- Khảo sát được thực hiện với AI agent (Claude Code). Chưa có thực nghiệm nào được chạy.

## Thêm hoặc sửa paper

1. Sửa `papers.json` của chủ đề, theo [quy ước](docs/quy-uoc.md).
2. Kiểm DOI và quy tắc xuất bản: `python3 scripts/check_papers.py --online topics/<chủ-đề>`
3. Sinh lại bảng: `python3 scripts/build_tables.py`

Hai script chỉ dùng thư viện chuẩn của Python.
