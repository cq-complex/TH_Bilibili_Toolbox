"""Settings menus, font selection, and confirmed local data cleanup."""

import time
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, font, ttk
from tkinter.scrolledtext import ScrolledText

from . import app_runtime as rt, user_data
from .home_ui import LANGUAGE_NAMES
from .settings_text import SETTINGS


CONFIRM_DELAY = 5
SETTINGS_KEYS = ("lang", "font", "ab", "lg")


def _dialog(title):
    window = tk.Toplevel(rt.loading_window)
    window.transient(rt.loading_window)
    window.title(title)
    window.bind("<Escape>", lambda event: window.destroy())
    panel = ttk.Frame(window, padding=rt.home.px(16))
    panel.pack(fill="both", expand=True)
    return window, panel


def _wait(window, focus, on_visible=None):
    window.update_idletasks()
    try:
        if not window.winfo_viewable():
            window.wait_visibility()
    except tk.TclError:
        if window.winfo_exists():
            raise
        return
    window.grab_set()
    focus.focus_set()
    if on_visible is not None:
        on_visible()
    rt.loading_window.wait_window(window)


def _button(parent, text, command, **options):
    return tk.Button(parent, text=text, command=command, font=rt.default_font, **options)


def show_settings():
    strings = SETTINGS[rt.lang]
    actions = [rt.current_menu[key] for key in SETTINGS_KEYS]
    actions.append((strings.clear, clear_all_data))
    if rt.console is not None:
        rt.console.menu(strings.title, actions, once=True)
        return
    window, panel = _dialog(strings.title)

    def open_action(callback):
        window.destroy()
        callback()

    for label, action in actions:
        _button(panel, label, lambda callback=action: open_action(callback)).pack(fill="x", pady=3)
    close = _button(panel, strings.cancel, window.destroy)
    close.pack(anchor="e", pady=(10, 0))
    _wait(window, close)


def _refresh_and_save(**changes):
    from .system_tools import refresh_home

    refresh_home()
    preferences = user_data.load_preferences()
    preferences.update(changes)
    if "font_variant" in changes and changes["font_variant"] != -1:
        preferences.pop("custom_font", None)
    try:
        user_data.save_preferences(preferences)
    except OSError as error:
        rt.showwarning(title=SETTINGS[rt.lang].title, message=str(error))


def choose_language():
    def select(index):
        rt.lang = index
        _refresh_and_save(language=index)

    title = rt.current_menu["lang"][0]
    if rt.console is not None:
        rt.console.menu(title, [(name, lambda i=index: select(i))
                               for index, name in enumerate(LANGUAGE_NAMES)], once=True)
        return
    window, panel = _dialog(title)
    for column in range(3):
        panel.columnconfigure(column, weight=1, uniform="language")

    def apply(index):
        window.destroy()
        select(index)

    for index, name in enumerate(LANGUAGE_NAMES):
        label = f"✓ {name}" if index == rt.lang else name
        _button(panel, label, lambda i=index: apply(i)).grid(
            row=index // 3, column=index % 3, sticky="ew", padx=3, pady=3,
        )
    close = _button(panel, SETTINGS[rt.lang].cancel, window.destroy)
    close.grid(row=5, column=0, columnspan=3, sticky="e", pady=(10, 0))
    _wait(window, close)


def _installed_families(root):
    return sorted(set(font.families(root)), key=str.casefold)


def _matching_family(requested, installed):
    return installed.get(requested.casefold()) or installed.get(requested.removesuffix(" Regular").casefold())


def choose_font():
    strings = SETTINGS[rt.lang]
    title = rt.current_menu["font"][0]
    if rt.console is not None:
        rt.showinfo(title=title, message=strings.terminal_font)
        return
    if not rt.foreign_available:
        return
    window, panel = _dialog(title)
    families = _installed_families(window)
    installed = {name.casefold(): name for name in families}
    *presets, custom = rt.foreign.font_options[rt.lang]

    def apply_preset(index):
        rt.font_variant = index
        window.destroy()
        _refresh_and_save(font_variant=index)

    for index, label in enumerate(presets):
        requested = rt.get_font_family(rt.lang, index)
        available = _matching_family(requested, installed)
        if index == rt.font_variant:
            label = f"✓ {label}"
        text = f"{label}\n{available or requested}"
        if not available:
            text += f" · {strings.missing}"
        _button(panel, text, lambda i=index: apply_preset(i),
                state=tk.NORMAL if available else tk.DISABLED).pack(fill="x", pady=3)

    def open_custom():
        window.destroy()
        _custom_font(custom, families)

    label = f"✓ {custom}" if rt.font_variant == -1 else custom
    _button(panel, label, open_custom).pack(fill="x", pady=3)
    close = _button(panel, strings.cancel, window.destroy)
    close.pack(anchor="e", pady=(10, 0))
    _wait(window, close)


def resolve_preset_font(family):
    root = rt.loading_window
    if root is None or rt.console is not None:
        return family
    installed = {name.casefold(): name for name in _installed_families(root)}
    return _matching_family(family, installed) or family


def _custom_font(title, families):
    strings = SETTINGS[rt.lang]
    window, panel = _dialog(title)
    ttk.Label(panel, text=strings.search, font=rt.default_font).pack(anchor="w")
    search = tk.StringVar(window)
    entry = tk.Entry(panel, textvariable=search, font=rt.default_font)
    entry.pack(fill="x", pady=(3, 8))
    listing = ttk.Frame(panel)
    listing.pack(fill="both", expand=True)
    choices = tk.Listbox(listing, exportselection=False, height=12, width=46, font=rt.default_font)
    scrollbar = ttk.Scrollbar(listing, command=choices.yview)
    choices.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")
    choices.pack(side="left", fill="both", expand=True)
    preview = font.Font(root=window, family=rt.font_family, size=rt.FONT_SIZE_XLARGE)
    sample = f"{strings.preview} · {LANGUAGE_NAMES[rt.lang]}\nAa Bb Cc 0123456789"
    tk.Label(panel, text=sample, font=preview, wraplength=rt.home.px(380),
             justify="left").pack(fill="x", pady=8)
    selected = tk.StringVar(window)
    ttk.Label(panel, textvariable=selected, font=rt.default_font).pack(anchor="w")
    footer = ttk.Frame(panel)
    footer.pack(fill="x", pady=(8, 0))

    def apply():
        indices = choices.curselection()
        if not indices:
            return
        rt.font_variant, rt.font_family = -1, choices.get(indices[0])
        window.destroy()
        _refresh_and_save(font_variant=-1, custom_font=rt.font_family)

    apply_button = _button(footer, strings.apply, apply, state=tk.DISABLED)
    apply_button.pack(side="right", padx=(5, 0))
    _button(footer, strings.cancel, window.destroy).pack(side="right")

    def select(_event=None):
        indices = choices.curselection()
        family = choices.get(indices[0]) if indices else ""
        selected.set(family)
        apply_button.configure(state=tk.NORMAL if family else tk.DISABLED)
        preview.configure(family=family or rt.font_family)

    def filter_families(*_args):
        previous = selected.get() or rt.font_family
        query = search.get().strip().casefold()
        filtered = [name for name in families if query in name.casefold()]
        choices.delete(0, tk.END)
        if filtered:
            choices.insert(tk.END, *filtered)
        if previous in filtered:
            index = filtered.index(previous)
            choices.selection_set(index)
            choices.see(index)
        select()

    choices.bind("<<ListboxSelect>>", select)
    search.trace_add("write", filter_families)
    filter_families()
    _wait(window, entry)


def _confirm_clear(strings, stage, extra_folders):
    window, panel = _dialog(strings.clear)
    ttk.Label(panel, text=f"{strings.confirm} ({stage}/3)", font=(rt.font_family, 13, "bold")).pack(anchor="w")
    ttk.Label(panel, text=strings.scope, font=rt.default_font,
              wraplength=rt.home.px(495)).pack(anchor="w", pady=(8, 12))
    if stage == 1:
        paths = ScrolledText(panel, height=8, width=64, font=rt.default_font, wrap="char")
        paths.pack(fill="both", expand=True)

        def render_paths():
            found, errors = user_data.find_data(extra_folders)
            lines = [str(path) for path in found]
            if errors:
                lines.extend((strings.failed, *(str(path) for path, _ in errors)))
            paths.configure(state="normal")
            paths.delete("1.0", "end")
            paths.insert("1.0", "\n".join(lines) or "—")
            paths.configure(state="disabled")

        def add_folder():
            folder = filedialog.askdirectory(parent=window, mustexist=True, title=strings.add_folder)
            if folder:
                extra_folders.add(Path(folder))
                render_paths()

        _button(panel, strings.add_folder, add_folder).pack(anchor="w", pady=(6, 0))
        render_paths()
    footer = ttk.Frame(panel)
    footer.pack(fill="x", pady=(12, 0))
    accepted = False
    timer = None

    def close():
        if timer is not None:
            window.after_cancel(timer)
        window.destroy()

    def confirm():
        nonlocal accepted
        accepted = True
        close()

    window.protocol("WM_DELETE_WINDOW", close)
    window.bind("<Escape>", lambda event: close())
    yes = _button(footer, strings.confirm, confirm, state=tk.DISABLED)
    yes.pack(side="right", padx=(6, 0))
    cancel = _button(footer, strings.cancel, close)
    cancel.pack(side="right")

    def countdown(remaining):
        nonlocal timer
        if remaining > 0:
            yes.configure(text=f"{strings.confirm} ({remaining}s)")
            timer = window.after(1000, countdown, remaining - 1)
        else:
            timer = None
            yes.configure(text=strings.confirm, state=tk.NORMAL)

    _wait(window, cancel, lambda: countdown(CONFIRM_DELAY))
    return accepted


def clear_all_data():
    from .system_tools import refresh_home

    strings = SETTINGS[rt.lang]
    extra_folders = set()
    if rt.console is not None:
        while folder := rt.askstring(prompt=f"{strings.add_folder} ({strings.cancel}: :back)"):
            extra_folders.add(Path(folder).expanduser().absolute())
        found, errors = user_data.find_data(extra_folders)
        print(strings.scope)
        for path in found:
            print(path)
        for path, error in errors:
            print(f"{path} — {error}")
        for stage in range(1, 4):
            time.sleep(CONFIRM_DELAY)
            if not rt.askokcancel(message=f"{strings.confirm} ({stage}/3)"):
                return
    else:
        for stage in range(1, 4):
            if not _confirm_clear(strings, stage, extra_folders):
                return
    removed, errors = user_data.clear_data(extra_folders)
    if rt.requests is not None:
        rt.requests.cookies.clear()
    rt.restore_settings(use_preferences=False)
    refresh_home()
    message = strings.done.format(count=removed)
    if errors:
        details = "\n".join(f"{path} — {error}" for path, error in errors)
        rt.showwarning(title=strings.clear, message=f"{message}\n\n{strings.failed}\n{details}")
    else:
        rt.showinfo(title=strings.clear, message=message)
