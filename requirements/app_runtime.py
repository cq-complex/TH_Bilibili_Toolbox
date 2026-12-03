"""Shared desktop state, resource paths, and application lifecycle."""

import ctypes
import locale
import os
import sys
import time
import tkinter
from pathlib import Path
from tkinter import Button, messagebox, simpledialog

from .bili_api import APIError, read_api_response
from .bili_auth import load_login
from .home_ui import HomeView, LANGUAGE_NAMES, NICKNAME_REMOVAL
from .user_data import load_preferences


version = "1.0.0-alpha.4"
GITHUB_PROJECT_URL = "https://github.com/cq-complex/TH_Bilibili_Toolbox"
LANG_CN, LANG_EN, LANG_TC, LANG_JP, LANG_DE, LANG_FR, LANG_TH, LANG_KO, LANG_RU, LANG_VI, LANG_PT, LANG_ES, LANG_ID = range(13)
LANG_DESCRIPTION = "\n" + "\n".join(f"{index}: {name}" for index, name in enumerate(LANGUAGE_NAMES))
FONT_SIZE_SMALL, FONT_SIZE_MEDIUM, FONT_SIZE_LARGE, FONT_SIZE_XLARGE = 9, 10, 11, 14
WINDOW_WIDE_WIDTH, WINDOW_NARROW_WIDTH = 140, 25
OUTPUT_WINDOW_HEIGHT, OUTPUT_WINDOW_WIDTH = 40, 140
LABEL_WINDOW_HEIGHT, LABEL_WINDOW_WIDTH = 200, 1200
TEXT_INPUT_WIDTH, TEXT_OUTPUT_WIDTH, TEXT_HEIGHT = 70, 70, 50
MAX_RETRIES = 2
lvid1 = [str(i) for i in range(-2, 10)]

RESOURCE_DIR = Path(__file__).resolve().parent
icon_file = str(RESOURCE_DIR / "icon.ico")
loading_window = None
home = None
console = None
output_window = None
output_text = None
dpi_scale = 1.0
lang = LANG_EN
font_variant = 0
font_family = "HarmonyOS Sans SC"
default_font = (font_family, FONT_SIZE_MEDIUM)
window_title = f"TH Bilibili Toolbox {version}"
init_file_exists = False
menu_items = ()
current_menu = {}

showinfo = messagebox.showinfo
showwarning = messagebox.showwarning
showerror = messagebox.showerror
askokcancel = messagebox.askokcancel
askstring = simpledialog.askstring
askinteger = simpledialog.askinteger
askfloat = simpledialog.askfloat

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
}

try:
    import requests as rq
except ImportError:
    rq = None
requests_available = rq is not None
requests = rq.Session() if requests_available else None

try:
    from . import foreign
except ImportError:
    foreign = None
foreign_available = foreign is not None

try:
    from . import trans
    to_traditional = trans.OpenCC("s2twp").convert
    to_traditional("测试")
except Exception:
    opencc_available = False

    def to_traditional(text):
        return text
else:
    opencc_available = True

try:
    from . import UsersEgg
except ImportError:
    UsersEgg = None
egg_available = UsersEgg is not None

try:
    from .avbv import av2bv, bv2av
except ImportError:
    avbv_available = False
else:
    avbv_available = True

try:
    from .lognew import dll
except ImportError:
    dll = ()
log_error = not dll


class BilibiliError(Exception):
    pass


class NicknameError(BilibiliError):
    pass


class SignError(BilibiliError):
    pass


class THBiliTools:
    def __init__(self, mode=1) -> None: ...


def initialize():
    """Create the Tk root once, without starting the event loop."""
    global loading_window, home, dpi_scale, menu_items
    if loading_window is not None:
        try:
            if loading_window.winfo_exists():
                return loading_window
        except tkinter.TclError:
            # A caller may have destroyed the previous Tk interpreter directly.
            pass

    from .menu_catalog import menu_items as configured_menu
    from .system_tools import quit_program, refresh_home

    configure_dpi_awareness()
    loading_window = tkinter.Tk()
    loading_window.iconbitmap(icon_file)
    loading_window.report_callback_exception = report_callback_error
    try:
        dpi_scale = loading_window.winfo_fpixels("1i") / 96.0
        loading_window.tk.call("tk", "scaling", 96.0 * dpi_scale / 72.0)
    except tkinter.TclError:
        dpi_scale = 1.0
    restore_settings()
    menu_items = configured_menu
    if requests_available:
        load_login(requests)
    else:
        showerror(title=window_title, message="缺少 requests 依赖 / The requests package is required", parent=loading_window)
    if not foreign_available:
        showerror(title=window_title, message="缺少语言文件 / The foreign.py language module is missing", parent=loading_window)
    home = HomeView(loading_window, dpi_scale, version)
    refresh_home()
    loading_window.protocol("WM_DELETE_WINDOW", quit_program)
    return loading_window


def read_font_setting():
    try:
        with (RESOURCE_DIR / "initialize.txt").open(encoding="utf-8") as settings:
            for line in settings:
                key, separator, value = line.partition("=")
                if separator and key.strip().lower() == "font":
                    variant = int(value.strip())
                    return (variant, True) if 0 <= variant <= 3 else (0, False)
    except (OSError, ValueError):
        pass
    return 0, False


def restore_settings(language=None, *, use_preferences=True):
    global lang, font_variant, font_family, init_file_exists
    settings = load_preferences() if use_preferences else {}
    saved_language = settings.get("language")
    if language is not None:
        lang = language
    elif type(saved_language) is int and 0 <= saved_language < len(LANGUAGE_NAMES):
        lang = saved_language
    else:
        lang = detect_system_language()
    font_variant, init_file_exists = read_font_setting()
    variant = settings.get("font_variant")
    custom = settings.get("custom_font")
    if type(variant) is int and 0 <= variant <= 3:
        font_variant = variant
    elif variant == -1 and isinstance(custom, str) and custom.strip():
        font_variant, font_family = -1, custom


def run():
    root = initialize()
    root.after_idle(lambda: showinfo(
        title=window_title, message=NICKNAME_REMOVAL[lang], parent=root,
    ))
    root.mainloop()


def run_console(language=None):
    """Run the shared feature catalog without creating Tk windows."""
    global console, menu_items
    from .console_ui import Terminal
    from .menu_catalog import menu_items as configured_menu
    from .settings_ui import show_settings
    from .settings_text import SETTINGS
    from .system_tools import refresh_home

    restore_settings(language)
    terminal = Terminal(lang)
    menu_items = configured_menu
    if requests_available:
        load_login(requests)
    dialog_names = ("askstring", "askinteger", "askfloat", "askokcancel", "showinfo", "showwarning", "showerror")
    previous_dialogs = {name: globals()[name] for name in dialog_names}
    for name in dialog_names:
        globals()[name] = getattr(terminal, name)
    console = terminal
    try:
        refresh_home()
        print(NICKNAME_REMOVAL[lang])
        print(terminal.text("输入 :back 可取消当前输入。", "Enter :back to cancel a prompt.", "輸入 :back 可取消目前的輸入。"))
        while terminal.running:
            actions = [action for key, action in current_menu.items()
                       if key not in ("lang", "font", "ab", "lg", "cc")]
            actions.extend(((SETTINGS[lang].title, show_settings), current_menu["cc"]))
            if not terminal.menu(window_title, actions, main=True):
                break
    except (EOFError, KeyboardInterrupt):
        print()
    finally:
        globals().update(previous_dialogs)
        console = None


def tool_menu(title, actions, *, side="top"):
    """Present a submenu with the same labels and callbacks in either mode."""
    if console is not None:
        console.menu(title, actions)
        return ()
    window = tkinter.Toplevel(loading_window)
    window.title(window_title)
    window.iconbitmap(icon_file)
    tkinter.Label(window, text=title, font=(font_family, 14), fg="purple").pack()
    buttons = tuple(Button(window, text=text, command=callback, font=default_font)
                    for text, callback in actions)
    for button in buttons:
        button.pack(side=side)
    return buttons
ok_button_labels = [
    "确定",
    "OK",
    "確定",
    "OK",
    "Okay",
    "D’accord",
    "ตกลง",
    "확인",
    "Хорошо",
    "Ok",
    "Ok",
    "De acuerdo",
    "OK",
]


def configure_dpi_awareness() -> None:
    """在创建 Tk 窗口前启用 Windows 的高 DPI 感知。"""
    if sys.platform != "win32":
        return
    try:
        # Per-monitor v2：窗口移动到不同缩放率的显示器时也能保持清晰。
        ctypes.windll.user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
    except Exception:
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(2)
        except Exception:
            try:
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass


def detect_system_language() -> int:
    """将系统区域语言映射为工具箱支持的语言编号。"""
    language_map = {
        "en": LANG_EN,
        "ja": 3, "de": 4, "fr": 5, "th": 6, "ko": 7,
        "ru": 8, "vi": 9, "pt": 10, "es": 11, "id": 12,
    }
    candidates = []
    try:
        locale_name = ctypes.create_unicode_buffer(85)
        if ctypes.windll.kernel32.GetUserDefaultLocaleName(locale_name, len(locale_name)):
            candidates.append(locale_name.value)
    except Exception:
        pass
    try:
        candidates.append(locale.getlocale()[0])
    except Exception:
        pass
    candidates.extend((os.environ.get("LANG"), os.environ.get("LANGUAGE")))
    for candidate in candidates:
        normalized = (candidate or "").lower().replace("-", "_")
        if normalized.startswith("zh"):
            return LANG_TC if any(marker in normalized for marker in ("tw", "hk", "mo", "hant")) else LANG_CN
        code = normalized.split("_")[0]
        if code in language_map:
            return language_map[code]
    return LANG_EN


def get_font_family(language, variant) -> str:
    """从语言插件读取字体，并兼容旧版插件使用的 ``fonts`` 名称。"""
    if not foreign_available:
        return "Simsun"
    font_sets = getattr(foreign, "font_family", getattr(foreign, "fonts", ()))
    try:
        return font_sets[language][variant]
    except (IndexError, KeyError, TypeError):
        return "Simsun"


def request_api(url, *, timeout=8, **kwargs):
    if not requests_available:
        raise APIError("缺少 requests 依赖 / The requests package is required")
    return requests.get(url, timeout=timeout, **kwargs)


def translated_api_message(code, fallback):
    if lang and foreign_available:
        translations = foreign.lang1.get(code)
        if translations and lang <= len(translations):
            return translations[lang - 1]
    return fallback


def report_callback_error(exc_type, error, traceback):
    if isinstance(error, (APIError, BilibiliError)):
        message = str(error)
    elif requests_available and isinstance(error, rq.exceptions.RequestException):
        response = error.response
        if response is not None:
            message = f"请求失败 / Request failed (HTTP {response.status_code})"
        else:
            message = "连接失败或请求超时 / Could not connect or the request timed out"
    elif isinstance(error, (KeyError, IndexError, TypeError)):
        tkinter.Tk.report_callback_exception(loading_window, exc_type, error, traceback)
        message = "功能遇到缺失或不兼容的数据 / Feature received missing or incompatible data"
    else:
        tkinter.Tk.report_callback_exception(loading_window, exc_type, error, traceback)
        return
    showwarning(title=window_title, message=message, parent=loading_window)


def outpt(ht=OUTPUT_WINDOW_HEIGHT, wd=OUTPUT_WINDOW_WIDTH) -> None:  # 大窗口
    global output_window, output_text
    if console is not None:
        from .console_ui import ConsoleOutput
        output_window = output_text = ConsoleOutput()
        return
    output_window = tkinter.Toplevel(loading_window)
    output_window.title(window_title)
    output_window.iconbitmap(icon_file)
    scrollbar_v = tkinter.Scrollbar(output_window)
    scrollbar_v.pack(side="right", fill="y")
    output_text = tkinter.Text(
        output_window, height=ht, width=wd, yscrollcommand=scrollbar_v.set, font=default_font
    )
    output_text.pack()
    scrollbar_v.config(command=output_text.yview)
    bcanc = Button(output_window, text=ok_button_labels[lang], command=output_window.destroy, font=default_font)
    bcanc.pack()
    """def close(ev):
        output_window.destroy()
    output_window.bind('<Escape>',close)"""


def write_to_file(filename, content):
    """将内容写入文件（追加模式）"""
    with open(filename, 'a', buffering=1) as f:  # buffering=1 启用行缓冲
        f.write(content + '\n')  # 写入内容并添加换行符


def outlabel(ht=200, wd=1200) -> None:  # 标签窗口
    global output_window
    output_window = tkinter.Toplevel(loading_window)
    output_window.title(window_title)
    output_window.iconbitmap(icon_file)
    output_window.geometry(f"{wd}x{ht}")


def time_convert(ts: float, mode=1) -> str:
    ymd = [0, 2, 3, 7]
    mdy = [1, 9]
    dmy = [4, 5, 6, 8, 10, 11, 12]
    if mode == 1:
        if lang in ymd:
            birthday = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(ts))
        elif lang in mdy:
            birthday = time.strftime("%m-%d-%Y %H:%M:%S", time.localtime(ts))
        elif lang in dmy:
            birthday = time.strftime("%d-%m-%Y %H:%M:%S", time.localtime(ts))
    elif mode == 2:
        if lang in ymd:
            birthday = time.strftime("%Y-%m-%d", time.localtime(ts))
        elif lang in mdy:
            birthday = time.strftime("%m-%d-%Y", time.localtime(ts))
        elif lang in dmy:
            birthday = time.strftime("%d-%m-%Y", time.localtime(ts))
    return birthday


def req(url: str, tries=MAX_RETRIES, headers=headers) -> tuple:
    for t in range(1, tries + 1):
        try:
            page = request_api(url, headers=headers)
        except Exception as e:
            if t < tries:
                pass
            else:
                error_text = str(e)
                error_msgs = [
                    f"请求尝试{t}次后仍然发生错误：{error_text}",
                    f"The request still failed after {t} attempts: {error_text}",
                    f"請求嘗試{t}次後仍然發生錯誤：{error_text}",
                    f"要求を {t} 回試行した後もエラーが発生しました： {error_text}",
                    f"Nach {t} Versuchen an der Anforderung trat immer noch ein Fehler auf: {error_text}",
                    f"Une erreur se produisait encore après {t} tentatives de requête : {error_text}",
                    f"ข้อผิดพลาดยังคงเกิดขึ้นหลังจาก {t} ครั้งของความพยายามที่คําขอ: {error_text}",
                    f"요청을 {t}번 시도한 후에도 오류가 계속 발생했습니다: {error_text}",
                    f"Ошибка по-прежнему возникала после {t} попыток выполнения запроса: {error_text}",
                    f"Vẫn xảy ra lỗi sau {t} lần thử yêu cầu: {error_text}",
                    f"Ainda ocorreu um erro após {t} vezes de tentativas na solicitação: {error_text}",
                    f"Todavía se ha producido un error después de {t} veces de intentos en la solicitud: {error_text}",
                    f"Kesalahan masih terjadi setelah {t} kali upaya permintaan: {error_text}",
                ]
                showwarning(title=window_title, message=error_msgs[lang])
                raise e
        else:
            return (read_api_response(page), t)


def outsmall():
    outpt(20, 140)
