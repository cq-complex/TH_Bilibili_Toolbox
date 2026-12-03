"""Toolbox system tools."""

import tkinter
from tkinter import DISABLED, INSERT, Label
from webbrowser import open as wopen

from . import app_runtime as rt
from .app_text import about_texts, window_titles
from .home_ui import QUIT_PROMPTS


def check_integrity() -> None:
    check_labels = [
        {
            "rq": {True: "已安装", False: "未安装，程序无法正常运行！"},
            "pgl": {True: "存在", False: "不存在，繁体中文下无法无缝转换文本"},
            "ue": {True: "存在", False: "不存在，查询用户时无彩蛋。"},
            "init": {
                True: "存在且合法",
                False: "不存在或不合法，将使用系统默认语言。",
            },
            "log": {True: "存在", False: "不存在，程序内无法查看更新日志。"},
            "frn": {True: "存在", False: "不存在，程序无法正常运行！"},
            "avbv": {True: "存在", False: "不存在，无法使用av、bv转换功能。"},
        },
        {
            "rq": {
                True: "Installed",
                False: "Not installed, the program cannot run properly!",
            },
            "pgl": {
                True: "Installed",
                False: "Not existing, text cannot be seamlessly converted to traditional Chinese",
            },
            "ue": {True: "Exists", False: "Not existing"},
            "init": {
                True: "Exists and valid",
                False: "Missing or invalid; the system default language will be used.",
            },
            "log": {
                True: "Exists",
                False: "Not existing, unable to view update logs within the program.",
            },
            "frn": {
                True: "Exists",
                False: "Not existing, the program cannot run properly!",
            },
            "avbv": {
                True: "Exists",
                False: "Not existing. Cannot use the AV ID and BV ID conversion functions.",
            },
        },
        {
            "rq": {True: "已安裝", False: "未安裝，程式無法正常執行！"},
            "pgl": {True: "已安裝", False: "不存在，繁體中文下無法無縫轉換文字"},
            "ue": {True: "存在", False: "不存在，查詢使用者時無彩蛋。"},
            "init": {
                True: "存在且合法",
                False: "不存在或不合法，將使用系統預設語言。",
            },
            "log": {True: "存在", False: "不存在，程式內無法查看更新日誌。"},
            "frn": {True: "存在", False: "不存在，程式無法正常執行！"},
            "avbv": {True: "存在", False: "不存在，無法使用 av、bv 轉換功能。"},
        },
        {
            "rq": {
                True: "Installed",
                False: "Not installed, the program cannot run properly!",
            },
            "pgl": {
                True: "Installed",
                False: "Not existing, text cannot be seamlessly converted to traditional Chinese",
            },
            "ue": {True: "Exists", False: "Not existing"},
            "init": {
                True: "Exists and valid",
                False: "Missing or invalid; the system default language will be used.",
            },
            "log": {
                True: "Exists",
                False: "Not existing, unable to view update logs within the program.",
            },
            "frn": {
                True: "Exists",
                False: "Not existing, the program cannot run properly!",
            },
            "avbv": {
                True: "Exists",
                False: "Not existing. Cannot use the AV ID and BV ID conversion functions.",
            },
        },
        {
            "rq": {
                True: "Installed",
                False: "Not installed, the program cannot run properly!",
            },
            "pgl": {
                True: "Installed",
                False: "Not existing, text cannot be seamlessly converted to traditional Chinese",
            },
            "ue": {True: "Exists", False: "Not existing"},
            "init": {
                True: "Exists and valid",
                False: "Missing or invalid; the system default language will be used.",
            },
            "log": {
                True: "Exists",
                False: "Not existing, unable to view update logs within the program.",
            },
            "frn": {
                True: "Exists",
                False: "Not existing, the program cannot run properly!",
            },
            "avbv": {
                True: "Exists",
                False: "Not existing. Cannot use the AV ID and BV ID conversion functions.",
            },
        },
        {
            "rq": {
                True: "Installed",
                False: "Not installed, the program cannot run properly!",
            },
            "pgl": {
                True: "Installed",
                False: "Not existing, text cannot be seamlessly converted to traditional Chinese",
            },
            "ue": {True: "Exists", False: "Not existing"},
            "init": {
                True: "Exists and valid",
                False: "Missing or invalid; the system default language will be used.",
            },
            "log": {
                True: "Exists",
                False: "Not existing, unable to view update logs within the program.",
            },
            "frn": {
                True: "Exists",
                False: "Not existing, the program cannot run properly!",
            },
            "avbv": {
                True: "Exists",
                False: "Not existing. Cannot use the AV ID and BV ID conversion functions.",
            },
        },
        {
            "rq": {
                True: "Installed",
                False: "Not installed, the program cannot run properly!",
            },
            "pgl": {
                True: "Installed",
                False: "Not existing, text cannot be seamlessly converted to traditional Chinese",
            },
            "ue": {True: "Exists", False: "Not existing"},
            "init": {
                True: "Exists and valid",
                False: "Missing or invalid; the system default language will be used.",
            },
            "log": {
                True: "Exists",
                False: "Not existing, unable to view update logs within the program.",
            },
            "frn": {
                True: "Exists",
                False: "Not existing, the program cannot run properly!",
            },
            "avbv": {
                True: "Exists",
                False: "Not existing. Cannot use the AV ID and BV ID conversion functions.",
            },
        },
        {
            "rq": {
                True: "Installed",
                False: "Not installed, the program cannot run properly!",
            },
            "pgl": {
                True: "Installed",
                False: "Not existing, text cannot be seamlessly converted to traditional Chinese",
            },
            "ue": {True: "Exists", False: "Not existing"},
            "init": {
                True: "Exists and valid",
                False: "Missing or invalid; the system default language will be used.",
            },
            "log": {
                True: "Exists",
                False: "Not existing, unable to view update logs within the program.",
            },
            "frn": {
                True: "Exists",
                False: "Not existing, the program cannot run properly!",
            },
            "avbv": {
                True: "Exists",
                False: "Not existing. Cannot use the AV ID and BV ID conversion functions.",
            },
        },
        {
            "rq": {
                True: "Installed",
                False: "Not installed, the program cannot run properly!",
            },
            "pgl": {
                True: "Installed",
                False: "Not existing, text cannot be seamlessly converted to traditional Chinese",
            },
            "ue": {True: "Exists", False: "Not existing"},
            "init": {
                True: "Exists and valid",
                False: "Missing or invalid; the system default language will be used.",
            },
            "log": {
                True: "Exists",
                False: "Not existing, unable to view update logs within the program.",
            },
            "frn": {
                True: "Exists",
                False: "Not existing, the program cannot run properly!",
            },
            "avbv": {
                True: "Exists",
                False: "Not existing. Cannot use the AV ID and BV ID conversion functions.",
            },
        },
        {
            "rq": {
                True: "Installed",
                False: "Not installed, the program cannot run properly!",
            },
            "pgl": {
                True: "Installed",
                False: "Not existing, text cannot be seamlessly converted to traditional Chinese",
            },
            "ue": {True: "Exists", False: "Not existing"},
            "init": {
                True: "Exists and valid",
                False: "Missing or invalid; the system default language will be used.",
            },
            "log": {
                True: "Exists",
                False: "Not existing, unable to view update logs within the program.",
            },
            "frn": {
                True: "Exists",
                False: "Not existing, the program cannot run properly!",
            },
            "avbv": {
                True: "Exists",
                False: "Not existing. Cannot use the AV ID and BV ID conversion functions.",
            },
        },
        {
            "rq": {
                True: "Installed",
                False: "Not installed, the program cannot run properly!",
            },
            "pgl": {
                True: "Installed",
                False: "Not existing, text cannot be seamlessly converted to traditional Chinese",
            },
            "ue": {True: "Exists", False: "Not existing"},
            "init": {
                True: "Exists and valid",
                False: "Missing or invalid; the system default language will be used.",
            },
            "log": {
                True: "Exists",
                False: "Not existing, unable to view update logs within the program.",
            },
            "frn": {
                True: "Exists",
                False: "Not existing, the program cannot run properly!",
            },
            "avbv": {
                True: "Exists",
                False: "Not existing. Cannot use the AV ID and BV ID conversion functions.",
            },
        },
        {
            "rq": {
                True: "Installed",
                False: "Not installed, the program cannot run properly!",
            },
            "pgl": {
                True: "Installed",
                False: "Not existing, text cannot be seamlessly converted to traditional Chinese",
            },
            "ue": {True: "Exists", False: "Not existing"},
            "init": {
                True: "Exists and valid",
                False: "Missing or invalid; the system default language will be used.",
            },
            "log": {
                True: "Exists",
                False: "Not existing, unable to view update logs within the program.",
            },
            "frn": {
                True: "Exists",
                False: "Not existing, the program cannot run properly!",
            },
            "avbv": {
                True: "Exists",
                False: "Not existing. Cannot use the AV ID and BV ID conversion functions.",
            },
        },
        {
            "rq": {
                True: "Installed",
                False: "Not installed, the program cannot run properly!",
            },
            "pgl": {
                True: "Installed",
                False: "Not existing, text cannot be seamlessly converted to traditional Chinese",
            },
            "ue": {True: "Exists", False: "Not existing"},
            "init": {
                True: "Exists and valid",
                False: "Missing or invalid; the system default language will be used.",
            },
            "log": {
                True: "Exists",
                False: "Not existing, unable to view update logs within the program.",
            },
            "frn": {
                True: "Exists",
                False: "Not existing, the program cannot run properly!",
            },
            "avbv": {
                True: "Exists",
                False: "Not existing. Cannot use the AV ID and BV ID conversion functions.",
            },
        },
    ]
    title = [
        [
            "requests模块：\t",
            "OpenCC模块：\t",
            "UsersEgg.py：\t",
            "initialize.txt：\t",
            "lognew.py：\t",
            "foreign.py：\t",
            "avbv.py：\t",
        ],
        [
            "requests Module: \t",
            "OpenCC Module: \t",
            "UsersEgg.py: \t",
            "initialize.txt: \t",
            "lognew.py: \t",
            "foreign.py: \t",
            "avbv.py: \t",
        ],
        [
            "requests模块：\t",
            "OpenCC模块：\t",
            "UsersEgg.py：\t",
            "initialize.txt：\t",
            "lognew.py：\t",
            "foreign.py：\t",
            "avbv.py：\t",
        ],
        [
            "requests Module: \t",
            "OpenCC Module: \t",
            "UsersEgg.py: \t",
            "initialize.txt: \t",
            "lognew.py: \t",
            "foreign.py: \t",
            "avbv.py: \t",
        ],
        [
            "requests Module: \t",
            "OpenCC Module: \t",
            "UsersEgg.py: \t",
            "initialize.txt: \t",
            "lognew.py: \t",
            "foreign.py: \t",
            "avbv.py: \t",
        ],
        [
            "requests Module: \t",
            "OpenCC Module: \t",
            "UsersEgg.py: \t",
            "initialize.txt: \t",
            "lognew.py: \t",
            "foreign.py: \t",
            "avbv.py: \t",
        ],
        [
            "requests Module: \t",
            "OpenCC Module: \t",
            "UsersEgg.py: \t",
            "initialize.txt: \t",
            "lognew.py: \t",
            "foreign.py: \t",
            "avbv.py: \t",
        ],
        [
            "requests Module: \t",
            "OpenCC Module: \t",
            "UsersEgg.py: \t",
            "initialize.txt: \t",
            "lognew.py: \t",
            "foreign.py: \t",
            "avbv.py: \t",
        ],
        [
            "requests Module: \t",
            "OpenCC Module: \t",
            "UsersEgg.py: \t",
            "initialize.txt: \t",
            "lognew.py: \t",
            "foreign.py: \t",
            "avbv.py: \t",
        ],
        [
            "requests Module: \t",
            "OpenCC Module: \t",
            "UsersEgg.py: \t",
            "initialize.txt: \t",
            "lognew.py: \t",
            "foreign.py: \t",
            "avbv.py: \t",
        ],
        [
            "requests Module: \t",
            "OpenCC Module: \t",
            "UsersEgg.py: \t",
            "initialize.txt: \t",
            "lognew.py: \t",
            "foreign.py: \t",
            "avbv.py: \t",
        ],
        [
            "requests Module: \t",
            "OpenCC Module: \t",
            "UsersEgg.py: \t",
            "initialize.txt: \t",
            "lognew.py: \t",
            "foreign.py: \t",
            "avbv.py: \t",
        ],
        [
            "requests Module: \t",
            "OpenCC Module: \t",
            "UsersEgg.py: \t",
            "initialize.txt: \t",
            "lognew.py: \t",
            "foreign.py: \t",
            "avbv.py: \t",
        ],
    ]
    if rt.console is not None:
        flags = (rt.requests_available, rt.opencc_available, rt.egg_available, rt.init_file_exists,
                 not rt.log_error, rt.foreign_available, rt.avbv_available)
        keys = ("rq", "pgl", "ue", "init", "log", "frn", "avbv")
        for label, key, flag in zip(title[rt.lang], keys, flags):
            rt.showinfo(message=f"{label}{check_labels[rt.lang][key][bool(flag)]}")
        return

    check = tkinter.Toplevel(rt.loading_window)
    check.title(rt.window_title)
    check.iconbitmap(rt.icon_file)
    titll = [Label(check, text=q, font=(rt.font_family, 12), fg="black") for q in title[rt.lang]]
    row = 0
    for i in titll:
        i.grid(row=row, column=0)
        row += 1
    Label(
        check,
        text=check_labels[rt.lang]["rq"][rt.requests_available],
        font=(rt.font_family, 12),
        fg="black" if rt.requests_available else "red",
    ).grid(row=0, column=1)
    Label(
        check,
        text=check_labels[rt.lang]["pgl"][bool(rt.opencc_available)],
        font=(rt.font_family, 12),
        fg="black" if rt.opencc_available else "purple" if rt.lang != 2 else "orange",
    ).grid(row=1, column=1)
    Label(
        check,
        text=check_labels[rt.lang]["ue"][rt.egg_available],
        font=(rt.font_family, 12),
        fg="black" if rt.egg_available else "purple",
    ).grid(row=2, column=1)
    Label(
        check,
        text=check_labels[rt.lang]["init"][bool(rt.init_file_exists)],
        font=(rt.font_family, 12),
        fg="black" if rt.init_file_exists else "purple",
    ).grid(row=3, column=1)
    Label(
        check,
        text=check_labels[rt.lang]["log"][not bool(rt.log_error)],
        font=(rt.font_family, 12),
        fg="black" if not rt.log_error else "purple",
    ).grid(row=4, column=1)
    Label(
        check,
        text=check_labels[rt.lang]["frn"][rt.foreign_available],
        font=(rt.font_family, 12),
        fg="black" if rt.foreign_available else "red",
    ).grid(row=5, column=1)
    Label(
        check,
        text=check_labels[rt.lang]["avbv"][rt.avbv_available],
        font=(rt.font_family, 12),
        fg="black" if rt.avbv_available else "orange",
    ).grid(row=6, column=1)


def about_program() -> None:  # 关于此程序
    rt.outsmall()
    widget = rt.output_text
    if rt.console is not None:
        widget.insert(INSERT, about_texts[rt.lang])
        widget.configure(state=DISABLED)
        return
    before, url, after = about_texts[rt.lang].partition(rt.GITHUB_PROJECT_URL)
    widget.insert(INSERT, before)
    widget.insert(INSERT, url, ("github_project",))
    widget.insert(INSERT, after)
    widget.tag_configure("github_project", foreground="#0a58ca", underline=True)
    widget.tag_bind("github_project", "<Button-1>", lambda event: wopen(rt.GITHUB_PROJECT_URL))
    widget.tag_bind("github_project", "<Enter>", lambda event: widget.configure(cursor="hand2"))
    widget.tag_bind("github_project", "<Leave>", lambda event: widget.configure(cursor=""))
    widget.configure(state=DISABLED)


def view_changelog() -> None:  # 更新日志
    if rt.log_error == 0:
        rt.outpt()
        rt.output_text.insert(INSERT, rt.dll[rt.lang])
        rt.output_text.configure(state=DISABLED)
    else:
        rt.showwarning(title=rt.window_title, message=rt.foreign.logmissing[rt.lang])


def refresh_home() -> None:
    rt.current_menu = rt.menu_items[rt.lang]
    rt.window_title = window_titles[rt.lang]
    if rt.font_variant >= 0:
        from .settings_ui import resolve_preset_font

        rt.font_family = resolve_preset_font(rt.get_font_family(rt.lang, rt.font_variant))
    rt.default_font = (rt.font_family, rt.FONT_SIZE_MEDIUM)
    if rt.console is not None:
        rt.console.language = rt.lang
        return
    rt.loading_window.title(rt.window_title)
    rt.home.refresh(rt.lang, rt.window_title[:-len(rt.version)].rstrip(), rt.current_menu, rt.default_font)


def change_language() -> None:  # 更改语言
    from .settings_ui import choose_language

    choose_language()


def change_font() -> None:  # 更改字体
    from .settings_ui import choose_font

    choose_font()


def quit_program() -> None:  # 退出
    confirm_quit = rt.askokcancel(title=rt.window_title, message=QUIT_PROMPTS[rt.lang], parent=rt.loading_window)
    if confirm_quit:
        if rt.foreign_available:
            rt.showinfo(title=rt.window_title, message=rt.foreign.thank[rt.lang], parent=rt.loading_window)
        if rt.console is not None:
            rt.console.running = False
            return
        rt.loading_window.destroy()
        rt.loading_window = None
