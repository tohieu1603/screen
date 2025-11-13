#!/usr/bin/env python3
"""
Tool chụp màn hình Semrush - PHIÊN BẢN ĐỢI URL
Chỉ chụp khi đã vào đúng trang keyword overview với kết quả search
"""

from screenshot_with_login import ScreenshotWithLogin
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

# Thông tin đăng nhập
EMAIL = "Semrush2@centrix.software"
PASSWORD = "3vqR5sBnrmzR"

# API endpoint để upload ảnh
API_UPLOAD_URL = "http://localhost:3000/api/upload-and-ocr"  # THAY ĐỔI URL NÀY

def chup_semrush():
    """Đợi user vào đúng URL rồi chụp"""

    print("=" * 70)
    print(" " * 20 + "CHỤP SEMRUSH")
    print("=" * 70)
    print(f"\n📧 Email: {EMAIL}")
    print(f"🔑 Password: {PASSWORD}")
    print("\n📝 HƯỚNG DẪN:")
    print("   1. Script sẽ tự động điền email/password")
    print("   2. Bạn chọn server và vào Keyword Overview")
    print("   3. Nhập keyword và search")
    print("   4. Đợi trang kết quả load xong")
    print("\n⚠️  Tool sẽ tự động phát hiện và chụp khi URL đúng format:")
    print("   https://semrush*.semrush.pw/analytics/keywordoverview/?q=...&db=...")
    print("\n" + "=" * 70)

    with ScreenshotWithLogin(headless=False) as tool:
        try:
            # Mở trang login
            print("\n🌐 Đang mở trang đăng nhập...")
            tool.driver.get("https://noxtools.com/secure/page/semrush")
            print("✓ Browser đã mở!")
            time.sleep(3)

            # Tự động điền email và password
            print("\n🔐 Đang tự động điền thông tin đăng nhập...")
            try:
                # Tìm ô email
                email_field = WebDriverWait(tool.driver, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email'], input[name='email'], input[name='username']"))
                )
                email_field.clear()
                email_field.send_keys(EMAIL)
                print(f"✓ Đã điền email: {EMAIL}")
                time.sleep(1)

                # Tìm ô password
                password_field = tool.driver.find_element(By.CSS_SELECTOR, "input[type='password']")
                password_field.clear()
                password_field.send_keys(PASSWORD)
                print(f"✓ Đã điền password")
                time.sleep(1)

                # Tìm và click nút login
                try:
                    submit_button = tool.driver.find_element(By.CSS_SELECTOR, "button[type='submit'], input[type='submit']")
                    submit_button.click()
                    print("✓ Đã click nút đăng nhập")
                except:
                    # Nếu không tìm thấy nút, nhấn Enter
                    password_field.send_keys(Keys.RETURN)
                    print("✓ Đã nhấn Enter để đăng nhập")

                time.sleep(5)
                print("✓ Đăng nhập hoàn tất!")

            except Exception as e:
                print(f"⚠ Không thể tự động điền: {e}")
                print("💡 Bạn cần tự điền email/password trong 30 giây...")
                time.sleep(30)

            print("\n⏳ Bắt đầu kiểm tra URL...")
            print("💡 Kiểm tra URL mỗi 3 giây...\n")
            print("💡 Bạn có thể:")
            print("   - Chọn server")
            print("   - Vào Keyword Overview")
            print("   - Nhập keyword và search")
            print("   - Script sẽ tự động phát hiện và chụp khi URL hợp lệ\n")

            # Đợi tối đa 5 phút (100 lần x 3 giây)
            max_attempts = 100
            attempt = 0
            last_captured_url = None  # Lưu URL đã chụp

            while attempt < max_attempts:
                time.sleep(3)
                attempt += 1

                try:
                    # Lấy danh sách tất cả các tab/window
                    all_handles = tool.driver.window_handles

                    found_valid_url = False
                    current_url = None

                    # Duyệt qua tất cả các tab
                    for handle in all_handles:
                        try:
                            tool.driver.switch_to.window(handle)
                            current_url = tool.driver.current_url

                            # Kiểm tra URL đúng format
                            url_lower = current_url.lower()
                            is_valid = (
                                'semrush.pw' in url_lower and
                                'keywordoverview' in url_lower and
                                '?q=' in current_url and  # Phải có ?q= (keyword)
                                'db=' in current_url       # Phải có db= (database)
                            )

                            if is_valid:
                                # Chỉ chụp nếu URL khác với lần trước
                                if current_url != last_captured_url:
                                    found_valid_url = True
                                    break
                        except:
                            # Tab có thể bị đóng, bỏ qua
                            continue

                    if found_valid_url:
                        print(f"\n✓✓✓ PHÁT HIỆN URL HỢP LỆ!")
                        print(f"📍 URL: {current_url}")
                        print("\n⏳ Đợi 10 giây để dữ liệu load hoàn tất...")
                        time.sleep(10)

                        # Scroll xuống cuối trang để load hết data (lazy loading)
                        print("📜 Đang scroll để load toàn bộ nội dung...")
                        try:
                            # Thử nhiều cách tính chiều cao
                            def get_page_height():
                                return tool.driver.execute_script("""
                                    return Math.max(
                                        document.body.scrollHeight,
                                        document.documentElement.scrollHeight,
                                        document.body.offsetHeight,
                                        document.documentElement.offsetHeight,
                                        document.body.clientHeight,
                                        document.documentElement.clientHeight
                                    );
                                """)

                            # Scroll liên tục cho đến khi không còn content mới load
                            max_rounds = 10  # Tối đa 10 rounds
                            no_change_count = 0
                            last_height = 0

                            for scroll_round in range(max_rounds):
                                total_height = get_page_height()
                                viewport_height = tool.driver.execute_script("return window.innerHeight")

                                print(f"   Round {scroll_round + 1}: Height={total_height}px")

                                # Nếu chiều cao không đổi sau 2 rounds → đã load hết
                                if total_height == last_height:
                                    no_change_count += 1
                                    if no_change_count >= 2:
                                        print(f"   ✓ Chiều cao ổn định - Đã load hết content")
                                        break
                                else:
                                    no_change_count = 0

                                last_height = total_height

                                # Scroll từng bước rất nhỏ và chậm
                                current_position = 0
                                scroll_step = viewport_height // 3  # Scroll 1/3 viewport mỗi lần (nhỏ hơn)

                                while current_position < total_height:
                                    tool.driver.execute_script(f"window.scrollTo(0, {current_position});")
                                    time.sleep(1.2)  # Tăng thời gian đợi từ 0.8s lên 1.2s
                                    current_position += scroll_step

                                    # Kiểm tra chiều cao mới liên tục
                                    new_height = get_page_height()
                                    if new_height > total_height:
                                        total_height = new_height
                                        print(f"   → Phát hiện thêm: {total_height}px")

                                # Scroll xuống tận cùng và đợi
                                tool.driver.execute_script("window.scrollTo(0, 999999);")
                                time.sleep(4)  # Tăng từ 3s lên 4s

                                # Kiểm tra lại chiều cao sau khi đợi
                                final_round_height = get_page_height()
                                if final_round_height > total_height:
                                    print(f"   → Sau khi đợi: {final_round_height}px")

                            # Scroll về đầu trang
                            tool.driver.execute_script("window.scrollTo(0, 0);")
                            time.sleep(3)

                            final_height = get_page_height()
                            print(f"✓ Đã load toàn bộ nội dung - Chiều cao cuối: {final_height}px")
                        except Exception as e:
                            print(f"⚠ Lỗi khi scroll: {e}")

                        # Chụp màn hình (không reload trang)
                        print("\n" + "=" * 70)
                        print(" " * 20 + "BẮT ĐẦU CHỤP MÀN HÌNH")
                        print("=" * 70 + "\n")

                        # Lấy kích thước trang - dùng cách tính chính xác nhất
                        total_height = tool.driver.execute_script("""
                            return Math.max(
                                document.body.scrollHeight,
                                document.documentElement.scrollHeight,
                                document.body.offsetHeight,
                                document.documentElement.offsetHeight,
                                document.body.clientHeight,
                                document.documentElement.clientHeight
                            );
                        """)
                        viewport_height = tool.driver.execute_script("return window.innerHeight")

                        print(f"Chiều cao trang: {total_height}px")
                        print(f"Chiều cao viewport: {viewport_height}px")

                        # Tính số lần cần scroll
                        num_scrolls = (total_height // viewport_height) + 1
                        print(f"Số lần chụp cần thiết: {num_scrolls}")

                        from PIL import Image
                        import io

                        screenshots = []
                        scroll_position = 0

                        # Chụp từng phần
                        for i in range(num_scrolls):
                            print(f"Đang chụp phần {i + 1}/{num_scrolls}...")

                            # Scroll đến vị trí
                            tool.driver.execute_script(f"window.scrollTo(0, {scroll_position});")
                            time.sleep(2.0)  # Đợi load

                            # Chụp màn hình
                            screenshot = tool.driver.get_screenshot_as_png()
                            screenshots.append(Image.open(io.BytesIO(screenshot)))

                            # Cập nhật vị trí scroll
                            scroll_position += viewport_height

                            # Kiểm tra đã đến cuối trang chưa
                            current_scroll = tool.driver.execute_script("return window.pageYOffset + window.innerHeight")
                            if current_scroll >= total_height:
                                break

                        print("Đang ghép ảnh...")

                        # Ghép các ảnh lại
                        if screenshots:
                            width = screenshots[0].width
                            final_image = Image.new('RGB', (width, total_height))

                            y_offset = 0
                            for i, screenshot in enumerate(screenshots):
                                if i == len(screenshots) - 1:
                                    remaining_height = total_height - y_offset
                                    if remaining_height > 0 and remaining_height < screenshot.height:
                                        screenshot = screenshot.crop((0, 0, width, remaining_height))
                                    elif remaining_height <= 0:
                                        break

                                final_image.paste(screenshot, (0, y_offset))
                                y_offset += screenshot.height

                            # Lưu ảnh với timestamp
                            import os
                            from datetime import datetime

                            os.makedirs('screenshots', exist_ok=True)
                            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                            output_path = f"screenshots/semrush_{timestamp}.png"
                            final_image.save(output_path, 'PNG')
                            print(f"✓ Đã lưu ảnh tại: {output_path}")
                            result = output_path
                        else:
                            raise Exception("Không có ảnh để ghép")

                        print("\n" + "=" * 70)
                        print("✅ HOÀN THÀNH!")
                        print(f"📁 File ảnh: {result}")
                        print("=" * 70)

                        # Upload ảnh lên API
                        print("\n📤 Đang upload ảnh lên API...")
                        try:
                            import requests

                            with open(output_path, 'rb') as image_file:
                                files = {'image': image_file}
                                data = {'lable': 'Keyword Overview'}

                                response = requests.post(API_UPLOAD_URL, files=files, data=data, timeout=30)

                                if response.status_code == 200:
                                    print(f"✓ Upload thành công!")
                                    print(f"   API Response: {response.json()}")
                                else:
                                    print(f"⚠ Upload thất bại - Status: {response.status_code}")
                                    print(f"   Response: {response.text[:200]}")
                        except requests.exceptions.ConnectionError:
                            print(f"✗ Không thể kết nối đến API: {API_UPLOAD_URL}")
                            print(f"   Vui lòng kiểm tra URL và đảm bảo server đang chạy")
                        except requests.exceptions.Timeout:
                            print(f"✗ Timeout khi upload (>30s)")
                        except Exception as e:
                            print(f"✗ Lỗi khi upload: {e}")

                        # Không thoát, tiếp tục đợi keyword mới
                        print("\n🔄 Script tiếp tục chạy...")
                        print("💡 Nếu bạn search keyword khác, script sẽ tự động chụp lại!")
                        print("💡 Nhấn Ctrl+C để dừng script.\n")

                        # Lưu URL đã chụp để phát hiện thay đổi
                        last_captured_url = current_url

                        # Reset attempt counter để tiếp tục đợi
                        attempt = 0
                    else:
                        # Hiển thị tiến trình
                        remaining = max_attempts - attempt
                        mins = (remaining * 3) // 60
                        secs = (remaining * 3) % 60

                        # Nếu đã chụp rồi, chỉ hiển thị thông báo ngắn
                        if last_captured_url:
                            if attempt % 20 == 0:  # Mỗi 60 giây
                                print(f"⏳ Đang đợi keyword mới... (đã chụp: {len(last_captured_url)} chars)")
                        else:
                            print(f"[{attempt}/{max_attempts}] Đang đợi URL hợp lệ... (còn ~{mins}m{secs}s)")

                            # Hiển thị URL hiện tại mỗi 10 lần (30 giây)
                            if attempt % 10 == 0 and current_url:
                                print(f"   📍 Đang kiểm tra {len(all_handles)} tab - URL cuối: {current_url[:60]}...")

                except Exception as e:
                    print(f"⚠ Lỗi: {e}")
                    continue

            # Hết thời gian đợi
            print("\n⚠⚠⚠ HẾT THỜI GIAN ĐỢI (5 phút)")
            print("💡 Không phát hiện URL hợp lệ")
            print("💡 Vui lòng chạy lại script và vào đúng trang keyword overview với kết quả search")

        except Exception as e:
            print(f"\n✗ LỖI: {e}")
            print("\n💡 GỢI Ý:")
            print("1. Kiểm tra kết nối internet")
            print("2. Thử chạy lại script")

            print("\nGiữ browser mở 30 giây để bạn xem...")
            time.sleep(30)
            raise


if __name__ == "__main__":
    print("\n")
    print("█" * 70)
    print("█" + " " * 68 + "█")
    print("█" + " " * 15 + "TOOL CHỤP MÀN HÌNH SEMRUSH" + " " * 27 + "█")
    print("█" + " " * 18 + "PHIÊN BẢN ĐỢI URL" + " " * 33 + "█")
    print("█" + " " * 68 + "█")
    print("█" * 70)
    print()

    # Chạy
    chup_semrush()
