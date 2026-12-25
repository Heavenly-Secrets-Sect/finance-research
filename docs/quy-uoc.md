# Quy ước và định dạng dữ liệu

Phạm vi: công trình **xuất bản hoặc công bố từ 01/2023 đến 12/2026**. Paper trước 2023 chỉ được nhắc trong phần bối cảnh, không đưa vào `papers.json`.

**Chỉ nhận paper đã xuất bản** ở tạp chí hoặc kỷ yếu hội nghị có bình duyệt (kể cả bản online first / đã được nhận và có trang chính thức). Preprint (arXiv, SSRN) và working paper (NBER, BIS, IMF...) không đưa vào `papers.json`. Chúng chỉ được nhắc trong `gaps.md`, ghi rõ "(preprint)" hoặc "(working paper)", khi là phản chứng hoặc công trình gần nhất. Paper workshop phải ghi "Workshop" trong `venue`.

Mỗi thư mục `topics/<NN-chu-de>/` có:

| File | Nội dung | Người/Công cụ viết |
|---|---|---|
| `README.md` | Tổng quan chủ đề: bối cảnh, các dòng nghiên cứu, kết quả đồng thuận và mâu thuẫn, dataset, xu hướng theo năm | viết tay |
| `papers.json` | Danh mục paper, nguồn dữ liệu gốc | viết tay |
| `gaps.md` | Khoảng trống chưa được nghiên cứu hoặc chưa được thực nghiệm | viết tay |
| `papers.md` | Bảng paper để đọc | sinh từ `papers.json`, không sửa tay |

## `papers.json`

Mảng JSON, mỗi phần tử:

```json
{
  "key": "gu-2020-empirical",
  "title": "Tên gốc đầy đủ, đúng như bản ghi",
  "authors": "Họ tác giả đầu et al.",
  "year": 2024,
  "venue": "Journal of Finance",
  "type": "journal | conference",
  "doi": "DOI của bản xuất bản, không dùng DOI arXiv/SSRN/NBER (null nếu venue không cấp DOI)",
  "arxiv": "2401.01234 (hoặc null)",
  "url": "trang chính thức của bản xuất bản (nhà xuất bản, ACL Anthology, PMLR, OpenReview có quyết định Accept...)",
  "subtopic": "nhóm nhỏ trong chủ đề",
  "method": "phương pháp, một câu",
  "data": "dữ liệu, thị trường, giai đoạn; 'không rõ' nếu chưa xác nhận được",
  "finding": "kết quả chính, một đến hai câu",
  "limitation": "hạn chế liên quan tới gap",
  "read_level": "abstract | full-text"
}
```

`year` là năm xuất bản chính thức (online hoặc theo số). `arxiv` chỉ để tiện đọc bản mở. `read_level` ghi thật: chỉ đọc abstract thì ghi `abstract`.

## `gaps.md`

Mỗi gap có mã `G<chủ đề>.<số>` (ví dụ `G3.2`) và các mục:

- **Khoảng trống**: điều chưa có, viết đủ hẹp để kiểm chứng được.
- **Loại**: `chưa nghiên cứu` / `chưa thực nghiệm` (có đề xuất hoặc lý thuyết, thiếu kiểm chứng) / `kết quả mâu thuẫn`.
- **Bằng chứng**: các `key` paper cho thấy gap, và truy vấn đã dùng để tìm phản chứng, kèm ngày tra.
- **Công trình gần nhất**: paper đã làm sát nhất và phần còn thiếu.
- **Thực nghiệm đề xuất**: câu hỏi, dữ liệu (có truy cập công khai không), baseline, metric, tiêu chí bác bỏ giả thuyết.
- **Khả thi** (dữ liệu, tính toán) và **Độ tin cậy của gap**: cao / trung bình / thấp, kèm lý do.

"Chưa tìm thấy" chỉ có nghĩa là chưa thấy trong phạm vi đã tra, không phải bằng chứng là chưa ai làm.
