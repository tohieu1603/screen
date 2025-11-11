#!/usr/bin/env python3
"""
File đơn giản để chụp màn hình
Chỉ cần chạy: python chup_anh.py
"""

from screenshot_tool import FullPageScreenshot

# ===== THAY ĐỔI URL Ở ĐÂY =====
URL = "https://example.com"  # Thay bằng URL bạn muốn chụp
# Các trang dễ chụp để test:
# - https://example.com (rất đơn giản)
# - https://www.wikipedia.org
# - https://github.com
# ================================

def main():
    print("=" * 60)
    print("TOOL CHỤP MÀN HÌNH TỰ ĐỘNG")
    print("=" * 60)
    print(f"\nURL: {URL}\n")

    try:
        # Tạo tool và chụp
        with FullPageScreenshot(headless=True) as tool:
            # Chụp trang
            output = tool.capture_full_page(
                url=URL,
                scroll_pause_time=0.5  # Thời gian chờ sau mỗi lần scroll (giây)
            )

            print("\n" + "=" * 60)
            print(f"✓ THÀNH CÔNG!")
            print(f"Ảnh đã được lưu tại: {output}")
            print("=" * 60)

    except Exception as e:
        print(f"\n✗ LỖI: {e}")
        print("\nKiểm tra:")
        print("1. Đã cài đặt thư viện chưa? pip install -r requirements.txt")
        print("2. Đã cài Google Chrome chưa?")
        print("3. URL có đúng không?")


if __name__ == "__main__":
    main()
