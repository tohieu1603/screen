#!/usr/bin/env python3
"""
Tool chụp màn hình Semrush - TỰ ĐỘNG ĐĂNG NHẬP
Đơn giản và dễ dùng nhất
"""

from screenshot_with_login import ScreenshotWithLogin
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

# ========== CẤU HÌNH ==========
LOGIN_URL = "https://noxtools.com/secure/page/semrush"
USERNAME = "Semrush8@centrix.software"
PASSWORD = "HYesvp6jhfYb"

# URL trang cần chụp sau khi login
TARGET_URL = "https://www.semrush.com/dashboard/"
# ==============================


def chup_semrush():
    """Tự động đăng nhập và chụp Semrush"""

    print("=" * 70)
    print(" " * 20 + "CHỤP SEMRUSH")
    print("=" * 70)
    print(f"\n📧 Email: {USERNAME}")
    print(f"🔑 Password: {PASSWORD}")
    print(f"🌐 Login URL: {LOGIN_URL}")
    print("\n" + "=" * 70)

    with ScreenshotWithLogin(headless=False) as tool:
        try:
            # Bước 1: Mở trang login
            print("\n[1/5] Đang mở trang đăng nhập...")
            tool.driver.get(LOGIN_URL)
            time.sleep(3)

            print("✓ Đã mở trang login")
            print("\n[2/5] Đang tìm form đăng nhập...")

            # Bước 2: Tìm và điền email
            # Thử nhiều cách tìm ô email
            email_field = None

            # Cách 1: Tìm theo name="email"
            try:
                email_field = WebDriverWait(tool.driver, 5).until(
                    EC.presence_of_element_located((By.NAME, "email"))
                )
                print("✓ Tìm thấy ô email (name='email')")
            except:
                pass

            # Cách 2: Tìm theo type="email"
            if not email_field:
                try:
                    email_field = tool.driver.find_element(By.CSS_SELECTOR, "input[type='email']")
                    print("✓ Tìm thấy ô email (type='email')")
                except:
                    pass

            # Cách 3: Tìm theo name="username"
            if not email_field:
                try:
                    email_field = tool.driver.find_element(By.NAME, "username")
                    print("✓ Tìm thấy ô email (name='username')")
                except:
                    pass

            # Cách 4: Tìm input đầu tiên trong form
            if not email_field:
                try:
                    email_field = tool.driver.find_element(By.CSS_SELECTOR, "input[type='text']")
                    print("✓ Tìm thấy ô email (input text đầu tiên)")
                except:
                    pass

            if not email_field:
                print("✗ Không tìm thấy ô email!")
                print("⚠ Bạn cần tự đăng nhập trong 60 giây...")
                time.sleep(60)
            else:
                # Điền email
                print("\n[3/5] Đang điền email...")
                email_field.clear()
                email_field.send_keys(USERNAME)
                time.sleep(1)
                print(f"✓ Đã điền email: {USERNAME}")

                # Bước 3: Tìm và điền password
                print("\n[4/5] Đang điền password...")
                password_field = None

                try:
                    password_field = tool.driver.find_element(By.CSS_SELECTOR, "input[type='password']")
                    print("✓ Tìm thấy ô password")
                except:
                    try:
                        password_field = tool.driver.find_element(By.NAME, "password")
                        print("✓ Tìm thấy ô password (name='password')")
                    except:
                        print("✗ Không tìm thấy ô password!")

                if password_field:
                    password_field.clear()
                    password_field.send_keys(PASSWORD)
                    time.sleep(1)
                    print(f"✓ Đã điền password")

                    # Bước 4: Click nút login
                    print("\n[5/5] Đang nhấn nút đăng nhập...")

                    # Thử tìm nút submit
                    try:
                        # Tìm button có text "Login" hoặc "Sign in" hoặc type="submit"
                        submit_button = None

                        # Thử các cách tìm nút submit
                        try:
                            submit_button = tool.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
                        except:
                            try:
                                submit_button = tool.driver.find_element(By.CSS_SELECTOR, "input[type='submit']")
                            except:
                                try:
                                    submit_button = tool.driver.find_element(By.XPATH, "//button[contains(text(), 'Login') or contains(text(), 'Sign in') or contains(text(), 'login')]")
                                except:
                                    pass

                        if submit_button:
                            # Giảm timeout trước khi click để tránh bị treo
                            tool.driver.set_page_load_timeout(30)
                            submit_button.click()
                            print("✓ Đã click nút đăng nhập")
                        else:
                            # Nếu không tìm thấy nút, thử nhấn Enter
                            print("⚠ Không tìm thấy nút submit, thử nhấn Enter...")
                            tool.driver.set_page_load_timeout(30)
                            password_field.send_keys(Keys.RETURN)
                            print("✓ Đã nhấn Enter")

                    except Exception as e:
                        print(f"⚠ Lỗi khi click: {e}")
                        print("Thử nhấn Enter...")
                        try:
                            tool.driver.set_page_load_timeout(30)
                            password_field.send_keys(Keys.RETURN)
                        except:
                            pass

                    # Chờ sau khi đăng nhập
                    print("\n⏳ Đang chờ đăng nhập hoàn tất...")
                    time.sleep(8)

                    # Kiểm tra URL có thay đổi không
                    try:
                        current_url = tool.driver.current_url
                        if current_url != LOGIN_URL:
                            print(f"✓ Đăng nhập thành công! URL hiện tại: {current_url}")
                        else:
                            print("⚠ Có thể cần xác thực thêm (CAPTCHA, 2FA)")
                            print("Chờ thêm 30 giây để bạn xử lý...")
                            time.sleep(30)
                    except Exception as e:
                        print(f"⚠ Lỗi khi kiểm tra URL: {e}")
                        print("Tiếp tục sau 5 giây...")
                        time.sleep(5)

            # Bước 5: Chọn Server 1
            print("\n" + "=" * 70)
            print("BƯỚC 5: ĐANG TÌM VÀ CHỌN SERVER 1")
            print("=" * 70)

            try:
                # Chờ một chút để trang load
                time.sleep(3)

                # Thử tìm nút/link Server 1
                server_found = False

                # Cách 1: Tìm theo text "Server 1" hoặc "server 1"
                try:
                    server_button = tool.driver.find_element(By.XPATH,
                        "//button[contains(text(), 'Server 1')] | //a[contains(text(), 'Server 1')] | " +
                        "//button[contains(text(), 'server 1')] | //a[contains(text(), 'server 1')] | " +
                        "//div[contains(text(), 'Server 1')] | //span[contains(text(), 'Server 1')]"
                    )
                    print("✓ Tìm thấy Server 1 (theo text)")
                    server_button.click()
                    server_found = True
                except:
                    pass

                # Cách 2: Tìm theo class hoặc id có chứa "server"
                if not server_found:
                    try:
                        server_button = tool.driver.find_element(By.CSS_SELECTOR,
                            "[class*='server'][class*='1'], [id*='server-1'], [data-server='1']"
                        )
                        print("✓ Tìm thấy Server 1 (theo CSS)")
                        server_button.click()
                        server_found = True
                    except:
                        pass

                # Cách 3: Tìm button/link đầu tiên có chứa từ "server"
                if not server_found:
                    try:
                        server_elements = tool.driver.find_elements(By.XPATH,
                            "//button[contains(translate(text(), 'SERVER', 'server'), 'server')] | " +
                            "//a[contains(translate(text(), 'SERVER', 'server'), 'server')]"
                        )
                        if server_elements:
                            # Click vào element đầu tiên
                            server_elements[0].click()
                            print("✓ Đã click vào server đầu tiên")
                            server_found = True
                    except:
                        pass

                if server_found:
                    print("✓ Đã chọn Server 1!")
                    print("⏳ Chờ trang server load...")
                    time.sleep(5)
                else:
                    print("⚠ Không tìm thấy nút Server 1")
                    print("💡 Có thể:")
                    print("   - Server đã được chọn mặc định")
                    print("   - Cấu trúc trang khác với dự kiến")
                    print("   - Cần thêm 30 giây để bạn tự chọn server...")
                    time.sleep(30)

            except Exception as e:
                print(f"⚠ Lỗi khi tìm server: {e}")
                print("Chờ 20 giây để bạn tự chọn server...")
                time.sleep(20)

            # Bước 6: Click vào SEO trong sidebar
            print("\n" + "=" * 70)
            print("BƯỚC 6: TÌM VÀ CLICK VÀO 'SEO' TRONG SIDEBAR")
            print("=" * 70)

            try:
                time.sleep(2)
                seo_found = False

                # Tìm link/button SEO trong sidebar
                try:
                    # Thử nhiều cách tìm
                    seo_element = tool.driver.find_element(By.XPATH,
                        "//nav//a[contains(text(), 'SEO')] | " +
                        "//aside//a[contains(text(), 'SEO')] | " +
                        "//div[contains(@class, 'sidebar')]//a[contains(text(), 'SEO')] | " +
                        "//a[@href and contains(text(), 'SEO')]"
                    )
                    print("✓ Tìm thấy menu SEO")
                    seo_element.click()
                    seo_found = True
                    time.sleep(2)
                except:
                    pass

                if not seo_found:
                    # Thử tìm bằng cách khác
                    try:
                        seo_elements = tool.driver.find_elements(By.XPATH,
                            "//*[contains(text(), 'SEO') or contains(text(), 'Seo')]"
                        )
                        for elem in seo_elements:
                            if elem.is_displayed() and elem.tag_name in ['a', 'button', 'div']:
                                elem.click()
                                print("✓ Đã click vào SEO")
                                seo_found = True
                                time.sleep(2)
                                break
                    except:
                        pass

                if not seo_found:
                    print("⚠ Không tìm thấy menu SEO tự động")
                    print("Chờ 15 giây để bạn tự click vào SEO...")
                    time.sleep(15)

            except Exception as e:
                print(f"⚠ Lỗi khi tìm SEO: {e}")
                print("Chờ 15 giây để bạn tự click...")
                time.sleep(15)

            # Bước 7: Click vào Keyword Overview
            print("\n" + "=" * 70)
            print("BƯỚC 7: TÌM VÀ CLICK VÀO 'KEYWORD OVERVIEW'")
            print("=" * 70)

            try:
                time.sleep(2)
                keyword_found = False

                # Tìm link Keyword Overview
                try:
                    keyword_element = tool.driver.find_element(By.XPATH,
                        "//a[contains(text(), 'Keyword Overview')] | " +
                        "//a[contains(text(), 'keyword overview')] | " +
                        "//button[contains(text(), 'Keyword Overview')] | " +
                        "//div[contains(text(), 'Keyword Overview')]//parent::a"
                    )
                    print("✓ Tìm thấy Keyword Overview")
                    keyword_element.click()
                    keyword_found = True
                    time.sleep(3)
                except:
                    pass

                if not keyword_found:
                    print("⚠ Không tìm thấy Keyword Overview tự động")
                    print("Chờ 15 giây để bạn tự click vào Keyword Overview...")
                    time.sleep(15)

            except Exception as e:
                print(f"⚠ Lỗi khi tìm Keyword Overview: {e}")
                print("Chờ 15 giây để bạn tự click...")
                time.sleep(15)

            # Bước 8: Đợi người dùng nhập keyword
            print("\n" + "=" * 70)
            print("BƯỚC 8: NHẬP KEYWORD VÀ TÌM KIẾM")
            print("=" * 70)
            print("\n📝 BẠN CÓ 90 GIÂY ĐỂ:")
            print("   1. Nhập keyword vào ô tìm kiếm")
            print("   2. Chọn country/database nếu cần")
            print("   3. Click nút Search/Analyze")
            print("   4. Đợi trang kết quả load xong")
            print("\n⏳ Tool sẽ tự động chụp sau 90 giây...\n")

            # Đếm ngược để user nhập keyword
            for i in range(90, 0, -15):
                print(f"   ⏰ Còn {i} giây...")
                time.sleep(15)

            print("\n✓ Hết thời gian đợi!")

            # Bước 9: Chụp màn hình
            print("\n" + "=" * 70)
            print(" " * 20 + "BẮT ĐẦU CHỤP MÀN HÌNH")
            print("=" * 70 + "\n")

            # Chụp trang hiện tại (đang ở trong server 1)
            try:
                current_url = tool.driver.current_url
                print(f"📍 Đang ở trang: {current_url}")
                print(f"🎯 Chụp màn hình trang này...")
            except Exception as e:
                print(f"⚠ Không lấy được URL: {e}")
                print("Vẫn tiếp tục chụp...")
                current_url = None

            # Không điều hướng đến TARGET_URL nữa vì đã ở trong server
            # Chỉ chụp trang hiện tại

            result = tool.capture_full_page(
                url=current_url if current_url else tool.driver.current_url,
                scroll_pause_time=1.5,
                output_path="screenshots/semrush.png"
            )

            print("\n" + "=" * 70)
            print("✅ HOÀN THÀNH!")
            print(f"📁 File ảnh: {result}")
            print("=" * 70)

            return result

        except Exception as e:
            print(f"\n✗ LỖI: {e}")
            print("\n💡 GỢI Ý:")
            print("1. Kiểm tra kết nối internet")
            print("2. Thử chạy lại script")
            print("3. Có thể trang có CAPTCHA - cần đăng nhập thủ công")

            # Cho thêm thời gian để xem lỗi
            print("\nGiữ browser mở 30 giây để bạn xem...")
            time.sleep(30)
            raise


if __name__ == "__main__":
    print("\n")
    print("█" * 70)
    print("█" + " " * 68 + "█")
    print("█" + " " * 15 + "TOOL CHỤP MÀN HÌNH SEMRUSH" + " " * 27 + "█")
    print("█" + " " * 20 + "TỰ ĐỘNG ĐĂNG NHẬP" + " " * 32 + "█")
    print("█" + " " * 68 + "█")
    print("█" * 70)
    print()

    # Chạy
    chup_semrush()
