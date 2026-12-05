# A01 — Bài thực hành

## Yêu cầu môi trường
- Python 3.x (đã test với Python 3.14)
- `pandas` — chỉ cần cho Bài 1 (`bai1_data_cleaning.ipynb`). Bài 2 và Bài 3 chỉ dùng thư viện chuẩn (`json`, `sys`, `unittest`), không cần cài thêm gì.

## Cấu trúc file

| File | Mô tả |
|---|---|
| `bai1_data_cleaning.ipynb` | Notebook xử lý Bài 1: đọc `orders.csv`, lọc theo luật, xuất 3 file kết quả, giải thích |
| `clean.csv` | Output Bài 1 — các đơn hàng hợp lệ |
| `excluded.csv` | Output Bài 1 — các đơn hàng bị loại kèm lý do |
| `summary.json` | Output Bài 1 — số liệu tổng hợp |
| `starter.py` | Bài 2 — chương trình tính thanh toán, phiên bản v1 |
| `test_v1.py` | Bộ test tự động cho v1 |
| `starter_v2.py` | Bài 3 — phiên bản v2, thêm trường `eligible` |
| `test_v2.py` | Bộ test tự động cho v2, gồm cả regression test so với v1 |

## Bài 1 — Làm sạch dữ liệu

Mở `bai1_data_cleaning.ipynb` bằng Jupyter/VS Code, chạy lần lượt từng cell theo thứ tự (Run All hoặc chạy tuần tự). Notebook sẽ tự sinh ra `clean.csv`, `excluded.csv`, `summary.json` trong cùng thư mục, kèm phần giải thích (sai sót trong `report.txt`, khách hàng doanh thu cao nhất, giới hạn dữ liệu, cách đối chiếu) ở cell markdown cuối.

Luật lọc áp dụng theo đúng thứ tự ưu tiên khi 1 dòng vi phạm nhiều lỗi: `DUPLICATE > STATUS > MISSING_AMOUNT > NEGATIVE_AMOUNT > CURRENCY`.

## Bài 2 — Tính thanh toán (v1)

Chạy với file input:
```powershell
py starter.py sample_v1.json
```
Hoặc qua stdin:
```powershell
Get-Content sample_v1.json | py starter.py
```

Chạy test tự động:
```powershell
py -m unittest test_v1.py -v
```
Kết quả thực tế đã chạy: **14/14 test PASS**.

Output thực tế với `sample_v1.json`:
```json
[{"id": "S1", "automatic_discount": 0, "voucher_discount": 0, "shipping": 30000, "total": 30000}, {"id": "S2", "automatic_discount": 0, "voucher_discount": 0, "shipping": 30000, "total": 30001}, {"id": "S3", "automatic_discount": 0, "voucher_discount": 0, "shipping": 30000, "total": 449999}]
```

## Bài 3 — Thêm trường `eligible` (v2)

Chạy:
```powershell
py starter_v2.py sample_v2.json
```

Chạy test tự động:
```powershell
py -m unittest test_v2.py -v
```
Kết quả thực tế đã chạy: **13/13 test PASS**, bao gồm regression test xác nhận khi `eligible = subtotal`, kết quả v2 giống hệt v1.

Output thực tế với `sample_v2.json`:
```json
[{"id": "S1", "automatic_discount": 0, "voucher_discount": 0, "shipping": 30000, "total": 30000}, {"id": "S2", "automatic_discount": 0, "voucher_discount": 0, "shipping": 30000, "total": 30001}, {"id": "S3", "automatic_discount": 0, "voucher_discount": 0, "shipping": 30000, "total": 449999}]
```

Thay đổi so với v1: điều kiện và số tiền giảm giá tự động dùng `eligible` thay cho `subtotal`; free shipping và `total` vẫn dựa trên `subtotal` đầy đủ; `voucher_discount` vẫn luôn bằng 0.

## Giả định & giới hạn
- Dữ liệu JSON đầu vào luôn là một mảng các object hợp lệ về mặt cú pháp (không xử lý trường hợp JSON bị lỗi cú pháp hoàn toàn, hoặc top-level không phải mảng).
- Mỗi phần tử trong mảng luôn có trường `id`; chương trình không validate riêng việc `id` bị thiếu hoặc trùng lặp giữa các phần tử.
- Trường dư thừa trong input bị bỏ qua, không gây lỗi.
- Ở Bài 1, dữ liệu tiền tệ chỉ hỗ trợ VND và USD theo đúng đề; không xử lý thêm loại tiền tệ nào khác ngoài EUR (dùng để minh họa trường hợp bị loại).
- Chưa xử lý: giao diện người dùng, cơ sở dữ liệu, triển khai cloud — đúng theo phạm vi đề bài không yêu cầu.

## Cách sử dụng AI
Dùng Claude (Claude Code) hỗ trợ trong suốt quá trình làm bài:
- Giải thích đề bài và rà soát từng rule trước khi viết code.
- Viết khung code ban đầu cho cả 3 bài dựa trên rule đã thống nhất.
- Hỗ trợ đối chiếu kết quả Bài 1 bằng một script Python độc lập viết lại từ đầu (không dùng chung code với notebook), và rà soát tay từng dòng dữ liệu theo đúng thứ tự ưu tiên lỗi.
- Viết bộ test tự động (`test_v1.py`, `test_v2.py`) bao gồm các case biên và case hồi quy.

Toàn bộ code và kết quả đã được tự chạy và kiểm tra lại (không chỉ dựa vào AI nói "đúng"), chi tiết ở phần dưới.

## Cách đối chiếu kết quả
- **Bài 1**: viết một script Python độc lập bằng `csv` thuần (không dùng pandas, không tái sử dụng logic trong notebook) để tính lại từ đầu — kết quả khớp 100%: `valid: 20, excluded: 30`, breakdown lý do loại khớp, tổng doanh thu khớp `8,796,100 VND`. Ngoài ra kiểm tra `len(clean) + len(excluded) == 50` và `sum(revenue_by_customer.values()) == revenue_vnd`.
- **Bài 2 & 3**: bộ test tự động (`unittest`) cover các mốc biên (420,000/420,001; 929,999/930,000), các trường hợp giảm giá chưa/đã chạm trần, và toàn bộ dạng input không hợp lệ (bool, string, null, số thập phân, âm, vượt giới hạn). Bài 3 có thêm test hồi quy so sánh trực tiếp `starter_v2.solve()` với `starter.solve()` khi `eligible = subtotal`, đảm bảo không phá vỡ hành vi cũ.
