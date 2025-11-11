#!/usr/bin/env python3
"""
Phiên bản đơn giản: BẠN TỰ ĐĂNG NHẬP, TOOL CHỈ CHỤP
"""

from screenshot_with_login import ScreenshotWithLogin
from selenium.webdriver.common.by import By
import time

LOGIN_URL = "https://noxtools.com/secure/page/semrush"

def chup_semrush_manual():
    """
    Bạn tự làm tất cả, tool chỉ chụp màn hình
    """
    print("=" * 70)
    print(" " * 15 + "CHỤP SEMRUSH - CHẾ ĐỘ THỦ CÔNG")
    print("=" * 70)
    print("\n🎯 QUY TRÌNH:")
    print("   1. Tool sẽ mở browser")
    print("   2. BẠN TỰ:")
    print("      - Đăng nhập")
    print("      - Chọn Server 1")
    print("      - Vào SEO → Keyword Overview")
    print("      - Nhập keyword và search")
    print("      - Đợi kết quả hiện ra")
    print("   3. Tool tự động chụp sau 120 giây")
    print("\n⏰ Bạn có 120 GIÂY để làm tất cả!")
    print("=" * 70)

    input("\n📌 Nhấn Enter để bắt đầu...")

    with ScreenshotWithLogin(headless=False) as tool:
        # Mở trang login
        print("\n🌐 Đang mở trang...")
        tool.driver.get(LOGIN_URL)
        time.sleep(3)

        print("\n" + "=" * 70)
        print("⏳ BẠN CÓ 120 GIÂY ĐỂ:")
        print("   ✓ Đăng nhập")
        print("   ✓ Chọn Server 1")
        print("   ✓ Vào SEO → Keyword Overview")
        print("   ✓ Nhập keyword và tìm kiếm")
        print("   ✓ Đợi kết quả load xong")
        print("=" * 70 + "\n")

        # Đếm ngược
        for i in range(120, 0, -20):
            print(f"   ⏰ Còn {i} giây...")
            time.sleep(20)

        print("\n✓ Hết thời gian! Bắt đầu chụp...\n")

        # Chụp màn hình
        print("=" * 70)
        print(" " * 20 + "ĐANG CHỤP MÀN HÌNH")
        print("=" * 70 + "\n")

        try:
            current_url = tool.driver.current_url
            print(f"📍 URL hiện tại: {current_url}")
        except:
            print("⚠ Không lấy được URL, vẫn tiếp tục chụp...")

        result = tool.capture_full_page(
            url=tool.driver.current_url,
            scroll_pause_time=2.0,
            output_path="screenshots/semrush_manual.png"
        )

        print("\n" + "=" * 70)
        print("✅ HOÀN THÀNH!")
        print(f"📁 File ảnh: {result}")
        print("=" * 70)

        return result


if __name__ == "__main__":
    chup_semrush_manual()
