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
                    try:
                        all_handles = tool.driver.window_handles
                    except Exception as e:
                        # Browser đã bị đóng
                        error_msg = str(e).lower()
                        if 'connection refused' in error_msg or 'invalid session' in error_msg:
                            print("\n⚠⚠⚠ BROWSER ĐÃ BỊ ĐÓNG!")
                            print("💡 Script sẽ thoát...")
                            return
                        raise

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

                        # Ẩn sidebar và expand tất cả sections
                        print("\n🎨 Đang ẩn sidebar và expand sections...")
                        try:
                            tool.driver.execute_script("""
                                // 1. Ẩn sidebar bên trái
                                const sidebarSelectors = [
                                    '.srf-navigation',
                                    '.srf-sidebar',
                                    'aside',
                                    '[class*="sidebar"]',
                                    '[class*="nav-"]',
                                    'nav.main-nav',
                                    '.main-navigation'
                                ];

                                sidebarSelectors.forEach(selector => {
                                    const elements = document.querySelectorAll(selector);
                                    elements.forEach(el => {
                                        el.style.display = 'none';
                                    });
                                });

                                // 2. Mở rộng content area
                                const mainContent = document.querySelector('.srf-content, main, [class*="content"]');
                                if (mainContent) {
                                    mainContent.style.marginLeft = '0';
                                    mainContent.style.width = '100%';
                                }

                                // 3. Expand tất cả các collapsed sections
                                // Tìm và click tất cả các nút expand/show more
                                const expandSelectors = [
                                    'button[class*="expand"]',
                                    'button[class*="show-more"]',
                                    'button[class*="load-more"]',
                                    '[class*="collapsed"]',
                                    'a[class*="show-more"]',
                                    '.js-expand',
                                    '[aria-expanded="false"]'
                                ];

                                expandSelectors.forEach(selector => {
                                    const buttons = document.querySelectorAll(selector);
                                    buttons.forEach(btn => {
                                        try {
                                            btn.click();
                                        } catch (e) {}
                                    });
                                });

                                // 4. Expand tất cả details/summary elements
                                document.querySelectorAll('details:not([open])').forEach(detail => {
                                    detail.setAttribute('open', '');
                                });

                                console.log('✓ Đã ẩn sidebar và expand sections');
                            """)
                            print("✓ Đã ẩn sidebar và expand sections")
                            time.sleep(3)  # Đợi lâu hơn để content load
                        except Exception as e:
                            print(f"⚠ Không thể ẩn sidebar: {e}")

                        # Chụp 2 sections cụ thể: Keyword Ideas và SERP Analysis
                        print("\n" + "=" * 70)
                        print(" " * 20 + "BẮT ĐẦU CHỤP MÀN HÌNH")
                        print("=" * 70 + "\n")

                        from PIL import Image
                        import io
                        import os
                        from datetime import datetime

                        os.makedirs('screenshots', exist_ok=True)
                        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                        saved_files = []

                        # Ảnh 1: Keyword Summary + Keyword Ideas
                        print("\n📸 Chụp ảnh 1: Keyword Summary + Keyword Ideas")

                        try:
                            # Tìm Keyword Summary section
                            summary_element = tool.driver.find_element(By.CSS_SELECTOR, 'section[aria-label="Keyword summary"]')
                            print("   ✓ Tìm thấy Keyword Summary")

                            # Tìm Keyword Ideas h3
                            ideas_h3 = tool.driver.find_element(By.XPATH, "//h3[contains(@class, 'kwo-widget-title') and contains(text(), 'Keyword ideas')]")
                            print("   ✓ Tìm thấy Keyword Ideas")

                            # Tìm container của Keyword Ideas - CHỈ lấy widget container
                            ideas_container = tool.driver.execute_script("""
                                var h3 = arguments[0];
                                var bestParent = h3.parentElement.parentElement.parentElement; // default 3 levels

                                var current = h3;
                                // Lên tối đa 8 cấp và tìm widget container (không phải page container)
                                for (var i = 0; i < 8; i++) {
                                    current = current.parentElement;
                                    if (!current) break;

                                    var className = current.className || '';
                                    var tagName = current.tagName.toLowerCase();
                                    var rect = current.getBoundingClientRect();

                                    console.log('Ideas Level ' + i + ': ' + tagName + '.' + className.substring(0, 30) + ' h=' + rect.height);

                                    // DỪNG khi gặp page container
                                    if (className.includes('kwo-overview') || className.includes('page-container') ||
                                        className.includes('kwo-content') || tagName === 'main') {
                                        console.log('  -> Stopped at page container');
                                        break;
                                    }

                                    // Chọn nếu là section/div có class widget và height hợp lý
                                    if ((tagName === 'section' || tagName === 'div') &&
                                        (className.includes('widget') || className.includes('panel') || className.includes('kwo-')) &&
                                        rect.height > 150 && rect.height < 2000) {
                                        bestParent = current;
                                        console.log('  -> Selected widget container with height ' + rect.height);
                                        break;
                                    }
                                }

                                console.log('Final Ideas container height: ' + bestParent.getBoundingClientRect().height);
                                return bestParent;
                            """, ideas_h3)

                            tag = ideas_container.tag_name
                            cls = ideas_container.get_attribute('class')

                            # Kiểm tra kích thước
                            ideas_rect = tool.driver.execute_script("""
                                var el = arguments[0];
                                var rect = el.getBoundingClientRect();
                                return {width: rect.width, height: rect.height};
                            """, ideas_container)

                            print(f"   ✓ Keyword Ideas container: <{tag}> class='{cls[:50]}' size={ideas_rect['width']:.0f}x{ideas_rect['height']:.0f}")

                            # Scroll về đầu trang
                            tool.driver.execute_script("window.scrollTo(0, 0);")
                            time.sleep(1)

                            # Scroll summary vào view
                            tool.driver.execute_script("arguments[0].scrollIntoView({block: 'start'});", summary_element)
                            time.sleep(2)

                            # Lấy vị trí của cả 2 elements và tính bounding box
                            rects = tool.driver.execute_script("""
                                var summary = arguments[0];
                                var ideas = arguments[1];
                                var summaryRect = summary.getBoundingClientRect();
                                var ideasRect = ideas.getBoundingClientRect();

                                // Tính bounding box bao cả 2 elements
                                var top = Math.min(summaryRect.top, ideasRect.top);
                                var left = Math.min(summaryRect.left, ideasRect.left);
                                var right = Math.max(summaryRect.right, ideasRect.right);
                                var bottom = Math.max(summaryRect.bottom, ideasRect.bottom);

                                return {
                                    x: left,
                                    y: top,
                                    width: right - left,
                                    height: bottom - top
                                };
                            """, summary_element, ideas_container)

                            print(f"   📏 Combined rect: X={rects['x']:.1f}, Y={rects['y']:.1f}, W={rects['width']:.1f}, H={rects['height']:.1f}")

                            viewport_width = tool.driver.execute_script("return window.innerWidth")
                            screenshot_png = tool.driver.get_screenshot_as_png()
                            full_img = Image.open(io.BytesIO(screenshot_png))
                            dpr = full_img.width / viewport_width
                            print(f"   📊 Device Pixel Ratio: {dpr:.2f}")

                            left = int(rects['x'] * dpr)
                            top = int(rects['y'] * dpr)
                            right = int((rects['x'] + rects['width']) * dpr)
                            bottom = int((rects['y'] + rects['height']) * dpr)

                            left = max(0, left)
                            top = max(0, top)
                            right = min(full_img.width, right)
                            bottom = min(full_img.height, bottom)

                            print(f"   ✂️  Crop bounds: ({left}, {top}, {right}, {bottom})")

                            if right > left and bottom > top:
                                final_image = full_img.crop((left, top, right, bottom))
                                output_path = f"screenshots/semrush_{timestamp}_part1_overview.png"
                                final_image.save(output_path, 'PNG')
                                print(f"   ✅ Đã lưu ảnh 1: {output_path} ({final_image.width}x{final_image.height}px)")
                                saved_files.append(output_path)
                        except Exception as e:
                            print(f"   ✗ Lỗi khi chụp ảnh 1: {e}")

                        # Ảnh 2: SERP Analysis
                        print("\n📸 Chụp ảnh 2: SERP Analysis")

                        try:
                            # Tìm SERP Analysis h3
                            serp_h3 = tool.driver.find_element(By.XPATH, "//h3[contains(@class, 'kwo-widget-title') and contains(text(), 'SERP Analysis')]")
                            print("   ✓ Tìm thấy SERP Analysis")

                            # Tìm container của SERP Analysis - CHỈ lấy widget container, KHÔNG lấy container chung
                            serp_container = tool.driver.execute_script("""
                                var h3 = arguments[0];
                                var bestParent = h3.parentElement.parentElement.parentElement; // default 3 levels

                                var current = h3;
                                // Lên tối đa 8 cấp và tìm widget container (không phải page container)
                                for (var i = 0; i < 8; i++) {
                                    current = current.parentElement;
                                    if (!current) break;

                                    var className = current.className || '';
                                    var tagName = current.tagName.toLowerCase();
                                    var rect = current.getBoundingClientRect();

                                    console.log('SERP Level ' + i + ': ' + tagName + '.' + className.substring(0, 30) + ' h=' + rect.height);

                                    // Tìm widget container - DỪNG khi thấy class có 'widget', 'panel', hoặc 'section'
                                    // KHÔNG đi lên quá xa (dừng ở kwo-overview hoặc page-container)
                                    if (className.includes('kwo-overview') || className.includes('page-container') ||
                                        className.includes('kwo-content') || tagName === 'main') {
                                        console.log('  -> Stopped at page container');
                                        break;
                                    }

                                    // Chọn nếu là section hoặc div có class chứa widget/panel và height hợp lý
                                    if ((tagName === 'section' || tagName === 'div') &&
                                        (className.includes('widget') || className.includes('panel') || className.includes('kwo-')) &&
                                        rect.height > 150 && rect.height < 2000) {
                                        bestParent = current;
                                        console.log('  -> Selected widget container with height ' + rect.height);
                                        break;
                                    }
                                }

                                console.log('Final SERP container height: ' + bestParent.getBoundingClientRect().height);
                                return bestParent;
                            """, serp_h3)

                            tag = serp_container.tag_name
                            cls = serp_container.get_attribute('class')

                            # Kiểm tra kích thước
                            serp_rect = tool.driver.execute_script("""
                                var el = arguments[0];
                                var rect = el.getBoundingClientRect();
                                return {width: rect.width, height: rect.height};
                            """, serp_container)

                            print(f"   ✓ SERP Analysis container: <{tag}> class='{cls[:50]}' size={serp_rect['width']:.0f}x{serp_rect['height']:.0f}")

                            # Scroll đến SERP Analysis
                            tool.driver.execute_script("arguments[0].scrollIntoView({block: 'start'});", serp_container)
                            time.sleep(2)

                            # Lấy vị trí
                            rect = tool.driver.execute_script("""
                                var el = arguments[0];
                                var rect = el.getBoundingClientRect();
                                return {
                                    x: rect.x,
                                    y: rect.y,
                                    width: rect.width,
                                    height: rect.height
                                };
                            """, serp_container)

                            print(f"   📏 SERP rect: X={rect['x']:.1f}, Y={rect['y']:.1f}, W={rect['width']:.1f}, H={rect['height']:.1f}")

                            viewport_width = tool.driver.execute_script("return window.innerWidth")
                            screenshot_png = tool.driver.get_screenshot_as_png()
                            full_img = Image.open(io.BytesIO(screenshot_png))
                            dpr = full_img.width / viewport_width

                            left = int(rect['x'] * dpr)
                            top = int(rect['y'] * dpr)
                            right = int((rect['x'] + rect['width']) * dpr)
                            bottom = int((rect['y'] + rect['height']) * dpr)

                            left = max(0, left)
                            top = max(0, top)
                            right = min(full_img.width, right)
                            bottom = min(full_img.height, bottom)

                            print(f"   ✂️  Crop bounds: ({left}, {top}, {right}, {bottom})")

                            if right > left and bottom > top:
                                final_image = full_img.crop((left, top, right, bottom))
                                output_path = f"screenshots/semrush_{timestamp}_part2_serp.png"
                                final_image.save(output_path, 'PNG')
                                print(f"   ✅ Đã lưu ảnh 2: {output_path} ({final_image.width}x{final_image.height}px)")
                                saved_files.append(output_path)
                        except Exception as e:
                            print(f"   ✗ Lỗi khi chụp ảnh 2: {e}")

                        if saved_files:
                            print(f"\n✓ Đã lưu {len(saved_files)} ảnh:")
                            for f in saved_files:
                                print(f"   📁 {f}")
                            result = f"{len(saved_files)} sections captured"
                        else:
                            raise Exception("Không tìm thấy section nào để chụp")

                        print("\n" + "=" * 70)
                        print("✅ HOÀN THÀNH!")
                        print(f"📁 File ảnh: {result}")
                        print("=" * 70)

                        # Upload ảnh lên API
                        print("\n📤 Đang upload ảnh lên API...")
                        if saved_files:
                            import requests

                            for file_path in saved_files:
                                try:
                                    print(f"\n   Uploading: {file_path}")

                                    with open(file_path, 'rb') as image_file:
                                        files = {'image': image_file}
                                        data = {'lable': 'Keyword Overview'}

                                        response = requests.post(API_UPLOAD_URL, files=files, data=data, timeout=30)

                                        if response.status_code == 200:
                                            print(f"   ✓ Upload thành công!")
                                            try:
                                                print(f"   API Response: {response.json()}")
                                            except:
                                                print(f"   API Response: {response.text[:100]}")
                                        else:
                                            print(f"   ⚠ Upload thất bại - Status: {response.status_code}")
                                            print(f"   Response: {response.text[:200]}")

                                except requests.exceptions.ConnectionError:
                                    print(f"   ✗ Không thể kết nối đến API: {API_UPLOAD_URL}")
                                    print(f"   Vui lòng kiểm tra URL và đảm bảo server đang chạy")
                                except requests.exceptions.Timeout:
                                    print(f"   ✗ Timeout khi upload (>30s)")
                                except Exception as e:
                                    print(f"   ✗ Lỗi khi upload: {e}")
                        else:
                            print("   ⚠ Không có file nào để upload")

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
