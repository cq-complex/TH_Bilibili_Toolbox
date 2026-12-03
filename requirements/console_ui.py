"""Terminal prompts, menus, and text output for toolbox features."""

import getpass
import math
import sys
import threading
from queue import Empty, Queue

from .bili_api import APIError
from .bili_auth import LOGIN_FILE, apply_login, auth_cookies, run_qr_login, save_login


class ConsoleOutput:
    def __init__(self):
        self.at_line_start = True

    def insert(self, index, text, tags=()):
        text = str(text)
        print(text, end="", flush=True)
        if text:
            self.at_line_start = text.endswith("\n")

    def configure(self, *, state=None, **kwargs):
        if state == "disabled" and not self.at_line_start:
            print()
            self.at_line_start = True

    config = configure

    def title(self, text):
        print(f"\n{text}")


class Terminal:
    def __init__(self, language):
        self.language = language
        self.running = True

    def text(self, cn, en, tc):
        return cn if self.language == 0 else tc if self.language == 2 else en

    def menu(self, title, actions, *, main=False, once=False):
        back = self.text("退出", "Exit", "離開") if main else self.text("返回", "Back", "返回")
        actions = tuple(actions)
        if not actions:
            return False
        while True:
            print(f"\n{title}")
            for index, (label, _) in enumerate(actions, 1):
                print(f"  {index:2}. {label}")
            print(f"   0. {back}")
            number = self.askinteger(prompt=self.text("请选择", "Choose an action", "請選擇"),
                                     minvalue=0, maxvalue=len(actions))
            if not number:
                return False
            label, callback = actions[number - 1]
            print(f"\n{label}")
            self.invoke(callback)
            if main or once or not self.running:
                return self.running

    def invoke(self, callback):
        try:
            callback()
        except KeyboardInterrupt:
            print("\n" + self.text("已取消。", "Cancelled.", "已取消。"))
        except (OSError, APIError) as error:
            self.showwarning(message=str(error))
        except (KeyError, IndexError, TypeError, ValueError) as error:
            self.showwarning(message=f"{self.text('功能未能完成', 'Action could not be completed', '功能未能完成')}: {error}")

    def askstring(self, title=None, prompt="", initialvalue=None, show=None, **kwargs):
        suffix = f" [{initialvalue}]" if initialvalue is not None else ""
        if show and not sys.stdin.isatty():
            self.showwarning(message=self.text("请输入交互式终端后再登录。", "Use an interactive terminal to enter a credential.", "請使用互動式終端機輸入憑證。"))
            return None
        read = getpass.getpass if show else input
        value = read(f"{prompt}{suffix} > ")
        if value.strip().lower() == ":back":
            return None
        return value if value else initialvalue

    def _asknumber(self, number_type, title=None, prompt="", minvalue=None, maxvalue=None, **kwargs):
        while True:
            raw = self.askstring(title, prompt, **kwargs)
            if raw is None:
                return None
            try:
                number = number_type(raw)
                if isinstance(number, float) and not math.isfinite(number):
                    raise ValueError
                if ((minvalue is None or number >= minvalue)
                        and (maxvalue is None or number <= maxvalue)):
                    return number
            except ValueError:
                pass
            self.showwarning(message=self.text("请输入有效范围内的数字。", "Enter a number in the allowed range.", "請輸入有效範圍內的數字。"))

    def askinteger(self, *args, **kwargs):
        return self._asknumber(int, *args, **kwargs)

    def askfloat(self, *args, **kwargs):
        return self._asknumber(float, *args, **kwargs)

    def askokcancel(self, title=None, message="", **kwargs):
        answer = input(f"{message} [y/N] > ").strip().lower()
        return answer in ("y", "yes", "是", "確定", "确定")

    def showinfo(self, title=None, message="", **kwargs):
        print(message)

    def showwarning(self, title=None, message="", **kwargs):
        print(message, file=sys.stderr)

    showerror = showwarning

    def qr_login(self, session, new_session, headers):
        if LOGIN_FILE.is_file() or auth_cookies(session.cookies):
            self.menu(self.text("二维码登录", "QR-code login", "掃碼登入"), (
                (self.text("扫码登录", "Scan a QR code", "掃碼登入"),
                 lambda: self._scan_qr(session, new_session, headers)),
                (self.text("退出并清除已保存的登录", "Sign out and clear saved login", "登出並清除已儲存的登入"),
                 lambda: self._forget_login(session)),
            ))
        else:
            self._scan_qr(session, new_session, headers)

    def _forget_login(self, session):
        if self.askokcancel(message=self.text("清除本地登录记录？", "Clear the saved login?", "清除本機登入紀錄？")):
            LOGIN_FILE.unlink(missing_ok=True)
            apply_login(session, [])
            print(self.text("已退出登录。", "Signed out.", "已登出。"))

    def _scan_qr(self, session, new_session, headers):
        try:
            import qrcode
        except ImportError:
            self.showwarning(message="python -m pip install qrcode")
            return
        remember = self.askokcancel(message=self.text(
            "在此设备保存登录状态？", "Remember login on this device?", "在此裝置儲存登入狀態？"))
        events = Queue()
        cancelled = threading.Event()

        def worker():
            with new_session() as login_session:
                run_qr_login(login_session, headers, events, cancelled)

        thread = threading.Thread(target=worker, daemon=True)
        thread.start()
        last_status = None
        try:
            while True:
                try:
                    event, value = events.get(timeout=0.25)
                except Empty:
                    if not thread.is_alive():
                        self.showwarning(message=self.text("扫码登录失败。", "QR sign-in failed.", "掃碼登入失敗。"))
                        return
                    continue
                if event == "qr":
                    qr = qrcode.QRCode()
                    qr.add_data(value)
                    try:
                        qr.print_ascii()
                    except UnicodeEncodeError:
                        print("\n".join("".join("##" if bit else "  " for bit in row) for row in qr.get_matrix()))
                    print(self.text("使用哔哩哔哩 App 扫码并确认，Ctrl+C 取消。",
                                    "Scan with the Bilibili app and confirm. Press Ctrl+C to cancel.",
                                    "使用嗶哩嗶哩 App 掃描並確認，Ctrl+C 取消。"))
                elif event == "scanned" and last_status != event:
                    print(self.text("已扫码，请在手机上确认。", "Scanned. Confirm on your phone.", "已掃碼，請在手機上確認。"))
                elif event == "success":
                    apply_login(session, value)
                    print(self.text("登录成功。", "Signed in.", "登入成功。"))
                    if remember:
                        save_login(value)
                    return
                elif event == "expired":
                    self.showwarning(message=self.text("二维码已过期。", "The QR code expired.", "QR Code 已過期。"))
                    return
                elif event == "error":
                    self.showwarning(message=self.text("扫码登录失败。", "QR sign-in failed.", "掃碼登入失敗。"))
                    return
                last_status = event
        finally:
            cancelled.set()
