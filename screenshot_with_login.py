#!/usr/bin/env python3
"""
Tool chụp màn hình cho các trang web yêu cầu đăng nhập
"""

import time
from screenshot_tool import FullPageScreenshot


class ScreenshotWithLogin(FullPageScreenshot):
    """Class mở rộng để xử lý các trang cần login"""

    def login_and_capture(self, login_url, target_url, username, password,
                          username_selector, password_selector, submit_selector,
                          output_path=None, wait_after_login=3):
        """
        Đăng nhập và chụp màn hình trang yêu cầu authentication

        Args:
            login_url: URL trang đăng nhập
            target_url: URL trang cần chụp (sau khi đã login)
            username: Tên đăng nhập
            password: Mật khẩu
            username_selector: CSS selector của ô username (vd: "#username", "input[name='email']")
            password_selector: CSS selector của ô password
            submit_selector: CSS selector của nút submit (vd: "button[type='submit']")
            output_path: Đường dẫn lưu ảnh
            wait_after_login: Thời gian chờ sau khi login (giây)

        Returns:
            Đường dẫn file ảnh đã lưu
        """
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC

        print("=" * 60)
        print("BƯỚC 1: ĐĂNG NHẬP")
        print("=" * 60)

        # Truy cập trang login
        print(f"Đang mở trang đăng nhập: {login_url}")
        try:
            self.driver.get(login_url)
        except Exception as e:
            print(f"⚠ Cảnh báo: {e}")
            self.driver.execute_script("window.stop();")

        time.sleep(2)

        try:
            # Chờ và điền username
            print(f"Đang điền username...")
            username_field = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, username_selector))
            )
            username_field.clear()
            username_field.send_keys(username)

            # Điền password
            print(f"Đang điền password...")
            password_field = self.driver.find_element(By.CSS_SELECTOR, password_selector)
            password_field.clear()
            password_field.send_keys(password)

            # Click nút submit
            print(f"Đang nhấn nút đăng nhập...")
            submit_button = self.driver.find_element(By.CSS_SELECTOR, submit_selector)
            submit_button.click()

            # Chờ sau khi login
            print(f"Chờ {wait_after_login} giây sau khi đăng nhập...")
            time.sleep(wait_after_login)

            print("✓ Đăng nhập thành công!")

        except Exception as e:
            print(f"✗ Lỗi khi đăng nhập: {e}")
            print("\nGợi ý:")
            print("1. Kiểm tra lại các CSS selector")
            print("2. Trang có thể có CAPTCHA hoặc 2FA")
            print("3. Thử dùng manual_login() để đăng nhập thủ công")
            raise

        print("\n" + "=" * 60)
        print("BƯỚC 2: CHỤP MÀN HÌNH")
        print("=" * 60)

        # Chụp trang đích
        return self.capture_full_page(target_url, output_path)

    def manual_login(self, login_url, target_url, wait_time=30, output_path=None):
        """
        Mở browser cho user tự đăng nhập thủ công, sau đó chụp màn hình
        Phù hợp với các trang có CAPTCHA, 2FA, hoặc login phức tạp

        Args:
            login_url: URL trang đăng nhập
            target_url: URL trang cần chụp
            wait_time: Thời gian chờ để user login thủ công (giây)
            output_path: Đường dẫn lưu ảnh

        Returns:
            Đường dẫn file ảnh đã lưu
        """
        print("=" * 60)
        print("ĐĂNG NHẬP THỦ CÔNG")
        print("=" * 60)
        print(f"Browser sẽ mở trang: {login_url}")
        print(f"Bạn có {wait_time} giây để đăng nhập thủ công")
        print("Sau khi đăng nhập xong, chờ tool tự động chụp...")
        print("=" * 60)

        # Mở trang login
        try:
            self.driver.get(login_url)
        except Exception as e:
            print(f"⚠ Cảnh báo: {e}")
            self.driver.execute_script("window.stop();")

        # Đợi user login
        print(f"\n⏳ Đang chờ {wait_time} giây...")
        for i in range(wait_time, 0, -5):
            print(f"   Còn {i} giây...")
            time.sleep(5)

        print("\n✓ Hết thời gian chờ, bắt đầu chụp!")

        # Chụp trang đích
        return self.capture_full_page(target_url, output_path)

    def use_cookies(self, url, cookies, output_path=None):
        """
        Sử dụng cookies có sẵn để bypass login

        Args:
            url: URL trang cần chụp
            cookies: List cookies dạng [{'name': 'session', 'value': 'xxx', 'domain': '.example.com'}, ...]
            output_path: Đường dẫn lưu ảnh

        Returns:
            Đường dẫn file ảnh đã lưu
        """
        print("=" * 60)
        print("SỬ DỤNG COOKIES ĐÃ CÓ")
        print("=" * 60)

        # Truy cập trang trước để set cookies
        from urllib.parse import urlparse
        domain = urlparse(url).netloc
        print(f"Đang truy cập {domain} để set cookies...")

        try:
            self.driver.get(f"https://{domain}")
        except:
            self.driver.execute_script("window.stop();")

        time.sleep(1)

        # Add cookies
        print(f"Đang thêm {len(cookies)} cookies...")
        for cookie in cookies:
            try:
                self.driver.add_cookie(cookie)
            except Exception as e:
                print(f"⚠ Không thể thêm cookie {cookie.get('name')}: {e}")

        print("✓ Đã thêm cookies!")

        # Chụp trang đích
        return self.capture_full_page(url, output_path)


def example_auto_login():
    """Ví dụ: Tự động đăng nhập"""
    with ScreenshotWithLogin(headless=False) as tool:
        tool.login_and_capture(
            login_url="https://example.com/login",
            target_url="https://example.com/dashboard",
            username="your_username",
            password="your_password",
            username_selector="input[name='username']",  # CSS selector của ô username
            password_selector="input[name='password']",  # CSS selector của ô password
            submit_selector="button[type='submit']",     # CSS selector của nút login
            output_path="screenshots/dashboard.png",
            wait_after_login=5
        )


def example_manual_login():
    """Ví dụ: Đăng nhập thủ công (cho trang có CAPTCHA, 2FA)"""
    with ScreenshotWithLogin(headless=False) as tool:
        tool.manual_login(
            login_url="https://example.com/login",
            target_url="https://example.com/dashboard",
            wait_time=60,  # 60 giây để bạn đăng nhập thủ công
            output_path="screenshots/dashboard.png"
        )


def example_with_cookies():
    """Ví dụ: Sử dụng cookies có sẵn"""
    cookies = [
        {
            'name': 'session_id',
            'value': 'your_session_value_here',
            'domain': '.example.com'
        },
        # Thêm cookies khác nếu cần
    ]

    with ScreenshotWithLogin(headless=True) as tool:
        tool.use_cookies(
            url="https://example.com/dashboard",
            cookies=cookies,
            output_path="screenshots/dashboard.png"
        )


if __name__ == "__main__":
    print("Chọn phương thức:")
    print("1. Tự động đăng nhập (cần biết CSS selector)")
    print("2. Đăng nhập thủ công (mở browser cho bạn tự login)")
    print("3. Dùng cookies có sẵn")
    print("\nSửa code trong file này và chạy lại!")

    # Uncomment dòng nào bạn muốn chạy:
    # example_auto_login()
    # example_manual_login()
    # example_with_cookies()
