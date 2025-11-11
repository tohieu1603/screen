#!/usr/bin/env python3
"""
Tool chụp màn hình Semrush sau khi đăng nhập
Thông tin login: https://anotepad.com/notes/wmc5iiqp
"""

from screenshot_with_login import ScreenshotWithLogin
import time

# ========== THÔNG TIN TỪ NOTEPAD ==========
LOGIN_URL = "https://noxtools.com/secure/page/semrush"
USERNAME = "Semrush8@centrix.software"
PASSWORD = "HYesvp6jhfYb"

# Trang cần chụp sau khi login (có thể thay đổi)
TARGET_URL = "https://www.semrush.com/dashboard/"  # hoặc trang nào bạn muốn chụp

# ==========================================


def chup_semrush_tu_dong():
    """
    Tự động đăng nhập Semrush và chụp màn hình
    """
    print("=" * 60)
    print("CHỤP MÀN HÌNH SEMRUSH - TỰ ĐỘNG ĐĂNG NHẬP")
    print("=" * 60)
    print(f"Login URL: {LOGIN_URL}")
    print(f"Username: {USERNAME}")
    print("=" * 60)

    with ScreenshotWithLogin(headless=False) as tool:
        try:
            # Mở trang login
            print("\nĐang truy cập trang đăng nhập...")
            tool.driver.get(LOGIN_URL)
            time.sleep(3)

            # Tìm và điền thông tin - cần xem cấu trúc HTML của trang
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC

            print("Đang tìm form đăng nhập...")

            # Thử các selector phổ biến cho email/username
            email_selectors = [
                "input[name='email']",
                "input[type='email']",
                "input[name='username']",
                "#email",
                "#username",
                ".email-input",
                "input[placeholder*='email' i]",
                "input[placeholder*='Email' i]"
            ]

            password_selectors = [
                "input[name='password']",
                "input[type='password']",
                "#password",
                ".password-input"
            ]

            submit_selectors = [
                "button[type='submit']",
                "input[type='submit']",
                "button.submit",
                "button.login",
                ".submit-button",
                ".login-button"
            ]

            # Tìm và điền email
            email_field = None
            for selector in email_selectors:
                try:
                    email_field = WebDriverWait(tool.driver, 5).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                    )
                    print(f"✓ Tìm thấy ô email với selector: {selector}")
                    break
                except:
                    continue

            if not email_field:
                print("⚠ Không tìm thấy ô email tự động!")
                print("Chuyển sang chế độ thủ công...")
                return chup_semrush_thu_cong()

            # Điền email
            print("Đang điền email...")
            email_field.clear()
            email_field.send_keys(USERNAME)
            time.sleep(1)

            # Tìm và điền password
            password_field = None
            for selector in password_selectors:
                try:
                    password_field = tool.driver.find_element(By.CSS_SELECTOR, selector)
                    print(f"✓ Tìm thấy ô password với selector: {selector}")
                    break
                except:
                    continue

            if not password_field:
                print("⚠ Không tìm thấy ô password!")
                return chup_semrush_thu_cong()

            # Điền password
            print("Đang điền password...")
            password_field.clear()
            password_field.send_keys(PASSWORD)
            time.sleep(1)

            # Tìm và click nút submit
            submit_button = None
            for selector in submit_selectors:
                try:
                    submit_button = tool.driver.find_element(By.CSS_SELECTOR, selector)
                    print(f"✓ Tìm thấy nút login với selector: {selector}")
                    break
                except:
                    continue

            if submit_button:
                print("Đang nhấn nút đăng nhập...")
                submit_button.click()
            else:
                print("⚠ Không tìm thấy nút submit, thử nhấn Enter...")
                from selenium.webdriver.common.keys import Keys
                password_field.send_keys(Keys.RETURN)

            # Chờ sau khi login
            print("Chờ đăng nhập hoàn tất...")
            time.sleep(5)

            print("\n✓ Đăng nhập thành công!")

            # Chụp trang dashboard
            print("\n" + "=" * 60)
            print("BẮT ĐẦU CHỤP MÀN HÌNH")
            print("=" * 60)

            return tool.capture_full_page(
                url=TARGET_URL,
                scroll_pause_time=1.0
            )

        except Exception as e:
            print(f"\n✗ Lỗi: {e}")
            print("Chuyển sang chế độ đăng nhập thủ công...")
            return chup_semrush_thu_cong()


def chup_semrush_thu_cong():
    """
    Mở browser, để bạn tự đăng nhập Semrush
    """
    print("\n" + "=" * 60)
    print("CHỤP SEMRUSH - ĐĂNG NHẬP THỦ CÔNG")
    print("=" * 60)
    print(f"\nThông tin đăng nhập:")
    print(f"URL: {LOGIN_URL}")
    print(f"Email: {USERNAME}")
    print(f"Password: {PASSWORD}")
    print("\nBrowser sẽ mở, bạn có 90 giây để đăng nhập!")
    print("Sau khi đăng nhập xong, đợi tool tự chụp...")
    print("=" * 60)

    with ScreenshotWithLogin(headless=False) as tool:
        # Mở trang login
        try:
            tool.driver.get(LOGIN_URL)
        except:
            tool.driver.execute_script("window.stop();")

        # In thông tin để user copy
        print(f"\n📋 Copy thông tin này để đăng nhập:")
        print(f"Email: {USERNAME}")
        print(f"Password: {PASSWORD}")

        # Đợi 90 giây
        print("\n⏳ Đang đếm ngược...")
        for i in range(90, 0, -10):
            print(f"   Còn {i} giây để đăng nhập...")
            time.sleep(10)

        print("\n✓ Hết thời gian chờ, bắt đầu chụp!\n")

        # Chụp trang hiện tại (wherever user is)
        current_url = tool.driver.current_url
        print(f"Đang chụp trang: {current_url}")

        return tool.capture_full_page(
            url=current_url,
            scroll_pause_time=1.0,
            output_path="screenshots/semrush.png"
        )


if __name__ == "__main__":
    print("\n" + "=" * 70)
    print(" " * 15 + "TOOL CHỤP MÀN HÌNH SEMRUSH")
    print("=" * 70)
    print("\nChọn chế độ:")
    print("1. Tự động đăng nhập (thử tự động điền form)")
    print("2. Thủ công (MỞ BROWSER, BẠN TỰ ĐĂNG NHẬP) ← KHUYÊN DÙNG")
    print("\n" + "=" * 70)

    # ===== CHỌN CÁCH CHẠY =====

    # Cách 1: Thử tự động trước, nếu lỗi sẽ chuyển sang thủ công
    chup_semrush_tu_dong()

    # Cách 2: Chỉ dùng thủ công (chắc chắn hơn)
    # chup_semrush_thu_cong()

    # ==========================
