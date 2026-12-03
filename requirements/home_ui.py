"""Localized layout for the toolbox home window."""

import tkinter as tk
from tkinter import ttk

from .settings_text import SETTINGS


LANGUAGE_NAMES = (
    "简体中文", "English", "繁體中文", "日本語", "Deutsch", "Français",
    "ไทย", "한국어", "Русский", "Tiếng Việt", "Português", "Español", "Bahasa Indonesia",
)
GROUPS = (
    (1, 2, 3, 4, 5, 14, 15, 16),
    (8, 9, 10, 11, 12, 13, 17, 18),
    ("login", "login2", "lu", "luop", 19),
    (6, 7, "locate", "check"),
)
TAB_NAMES = (
    ("信息查询", "内容与发现", "账号", "工具"),
    ("Lookups", "Discover", "Account", "Tools"),
    ("資訊查詢", "內容探索", "帳號", "工具"),
    ("情報検索", "コンテンツ", "アカウント", "ツール"),
    ("Abfragen", "Entdecken", "Konto", "Werkzeuge"),
    ("Recherches", "Découvrir", "Compte", "Outils"),
    ("ค้นหาข้อมูล", "สำรวจ", "บัญชี", "เครื่องมือ"),
    ("정보 조회", "콘텐츠", "계정", "도구"),
    ("Сведения", "Контент", "Аккаунт", "Инструменты"),
    ("Tra cứu", "Khám phá", "Tài khoản", "Công cụ"),
    ("Consultas", "Explorar", "Conta", "Ferramentas"),
    ("Consultas", "Explorar", "Cuenta", "Herramientas"),
    ("Pencarian", "Jelajahi", "Akun", "Alat"),
)
NICKNAME_REMOVAL = (
    "“查询昵称是否可用”将在 1.1.0 版本彻底移除。",
    "The nickname availability checker will be removed in version 1.1.0.",
    "「查詢暱稱是否可用」將在 1.1.0 版本完全移除。",
    "ニックネームの使用可否を確認する機能はバージョン 1.1.0 で廃止されます。",
    "Die Prüfung der Spitznamen-Verfügbarkeit wird in Version 1.1.0 entfernt.",
    "La vérification de la disponibilité d’un pseudonyme sera supprimée dans la version 1.1.0.",
    "ฟังก์ชันตรวจสอบชื่อเล่นจะถูกนำออกในเวอร์ชัน 1.1.0",
    "닉네임 사용 가능 여부 확인 기능은 1.1.0 버전에서 제거됩니다.",
    "Проверка доступности никнейма будет удалена в версии 1.1.0.",
    "Tính năng kiểm tra biệt danh khả dụng sẽ bị xóa trong phiên bản 1.1.0.",
    "A verificação de disponibilidade da alcunha será removida na versão 1.1.0.",
    "La comprobación de disponibilidad de apodos se eliminará en la versión 1.1.0.",
    "Pemeriksa ketersediaan nama panggilan akan dihapus pada versi 1.1.0.",
)
QUIT_PROMPTS = (
    "是否退出？", "Quit the toolbox?", "是否離開？", "終了しますか？",
    "Werkzeugkasten beenden?", "Quitter la boîte à outils ?", "ออกจากโปรแกรมหรือไม่",
    "도구 상자를 종료할까요?", "Выйти из программы?", "Thoát khỏi hộp công cụ?",
    "Sair da caixa de ferramentas?", "¿Salir de la caja de herramientas?",
    "Keluar dari kotak alat?",
)
COMMENT_OPTIONS = (
    ("排序方式\n0：点赞数\n1：回复数\n2：时间", "请输入页码，每页 15 条（默认为 1）。", "暂无评论"),
    ("Sort by\n0: Likes\n1: Replies\n2: Time", "Enter a page number (15 per page, default: 1).", "No comments"),
    ("排序方式\n0：按讚數\n1：回覆數\n2：時間", "請輸入頁碼，每頁 15 則（預設為 1）。", "暫無留言"),
    ("並び順\n0：いいね数\n1：返信数\n2：日時", "ページ番号を入力してください（15 件ずつ、既定値は 1）。", "コメントはありません"),
    ("Sortierung\n0: Likes\n1: Antworten\n2: Zeit", "Seitennummer eingeben (15 pro Seite, Standard: 1).", "Keine Kommentare"),
    ("Tri\n0 : J’aime\n1 : Réponses\n2 : Date", "Saisissez un numéro de page (15 par page, défaut : 1).", "Aucun commentaire"),
    ("เรียงตาม\n0: ยอดถูกใจ\n1: การตอบกลับ\n2: เวลา", "ระบุเลขหน้า (15 รายการต่อหน้า ค่าเริ่มต้น 1)", "ไม่มีความคิดเห็น"),
    ("정렬\n0: 좋아요\n1: 답글\n2: 시간", "페이지 번호를 입력하세요(페이지당 15개, 기본값 1).", "댓글이 없습니다"),
    ("Сортировка\n0: Отметки «Нравится»\n1: Ответы\n2: Дата", "Введите номер страницы (15 на странице, по умолчанию 1).", "Нет комментариев"),
    ("Sắp xếp\n0: Lượt thích\n1: Phản hồi\n2: Thời gian", "Nhập số trang (15 mỗi trang, mặc định 1).", "Chưa có bình luận"),
    ("Ordenar por\n0: Gostos\n1: Respostas\n2: Data", "Introduza o número da página (15 por página, predefinição: 1).", "Sem comentários"),
    ("Ordenar por\n0: Me gusta\n1: Respuestas\n2: Fecha", "Introduce el número de página (15 por página, valor predeterminado: 1).", "No hay comentarios"),
    ("Urutkan\n0: Suka\n1: Balasan\n2: Waktu", "Masukkan nomor halaman (15 per halaman, bawaan: 1).", "Tidak ada komentar"),
)


class HomeView:
    def __init__(self, root, scale, version):
        self.root = root
        self.scale = scale
        self.version = version
        self.style = ttk.Style(root)
        self.frame = ttk.Frame(root, padding=self.px(20))
        self.frame.pack(fill="both", expand=True)
        header = ttk.Frame(self.frame)
        header.pack(fill="x", pady=(0, self.px(14)))
        self.title = ttk.Label(header)
        self.title.pack(side="left")
        self.badge = ttk.Label(header, text=version, foreground="#325ca8")
        self.badge.pack(side="right", padx=(self.px(12), 0))
        self.tabs = ttk.Notebook(self.frame)
        self.tabs.pack(fill="both", expand=True)
        self.pages = []
        self.buttons = {}
        for keys in GROUPS:
            page = ttk.Frame(self.tabs, padding=self.px(10))
            self.tabs.add(page)
            self.pages.append(page)
            for column in range(2):
                page.columnconfigure(column, weight=1, uniform="tools", minsize=self.px(245))
            for index, key in enumerate(keys):
                button = tk.Button(page, anchor="w", justify="left", takefocus=True,
                                   wraplength=self.px(210), padx=self.px(10), pady=self.px(8))
                button.grid(row=index // 2, column=index % 2, sticky="nsew",
                            padx=self.px(5), pady=self.px(5))
                self.buttons[key] = button
        footer = ttk.Frame(self.frame)
        footer.pack(fill="x", pady=(self.px(14), 0))
        self.settings = ttk.Button(footer, style="Home.Footer.TButton", takefocus=True)
        self.settings.pack(side="left")
        self.buttons["cc"] = ttk.Button(footer, style="Home.Footer.TButton", takefocus=True)
        self.buttons["cc"].pack(side="right")
        self.tabs.enable_traversal()

    def px(self, value):
        return max(1, round(value * self.scale))

    def refresh(self, language, title, menu, font):
        from .settings_ui import show_settings

        self.title.configure(text=title, font=(font[0], 19, "bold"))
        self.badge.configure(font=font)
        self.style.configure("Home.Footer.TButton", font=font)
        self.style.configure("TNotebook.Tab", font=font, padding=(self.px(12), self.px(6)))
        self.settings.configure(text=SETTINGS[language].title, command=show_settings)
        for page, label in zip(self.pages, TAB_NAMES[language]):
            self.tabs.tab(page, text=label)
        for key, button in self.buttons.items():
            label, callback = menu[key]
            button.configure(text=label, command=callback)
            if isinstance(button, tk.Button):
                button.configure(font=font)
        self.root.update_idletasks()
        self.root.minsize(self.frame.winfo_reqwidth(), self.frame.winfo_reqheight())
