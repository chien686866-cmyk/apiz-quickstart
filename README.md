# APIZ • Gọi API AI bằng Python và JavaScript

Gửi câu hỏi “Giải thích HTTP 429 trong một câu” tới [GPT 6 Luna](https://apiz.vn/bai-viet/model/gpt-6-luna/) qua [APIZ](https://apiz.vn/), rồi đọc số token từ phản hồi. Hai ví dụ dùng thư viện có sẵn trong Python 3.9+ và Node.js 20+.

## Chạy thử một lượt

[Tạo khóa APIZ](https://api.apiz.vn/docs/tao-api-key/) có quyền dùng mô hình đã chọn. Kiểm tra [giá theo VNĐ](https://api.apiz.vn/pricing) trước khi chạy. Mỗi lần chạy một tệp sẽ gửi một yêu cầu có thể phát sinh phí.

Mở Bash trên macOS hoặc Linux. Nhập khóa khi được hỏi, ký tự sẽ được ẩn.

~~~bash
git clone https://github.com/chien686866-cmyk/apiz-quickstart.git
cd apiz-quickstart
read -rs -p "APIZ API key: " APIZ_API_KEY
echo
export APIZ_API_KEY
~~~

Chọn một trong hai cách sau.

| Môi trường | Mã nguồn | Lệnh |
| --- | --- | --- |
| Python | [chat.py](chat.py) | `python3 chat.py` |
| JavaScript trên máy chủ | [chat.mjs](chat.mjs) | `node chat.mjs` |

Dòng đầu in câu trả lời. Dòng thứ hai in trường `usage` nếu API trả về. Để đổi mô hình, đặt `APIZ_MODEL` bằng mã lấy từ [danh mục mô hình](https://apiz.vn/bai-viet/model/) rồi chạy lại. Ví dụ với khóa được phép dùng GPT 6 Sol:

~~~bash
APIZ_MODEL=gpt-6-sol python3 chat.py
~~~

## Claude Code

Trong cùng cửa sổ Bash, dùng khóa có quyền truy cập Claude. Lệnh sau chỉ đặt cấu hình cho phiên Claude Code này.

~~~bash
ANTHROPIC_BASE_URL=https://api.apiz.vn ANTHROPIC_AUTH_TOKEN="$APIZ_API_KEY" claude
~~~

Xem [hướng dẫn Claude Code](https://api.apiz.vn/docs/claude-code/) nếu cần cài đặt.

## Codex CLI

Sao lưu `~/.codex/config.toml`. Thêm khối dưới đây một lần ở cuối tệp, hoặc cập nhật khối cùng tên nếu đã có.

~~~toml
[model_providers.apiz]
name = "APIZ"
base_url = "https://api.apiz.vn/v1"
env_key = "APIZ_API_KEY"
wire_api = "responses"
~~~

Chọn APIZ cho một phiên bằng lệnh sau nếu khóa hỗ trợ GPT 6.2 Sol.

~~~bash
codex -c 'model_provider="apiz"' -m gpt-6.2-sol
~~~

## Khi gặp lỗi

- **401** — Kiểm tra đã nhập khóa trong đúng cửa sổ terminal chưa.
- **403** — Kiểm tra quyền của khóa với mô hình đang gọi.
- **404** — Kiểm tra đường dẫn. Claude Code dùng địa chỉ gốc, Codex dùng địa chỉ kết thúc bằng `/v1`.
- **429** — Giảm số lượt gọi đồng thời. Nếu có `Retry-After`, hãy đợi theo hướng dẫn trước khi thử lại.

Chạy `unset APIZ_API_KEY` sau khi dùng. Giữ khóa ở máy chủ, tránh đưa vào trình duyệt, ảnh chụp hoặc GitHub Issues.

[Tài liệu API](https://api.apiz.vn/docs/api/) · [Tra mã lỗi](https://api.apiz.vn/docs/errors/) · [Cấu hình công cụ lập trình](https://api.apiz.vn/huong-dan)
