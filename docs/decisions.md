# Nhật ký quyết định

## D1. Đơn vị truy xuất là điều luật
- **Bối cảnh:** Corpus có 61.425 điều thuộc 3.271 văn bản, mỗi điều có một `doc_id` riêng dạng `<số hiệu văn bản>#<số điều>`.
- **Quyết định:** Lập chỉ mục và trả kết quả theo điều luật (`doc_id`).
- **Lý do / số liệu:** Nhãn đáp án (qrels) gắn theo `doc_id`, nên kết quả so khớp được trực tiếp với nhãn. Đã kiểm tra: mọi `doc_id` trong nhãn train và test đều có trong corpus. Chưa so sánh với đơn vị truy xuất khác.

## D2. Retrieval chạy cục bộ, LLM gọi qua API
- **Bối cảnh:** Máy đang dùng có GPU 4 GB.
- **Quyết định:** Phần truy xuất chạy trên máy cục bộ, phần LLM gọi qua API.
- **Lý do / số liệu:** GPU 4 GB hạn chế kích thước mô hình chạy được, nên dành cho retrieval và không chạy LLM tại chỗ. Chưa đo VRAM thực dùng, tốc độ truy xuất và chi phí API.

## D3. Dùng tập test có sẵn, chỉ chạy test một lần ở cuối
- **Bối cảnh:** Bộ dữ liệu đã chia sẵn 2.556 câu train và 640 câu test.
- **Quyết định:** Dùng 2.556 câu train làm tập dev (`queries_dev.parquet`) để thử và chỉnh. Giữ 640 câu test (`queries_test.parquet`), chỉ chạy một lần ở cuối.
- **Lý do / số liệu:** Chỉnh mô hình theo kết quả test sẽ làm điểm test lạc quan hơn thực tế. Không có `qid` nào trùng giữa train và test. Có 188 điều luật là đáp án ở cả hai tập. Chưa kiểm tra câu hỏi trùng hoặc gần trùng về nội dung.

## D4. Nội dung tìm kiếm = title + text
- **Bối cảnh:** 357 điều (khoảng 0,58%) có `text` rỗng nhưng vẫn có `title`. Không điều nào trong số này là đáp án ở train hay test.
- **Quyết định:** Nội dung tìm kiếm (`content`) là `title` + xuống dòng + `text`.
- **Lý do / số liệu (giả thuyết, chưa kiểm chứng):** `title` mang thông tin về chủ đề của điều nên có thể giúp truy xuất, và giúp điều rỗng `text` vẫn có nội dung để lập chỉ mục. Chưa đo; Giai đoạn 2 sẽ đo.
- **Cần cập nhật:** Kết quả so sánh `text` với `title + text`.

## D5. Giả thuyết: cắt nhỏ điều dài (từ 512 từ)
- **Bối cảnh:** Độ dài `content` có trung vị 197 từ, phân vị 95% là 831 từ, lớn nhất 55.386 từ. Có 13,8% số điều (khoảng 8.486) từ 512 từ trở lên. Điều luật là đáp án dài trung bình 406,9 từ, toàn corpus là 301,2 từ.
- **Quyết định:** Cân nhắc chỉ cắt nhỏ các điều từ 512 từ trở lên, không cắt toàn bộ corpus. Khi đánh giá, quy kết quả từ chunk về `doc_id`.
- **Lý do / số liệu (giả thuyết, chưa kiểm chứng):** Cắt nhỏ có thể giúp embedding tập trung hơn vào từng nội dung. Giai đoạn 2 sẽ so sánh có và không cắt bằng Recall@k.
- **Cần cập nhật:** Recall@k của hai cách; độ dài tính theo token của mô hình được chọn.