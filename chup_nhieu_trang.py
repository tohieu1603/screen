#!/usr/bin/env python3
"""
File để chụp nhiều trang web cùng lúc
"""

from screenshot_tool import FullPageScreenshot

# ===== DANH SÁCH URL CẦN CHỤP =====
URLS = [
    "https://www.example.com",
    "https://www.python.org",
    # Thêm các URL khác ở đây
]
# ====================================

def main():
    print("=" * 60)
    print("CHỤP NHIỀU TRANG WEB")
    print("=" * 60)
    print(f"Tổng số trang: {len(URLS)}\n")

    results = []

    with FullPageScreenshot(headless=True) as tool:
        for i, url in enumerate(URLS, 1):
            print(f"\n[{i}/{len(URLS)}] Đang chụp: {url}")
            print("-" * 60)

            try:
                output = tool.capture_full_page(
                    url=url,
                    scroll_pause_time=0.5
                )
                results.append((url, output, "✓ Thành công"))
                print(f"✓ Đã lưu: {output}")

            except Exception as e:
                results.append((url, None, f"✗ Lỗi: {e}"))
                print(f"✗ Lỗi: {e}")

    # Tổng kết
    print("\n" + "=" * 60)
    print("KẾT QUẢ:")
    print("=" * 60)
    for url, output, status in results:
        print(f"\n{status}")
        print(f"URL: {url}")
        if output:
            print(f"File: {output}")


if __name__ == "__main__":
    main()
