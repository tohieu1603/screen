#!/usr/bin/env python3
"""
File test đơn giản để kiểm tra Chrome có hoạt động không
"""

from screenshot_tool import FullPageScreenshot

print("=" * 60)
print("TEST CHROME BROWSER")
print("=" * 60)

try:
    # Test với headless=False để xem browser
    print("\nĐang khởi động Chrome (sẽ thấy cửa sổ browser)...")
    with FullPageScreenshot(headless=False) as tool:
        print("✓ Chrome đã khởi động thành công!")
        print("\nĐang truy cập trang web...")

        tool.capture_full_page(
            url="https://example.com",  # Trang đơn giản nhất
            scroll_pause_time=0.5
        )

        print("\n✓ THÀNH CÔNG! Kiểm tra thư mục screenshots/")

except Exception as e:
    print(f"\n✗ LỖI: {e}")
    print("\nThông tin hệ thống:")
    import sys
    import platform
    print(f"Python: {sys.version}")
    print(f"Platform: {platform.platform()}")
