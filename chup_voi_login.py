#!/usr/bin/env python3
"""
File đơn giản để chụp trang web cần đăng nhập
"""

from screenshot_with_login import ScreenshotWithLogin

# ========== CẤU HÌNH ==========

# URL trang đăng nhập
LOGIN_URL = "https://example.com/login"

# URL trang cần chụp (sau khi đã login)
TARGET_URL = "https://example.com/dashboard"

# Thông tin đăng nhập (CHỈ dùng cho AUTO LOGIN)
USERNAME = "your_username"
PASSWORD = "your_password"

# CSS Selectors (CHỈ dùng cho AUTO LOGIN)
# Cách tìm: F12 trên browser > chọn element > copy selector
USERNAME_SELECTOR = "input[name='username']"  # hoặc "#username", ".username-field", etc.
PASSWORD_SELECTOR = "input[name='password']"  # hoặc "#password", etc.
SUBMIT_SELECTOR = "button[type='submit']"     # hoặc "#login-btn", etc.

# ==============================


def chup_tu_dong():
    """Tự động điền form và đăng nhập"""
    print("CHỤP VỚI TỰ ĐỘNG ĐĂNG NHẬP")
    print("Yêu cầu: Biết CSS selector của các trường login\n")

    with ScreenshotWithLogin(headless=False) as tool:
        tool.login_and_capture(
            login_url=LOGIN_URL,
            target_url=TARGET_URL,
            username=USERNAME,
            password=PASSWORD,
            username_selector=USERNAME_SELECTOR,
            password_selector=PASSWORD_SELECTOR,
            submit_selector=SUBMIT_SELECTOR,
            wait_after_login=5
        )


def chup_thu_cong():
    """Mở browser, bạn tự đăng nhập, tool sẽ tự chụp"""
    print("CHỤP VỚI ĐĂNG NHẬP THỦ CÔNG")
    print("Browser sẽ mở, bạn tự đăng nhập")
    print("Tool sẽ tự động chụp sau 60 giây\n")

    with ScreenshotWithLogin(headless=False) as tool:
        tool.manual_login(
            login_url=LOGIN_URL,
            target_url=TARGET_URL,
            wait_time=60,  # 60 giây để bạn login
            output_path="screenshots/logged_in.png"
        )


def tim_css_selector():
    """Hướng dẫn tìm CSS selector"""
    print("""
    ================================
    CÁCH TÌM CSS SELECTOR
    ================================

    1. Mở trang login trên Chrome/Firefox
    2. Nhấn F12 để mở DevTools
    3. Nhấn nút "Select element" (hoặc Ctrl+Shift+C)
    4. Click vào ô username/password
    5. Trong DevTools, chuột phải vào dòng HTML được chọn
    6. Chọn "Copy > Copy selector"
    7. Paste vào biến USERNAME_SELECTOR/PASSWORD_SELECTOR

    VÍ DỤ CÁC SELECTOR PHỔ BIẾN:
    - input[name="username"]
    - input[id="email"]
    - #username
    - .form-control[type="text"]
    - input[type="email"]
    - button[type="submit"]
    - input.btn.btn-primary

    ================================
    """)


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("TOOL CHỤP MÀN HÌNH VỚI ĐĂNG NHẬP")
    print("=" * 60)
    print("\nChọn phương thức:")
    print("1. Tự động đăng nhập (cần biết CSS selector)")
    print("2. Đăng nhập thủ công (KHUYÊN DÙNG - dễ nhất)")
    print("3. Hướng dẫn tìm CSS selector")
    print("\nĐể chạy:")
    print("- Sửa LOGIN_URL và TARGET_URL ở đầu file")
    print("- Uncomment 1 trong các dòng dưới đây:\n")

    # ===== UNCOMMENT 1 DÒNG BÊN DƯỚI ĐỂ CHẠY =====

    chup_thu_cong()  # <-- CÁCH Dễ NHẤT, KHUYÊN DÙNG

    # chup_tu_dong()  # <-- Cần biết CSS selector

    # tim_css_selector()  # <-- Xem hướng dẫn

    # =============================================
