#!/usr/bin/env python3
"""
Tool chụp màn hình tự động với khả năng scroll
Hỗ trợ chụp toàn bộ trang web dài và ghép ảnh lại
"""

import os
import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from PIL import Image
import io


class FullPageScreenshot:
    def __init__(self, headless=True, window_width=1920, window_height=1080):
        """
        Khởi tạo tool chụp màn hình

        Args:
            headless: Chạy browser ẩn (True) hoặc hiển thị (False)
            window_width: Chiều rộng cửa sổ browser
            window_height: Chiều cao cửa sổ browser
        """
        self.window_width = window_width
        self.window_height = window_height
        self.driver = self._setup_driver(headless)

    def _setup_driver(self, headless):
        """Cấu hình Chrome driver"""
        chrome_options = Options()

        if headless:
            chrome_options.add_argument('--headless=new')

        chrome_options.add_argument(f'--window-size={self.window_width},{self.window_height}')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--hide-scrollbars')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')

        # Thêm các options để tránh bị phát hiện
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)

        try:
            print("Đang khởi động Chrome browser...")
            # Tự động tải ChromeDriver phù hợp
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=chrome_options)

            # Set timeouts
            driver.set_page_load_timeout(60)  # 60 giây cho page load
            driver.implicitly_wait(10)  # 10 giây cho implicit wait

            print("✓ Chrome browser đã sẵn sàng")
            return driver

        except Exception as e:
            print(f"✗ Lỗi khởi động Chrome: {e}")
            print("\nGợi ý khắc phục:")
            print("1. Kiểm tra đã cài Google Chrome chưa")
            print("2. Thử chạy lại lệnh")
            print("3. Kiểm tra kết nối mạng")
            raise

    def capture_full_page(self, url, output_path=None, scroll_pause_time=0.5):
        """
        Chụp toàn bộ trang web bằng cách scroll và ghép ảnh

        Args:
            url: URL của trang web cần chụp
            output_path: Đường dẫn lưu ảnh (mặc định: screenshots/screenshot_timestamp.png)
            scroll_pause_time: Thời gian chờ sau mỗi lần scroll (giây)

        Returns:
            Đường dẫn file ảnh đã lưu
        """
        print(f"Đang truy cập: {url}")

        try:
            self.driver.get(url)
        except Exception as e:
            print(f"⚠ Cảnh báo khi tải trang: {e}")
            print("Đang thử tiếp tục với stop page load...")
            # Thử stop page load và tiếp tục
            try:
                self.driver.execute_script("window.stop();")
            except:
                pass

        # Chờ trang tải xong
        time.sleep(2)

        # Lấy kích thước trang
        total_height = self.driver.execute_script("return document.body.scrollHeight")
        viewport_height = self.driver.execute_script("return window.innerHeight")

        print(f"Chiều cao trang: {total_height}px")
        print(f"Chiều cao viewport: {viewport_height}px")

        # Tính số lần cần scroll
        num_scrolls = (total_height // viewport_height) + 1
        print(f"Số lần chụp cần thiết: {num_scrolls}")

        screenshots = []
        scroll_position = 0

        # Chụp từng phần
        for i in range(num_scrolls):
            print(f"Đang chụp phần {i + 1}/{num_scrolls}...")

            # Scroll đến vị trí
            self.driver.execute_script(f"window.scrollTo(0, {scroll_position});")
            time.sleep(scroll_pause_time)

            # Chụp màn hình
            screenshot = self.driver.get_screenshot_as_png()
            screenshots.append(Image.open(io.BytesIO(screenshot)))

            # Cập nhật vị trí scroll
            scroll_position += viewport_height

            # Kiểm tra đã đến cuối trang chưa
            current_scroll = self.driver.execute_script("return window.pageYOffset + window.innerHeight")
            if current_scroll >= total_height:
                break

        print("Đang ghép ảnh...")
        # Ghép các ảnh lại
        final_image = self._stitch_screenshots(screenshots, total_height)

        # Tạo đường dẫn output
        if output_path is None:
            os.makedirs('screenshots', exist_ok=True)
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_path = f'screenshots/screenshot_{timestamp}.png'
        else:
            # Tạo thư mục cho output_path nếu chưa tồn tại
            output_dir = os.path.dirname(output_path)
            if output_dir and not os.path.exists(output_dir):
                os.makedirs(output_dir, exist_ok=True)

        # Lưu ảnh
        final_image.save(output_path, 'PNG')
        print(f"✓ Đã lưu ảnh tại: {output_path}")

        return output_path

    def _stitch_screenshots(self, screenshots, total_height):
        """
        Ghép các ảnh chụp màn hình lại với nhau

        Args:
            screenshots: List các ảnh PIL Image
            total_height: Tổng chiều cao của trang

        Returns:
            PIL Image đã được ghép
        """
        if not screenshots:
            raise ValueError("Không có ảnh để ghép")

        # Lấy chiều rộng từ ảnh đầu tiên
        width = screenshots[0].width
        viewport_height = screenshots[0].height

        # Tạo ảnh mới với kích thước đầy đủ
        final_image = Image.new('RGB', (width, total_height))

        # Dán từng ảnh vào vị trí tương ứng
        y_offset = 0
        for i, screenshot in enumerate(screenshots):
            # Tính chiều cao cần dán
            if i == len(screenshots) - 1:
                # Ảnh cuối cùng có thể nhỏ hơn
                remaining_height = total_height - y_offset
                if remaining_height > 0 and remaining_height < screenshot.height:
                    # Crop ảnh cuối nếu bị thừa
                    screenshot = screenshot.crop((0, 0, width, remaining_height))
                elif remaining_height <= 0:
                    # Nếu không còn không gian, bỏ qua ảnh này
                    break

            final_image.paste(screenshot, (0, y_offset))
            y_offset += screenshot.height

        return final_image

    def capture_with_full_scroll(self, url, output_path=None, scroll_pause_time=0.5):
        """
        Phương thức thay thế: Scroll toàn bộ trang trước khi chụp
        Phù hợp với các trang có lazy loading

        Args:
            url: URL của trang web cần chụp
            output_path: Đường dẫn lưu ảnh
            scroll_pause_time: Thời gian chờ sau mỗi lần scroll

        Returns:
            Đường dẫn file ảnh đã lưu
        """
        print(f"Đang truy cập: {url}")
        self.driver.get(url)
        time.sleep(2)

        # Scroll từ từ để load toàn bộ nội dung
        print("Đang scroll để load nội dung...")
        last_height = self.driver.execute_script("return document.body.scrollHeight")

        while True:
            # Scroll xuống cuối
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(scroll_pause_time)

            # Tính chiều cao mới
            new_height = self.driver.execute_script("return document.body.scrollHeight")

            if new_height == last_height:
                break

            last_height = new_height

        # Scroll về đầu trang
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(0.5)

        # Chụp toàn bộ trang
        print("Đang chụp toàn bộ trang...")
        return self.capture_full_page(self.driver.current_url, output_path, scroll_pause_time)

    def close(self):
        """Đóng browser"""
        if self.driver:
            self.driver.quit()
            print("Đã đóng browser")

    def __enter__(self):
        """Context manager entry"""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.close()


def main():
    """Ví dụ sử dụng"""
    # Sử dụng với context manager (tự động đóng browser)
    with FullPageScreenshot(headless=True) as screenshot_tool:
        # Ví dụ 1: Chụp trang web thông thường
        url = "https://devnews.togogo.vn"  # Trang đơn giản để test
        screenshot_tool.capture_full_page(
            url=url,
            output_path="screenshots/example.png",
            scroll_pause_time=0.5
        )

        # Ví dụ 2: Chụp trang có lazy loading
        # url_lazy = "https://www.example.com/long-page"
        # screenshot_tool.capture_with_full_scroll(
        #     url=url_lazy,
        #     output_path="screenshots/lazy_load.png",
        #     scroll_pause_time=1.0
        # )


if __name__ == "__main__":
    main()
