# Screenshot Tool - Công cụ chụp màn hình tự động

Tool Python để chụp toàn bộ trang web dài bằng cách tự động scroll và ghép ảnh.

## Tính năng

- Tự động scroll và chụp từng phần của trang web
- Ghép các ảnh lại thành 1 ảnh hoàn chỉnh
- Hỗ trợ cả trang web thông thường và trang có lazy loading
- Chạy headless (không hiển thị browser) hoặc có giao diện
- Tự động tải ChromeDriver phù hợp với phiên bản Chrome

## Cài đặt

### Yêu cầu

- Python 3.13
- Google Chrome hoặc Chromium đã cài đặt

### Cài đặt thư viện

```bash
pip install -r requirements.txt
```

## Cách sử dụng

### Sử dụng cơ bản

```python
from screenshot_tool import FullPageScreenshot

# Tạo instance và chụp
with FullPageScreenshot(headless=True) as tool:
    tool.capture_full_page(
        url="https://www.example.com",
        output_path="screenshots/my_screenshot.png"
    )
```

### Chạy file demo

```bash
python screenshot_tool.py
```

### Các tùy chọn nâng cao

```python
# Khởi tạo với các tham số tùy chỉnh
tool = FullPageScreenshot(
    headless=False,  # Hiển thị browser
    window_width=1920,  # Chiều rộng browser
    window_height=1080  # Chiều cao browser
)

# Chụp với thời gian chờ tùy chỉnh
tool.capture_full_page(
    url="https://example.com",
    output_path="output.png",
    scroll_pause_time=1.0  # Chờ 1 giây sau mỗi lần scroll
)

# Đóng browser khi xong
tool.close()
```

### Chụp trang có Lazy Loading

Với các trang web load nội dung khi scroll (như Facebook, Instagram), sử dụng phương thức `capture_with_full_scroll`:

```python
with FullPageScreenshot() as tool:
    tool.capture_with_full_scroll(
        url="https://example.com/long-page",
        scroll_pause_time=1.0  # Chờ lâu hơn để load nội dung
    )
```

## Ví dụ thực tế

### Ví dụ 1: Chụp nhiều trang

```python
from screenshot_tool import FullPageScreenshot

urls = [
    "https://github.com",
    "https://stackoverflow.com",
    "https://python.org"
]

with FullPageScreenshot(headless=True) as tool:
    for i, url in enumerate(urls):
        print(f"Đang chụp: {url}")
        tool.capture_full_page(
            url=url,
            output_path=f"screenshots/site_{i+1}.png"
        )
        print(f"Hoàn thành {i+1}/{len(urls)}\n")
```

### Ví dụ 2: Chụp với xử lý lỗi

```python
from screenshot_tool import FullPageScreenshot

def capture_safe(url, output_path):
    try:
        with FullPageScreenshot() as tool:
            result = tool.capture_full_page(url, output_path)
            print(f"✓ Thành công: {result}")
            return result
    except Exception as e:
        print(f"✗ Lỗi: {e}")
        return None

capture_safe("https://example.com", "output.png")
```

### Ví dụ 3: Tùy chỉnh kích thước

```python
from screenshot_tool import FullPageScreenshot

# Chụp với kích thước mobile
with FullPageScreenshot(window_width=375, window_height=812) as tool:
    tool.capture_full_page(
        url="https://example.com",
        output_path="mobile_view.png"
    )

# Chụp với kích thước desktop lớn
with FullPageScreenshot(window_width=2560, window_height=1440) as tool:
    tool.capture_full_page(
        url="https://example.com",
        output_path="desktop_view.png"
    )
```

## Cách hoạt động

1. **Khởi tạo**: Tạo Chrome browser với Selenium
2. **Truy cập**: Mở trang web cần chụp
3. **Tính toán**: Xác định tổng chiều cao trang và số lần scroll cần thiết
4. **Chụp từng phần**:
   - Scroll đến vị trí
   - Chụp màn hình phần hiện tại
   - Lặp lại cho đến hết trang
5. **Ghép ảnh**: Ghép tất cả ảnh thành 1 ảnh hoàn chỉnh
6. **Lưu file**: Lưu ảnh ở định dạng PNG

## Xử lý sự cố

### ChromeDriver không tìm thấy
Tool tự động tải ChromeDriver phù hợp. Nếu gặp lỗi, đảm bảo:
- Đã cài Google Chrome
- Có kết nối internet khi chạy lần đầu

### Ảnh bị thiếu nội dung
Tăng `scroll_pause_time` để cho trang đủ thời gian load:
```python
tool.capture_full_page(url, scroll_pause_time=2.0)
```

### Trang có lazy loading không chụp đầy đủ
Sử dụng `capture_with_full_scroll()` thay vì `capture_full_page()`.

### Lỗi memory với trang quá dài
Giảm kích thước viewport:
```python
tool = FullPageScreenshot(window_width=1280, window_height=720)
```

## Giới hạn

- Không hoạt động với các trang yêu cầu đăng nhập phức tạp
- Không render JavaScript chạy sau khi scroll (cần điều chỉnh `scroll_pause_time`)
- Trang quá dài (>50,000px) có thể gặp vấn đề về bộ nhớ

## License

MIT License - Tự do sử dụng và chỉnh sửa
