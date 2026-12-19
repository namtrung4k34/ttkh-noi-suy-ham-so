# Sổ ghi chú cho Nhóm 20

Trên trang **Báo cáo**, bôi đen chữ rồi bấm một màu để đánh dấu ngay, hoặc **Ghi chú** để viết nội dung. Có thể chọn qua nhiều đoạn, công thức luôn được lấy trọn. Bấm vào chỗ đã tô để đọc, đổi màu, sửa hoặc xóa tại chỗ. Dùng dấu + ở lề để gắn với cả đoạn, tiêu đề, công thức, bảng hoặc hình. Chọn loại và lưu. Có thể để trống nội dung ghi chú riêng nếu chỉ cần đánh dấu. Công thức viết giữa hai dấu $.

Phím tắt khi đang chọn chữ: `1` Quan trọng, `2` Chưa hiểu, `3` Vấn đáp, `4` Cá nhân, `N` viết ghi chú. Khi soạn, `Ctrl+Enter` để lưu. `Esc` đóng lần lượt khung đang mở. Ghi chú trên thiết bị xóa nhầm có thể bấm **Hoàn tác** trong 7 giây.

Mở **Ghi chú** ở góc dưới để lọc theo màu, xếp theo thứ tự bài hoặc mới nhất, tìm, sửa, đánh dấu đã xong hoặc bấm tên mục để đọc lại. Khi không có liên kết tới mục cụ thể, nút **Đọc tiếp** xuất hiện sau khi đã cuộn trong bài. Mỗi vị trí lưu tối đa 1.500 ký tự trích dẫn. Nếu đoạn thay đổi, ứng dụng tìm lại trong cùng mục và báo khi không định vị được. Trình duyệt thiếu CSS Highlights vẫn có số ở lề.

## Khi chưa kết nối

Ghi chú riêng nằm trong IndexedDB của trình duyệt, bản nháp trên thiết bị nằm trong localStorage. Người dùng chung hồ sơ trình duyệt có thể xem chúng. Dữ liệu có thể mất khi xóa dữ liệu web hoặc kết thúc phiên riêng tư. Dùng **Sao lưu ghi chú riêng** để xuất JSON hoặc Markdown. Nhập JSON tạo bản sao, có thể tạo trùng. Tệp xuất chứa văn bản rõ. Không tải tệp cá nhân lên GitHub.

## Bật thảo luận khi đã có Supabase

1. Dùng một dự án riêng cho nhóm. Trong SQL Editor chạy toàn bộ [schema.sql](schema.sql) một lần. Tệp tạo bảng mới, phân quyền và bật RLS. Không chạy trên cơ sở dữ liệu đang có các bảng cùng tên.
2. Trong Authentication, tắt đăng ký tự do. Tạo tài khoản email và mật khẩu cho mỗi thành viên qua kênh riêng. Ghi nhận UUID của từng người. Trong SQL Editor, thêm từng UUID cùng tên hiển thị bằng câu lệnh bên dưới, thay các giá trị mẫu.

   ```sql
   insert into public.study_members (id, name)
   values ('00000000-0000-0000-0000-000000000001', 'Tên thành viên');
   ```

3. Điền Project URL dạng `https://<project-ref>.supabase.co` (không có dấu / cuối) và **publishable key** vào [notes-config.js](../docs/assets/notes-config.js) rồi triển khai lại GitHub Pages. Không đặt secret key, service_role, mật khẩu hoặc danh sách email vào repo.
4. Kiểm tra bằng hai tài khoản. A tạo một ghi chú riêng và một câu hỏi được chia sẻ. B chỉ thấy câu hỏi, trả lời được nhưng không sửa được nội dung của A. Thử thêm một tài khoản ngoài danh sách để xác nhận không đọc được. Xóa dòng thành viên trong study_members để thu hồi quyền nhóm.

Khi đã kết nối, mở **Riêng trên thiết bị này** để đăng nhập. Sổ tài khoản tách biệt với sổ thiết bị. Muốn chuyển dữ liệu, xuất JSON trước khi đăng nhập rồi nhập lại khi đã đăng nhập. Chỉ ghi chú riêng được sao lưu. Khi nhập lên máy chủ, bản sao có ngày tạo mới và trạng thái chưa xong.

Chọn **Chia sẻ với nhóm** khi tạo mới hoặc **Chia sẻ bản sao** cho một ghi chú riêng trên tài khoản. Trả lời hiển thị với cả nhóm. Tác giả xóa câu hỏi sẽ xóa luôn các trả lời liên quan. Máy chủ kiểm tra quyền đọc và sửa, quản trị viên cơ sở dữ liệu có thể truy cập dữ liệu. Không có mã hóa đầu cuối.

Trang cập nhật sau mỗi 20 giây khi đang mở và không soạn ghi chú. Phiên đăng nhập chỉ giữ trong bộ nhớ của trang, cần đăng nhập lại sau khi tải lại hoặc hết hạn. Khi soạn trên tài khoản hãy bấm Lưu trước khi đóng trang. Không tự lưu bản nháp tài khoản vào thiết bị dùng chung.

## Bảo trì

Khung giao diện ở [tools/notes.html](../tools/notes.html), mã chạy và kiểu trình bày ở docs/assets/notes.js và notes.css. Dựng lại theo [hướng dẫn website](../tools/README.md). Tệp cấu hình không bị ghi đè khi dựng lại. KaTeX được phục vụ cùng trang để hiển thị công thức, không tải ghi chú sang dịch vụ bên ngoài.

## Kiểm tra cục bộ

Chạy từ thư mục gốc repo với Node.js, playwright-core, Chromium và @electric-sql/pglite. Đặt biến CHROMIUM trỏ tới trình duyệt. Các lệnh dùng dữ liệu giả và không yêu cầu tài khoản thật.

- `node notes/tests/test.cjs` kiểm tra ghi chú trên hai kích thước màn hình, bản nháp và sao lưu.
- `node notes/tests/marks.cjs` kiểm tra đánh dấu nhanh, chọn qua nhiều đoạn, khung đọc tại chỗ, hoàn tác và thứ tự.
- `node notes/tests/team.cjs` mô phỏng API để kiểm tra hai thành viên chia sẻ và trả lời.
- `node notes/tests/permissions.cjs` chạy schema trên PostgreSQL cục bộ, kiểm tra hai thành viên và một người ngoài nhóm.
