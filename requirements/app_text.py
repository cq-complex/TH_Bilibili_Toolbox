"""Localized window titles and About text."""

from .app_runtime import GITHUB_PROJECT_URL, version


window_titles = [
    i + version
    for i in [
        "氚氢B站工具箱 ",
        "TH Bilibili Toolbox ",
        "氚氫B站工具箱 ",
        "TH Bilibiliツールボックス ",
        "TH Bilibili Werkzeugkasten ",
        "Boîte à outils TH bilibili ",
        "กล่องเครื่องมือ TH Bilibili ",
        "TH Bilibili 도구 상자 ",
        "Набор инструментов TH Bilibili ",
        "Hộp công cụ TH Bilibili ",
        "Caixa de Ferramentas TH Bilibili ",
        "La Caja de herramientas TH bilibili ",
        "TH Bilibili Kotak Alat ",
    ]
]

u_year, u_month, u_day = 2026, 3, 14
about_texts = [
    f"""程序开发：TriHydrogen
开发者B站首页：https://space.bilibili.com/347752309
开发者QQ：2311804153
QQ交流群：240742269
程序版本：{version}
更新日期：{u_year}年{u_month}月{u_day}日
Gitee项目地址：https://gitee.com/cq-complex/TH-Bilibili-Toolbox
GitHub项目地址：{GITHUB_PROJECT_URL}
API 提供鸣谢：SocialSisterYi""",
    f"""Program Developing: TriHydrogen
Developer's Bilibili home page: https://space.bilibili.com/347752309
Developer's QQ: 2311804153
Developer's QQ communicating group: 240742269
Program version: {version}
Update date: {u_month}/{u_day}/{u_year}
Gitee project address: https://gitee.com/cq-complex/TH-Bilibili-Toolbox
GitHub project address: {GITHUB_PROJECT_URL}
At present, all languages except Chinese Simplified, English and Chinese Traditional rely on mechanical translation. If there is any error, welcome to correct it!
If some functions expire, please tell me in time so that I will try to get them fixed as soon as possible!
Acknowledgement of providing API: SocialSisterYi""",
    f"""程式開發：TriHydrogen
開發者B站主頁：https://space.bilibili.com/347752309
開發者QQ：2311804153
QQ交流群：240742269
程式版本號：{version}
更新日期：{u_year}年{u_month}月{u_day}日
Gitee專案地址：https://gitee.com/cq-complex/TH-Bilibili-Toolbox
GitHub專案地址：{GITHUB_PROJECT_URL}
目前除簡體中文、英語、繁體中文之外的語言全部使用機械翻譯，如有錯誤，歡迎指正！
若有部分功能失效，請及時聯絡開發者，將會盡快盡力修復！
API提供鳴謝：SocialSisterYi""",
    f"""プログラム開発: TriHydrogen
開発者 Bilibiliホームページ: https://space.bilibili.com/347752309
開発者QQ:2311804153
QQコミュニケーショングループ:240742269
プログラムバージョン: {version}
更新日: {u_year}年{u_month}月{u_day}日
Giteeプロジェクトアドレス：https://gitee.com/cq-complex/TH-Bilibili-Toolbox
GitHubプロジェクトアドレス：{GITHUB_PROJECT_URL}
現在、簡体字中国語、英語、繁体字中国語を除くすべての言語は機械翻訳に依存しています。
一部の機能が正常に動作しない場合は、早めにお知らせください。できるだけ早く修正いたします。
API提供の謝辞:SocialSisterYi""",
    f"""Programmentwicklung: TriHydrogen
Homepage des Entwicklers Bilibili: https://space.bilibili.com/347752309
QQ des Entwicklers: 2311804153
QQ-Kommunikationsgruppe des Entwicklers: 240742269
Programmversion: {version}
Aktualisierungszeitpunkt: {u_day}/{u_month}/{u_year}
Gitee-Projektadresse: https://gitee.com/cq-complex/TH-Bilibili-Toolbox
GitHub-Projektadresse: {GITHUB_PROJECT_URL}
Derzeit beruhen alle Sprachen außer vereinfachtem Chinesisch, Englisch und traditionellem Chinesisch auf maschineller Übersetzung. Bei Fehlern freuen wir uns über Korrekturen!
Wenn einige Funktionen ablaufen, teilen Sie mir dies bitte rechtzeitig mit, damit ich versuchen werde, sie so schnell wie möglich zu beheben!
Bestätigung der Bereitstellung der API: SocialSisterYi""",
    f"""Développement du programme : TriHydrogen
Page d’accueil du développeur Bilibili : https://space.bilibili.com/347752309
QQ du développeur : 2311804153
Groupe de communication QQ du développeur : 240742269
Version du programme : {version}
Heure de mise à jour : {u_day}/{u_month}/{u_year}
Adresse du projet Gitee : https://gitee.com/cq-complex/TH-Bilibili-Toolbox
Adresse du projet GitHub : {GITHUB_PROJECT_URL}
À l’heure actuelle, toutes les langues, à l’exception du chinois simplifié, de l’anglais et du chinois traditionnel, reposent sur la traduction mécanique. S’il y a une erreur, n’hésitez pas à la corriger !
Si certaines fonctions expirent, merci de m’en informer à temps afin que j’essaie de les corriger le plus rapidement possible !
Reconnaissance de la fourniture de l’API : SocialSisterYi""",
    f"""การพัฒนาโปรแกรม: TriHydrogen
โฮมเพจ Bilibili ของนักพัฒนาซอฟต์แวร์: https://space.bilibili.com/347752309
QQ ของนักพัฒนาซอฟต์แวร์: 2311804153
กลุ่มการสื่อสาร QQ ของนักพัฒนา: 240742269
เวอร์ชันของโปรแกรม: {version}
เวลาอัพเดท: {u_month}/{u_day}/{u_year}
ที่อยู่โครงการ Gitee: https://gitee.com/cq-complex/TH-Bilibili-Toolbox
ที่อยู่โครงการ GitHub: {GITHUB_PROJECT_URL}
ในปัจจุบันทุกภาษายกเว้นภาษาจีนประยุกต์อังกฤษและจีนดั้งเดิมพึ่งพาการแปลเชิงกล หากมีข้อผิดพลาดใด ๆ ยินดีที่จะแก้ไข!
หากฟังก์ชั่นบางอย่างหมดอายุโปรดบอกฉันทันเวลาเพื่อที่ฉันจะพยายามแก้ไขโดยเร็วที่สุด!
รับทราบการให้บริการ API: SocialSisterYi""",
    f"""프로그램 개발: TriHydrogen
개발자의 Bilibili 홈페이지: https://space.bilibili.com/347752309
개발자의 QQ: 2311804153
개발자의 QQ 커뮤니케이션 그룹: 240742269
프로그램 버전: {version}
업데이트 시간: {u_year}년 {u_month}월 {u_day}일
Gitee 프로젝트 주소: https://gitee.com/cq-complex/TH-Bilibili-Toolbox
GitHub 프로젝트 주소: {GITHUB_PROJECT_URL}
현재 중국어 간체, 영어 및 중국어 번체를 제외한 모든 언어는 기계 번역에 의존합니다. 오류가 있으면 수정을 환영합니다!
일부 기능이 만료되면 가능한 한 빨리 수정하도록 제 시간에 알려주십시오!
API 제공 승인: SocialSisterYi""",
    f"""Разработка программы: TriHydrogen
Домашняя страница разработчика Bilibili: https://space.bilibili.com/347752309
QQ разработчика: 2311804153
Коммуникационная группа разработчика QQ: 240742269
Версия программы: {version}
Время обновления: {u_month}/{u_day}/{u_year}
Адрес проекта Gitee: https://gitee.com/cq-complex/TH-Bilibili-Toolbox
Адрес проекта GitHub: {GITHUB_PROJECT_URL}
В настоящее время все языки, кроме китайского упрощенного, английского и китайского традиционного, полагаются на механический перевод. Если есть какая-либо ошибка, добро пожаловать, чтобы исправить ее!
Если срок действия каких-то функций истекает, пожалуйста, сообщите мне об этом вовремя, чтобы я постарался исправить их как можно скорее!
Подтверждение предоставления API: SocialSisterYi""",
    f"""Phát triển chương trình: TriHydrogen
Trang chủ Bilibili của nhà phát triển: https://space.bilibili.com/347752309
QQ của nhà phát triển: 2311804153
Nhóm giao tiếp QQ của nhà phát triển: 240742269
Phiên bản chương trình: {version}
Thời gian cập nhật: {u_month}/{u_day}/{u_year}
Địa chỉ dự án Gitee: https://gitee.com/cq-complex/TH-Bilibili-Toolbox
Địa chỉ dự án GitHub: {GITHUB_PROJECT_URL}
Hiện tại, tất cả các ngôn ngữ ngoại trừ tiếng Trung giản thể, tiếng Anh và tiếng Trung phồn thể đều dựa vào bản dịch cơ học. Nếu có bất kỳ lỗi nào, chào mừng bạn đến sửa nó!
Nếu một số chức năng hết hạn, vui lòng cho tôi biết kịp thời để tôi sẽ cố gắng sửa chúng càng sớm càng tốt!
Xác nhận cung cấp API: SocialSisterYi""",
    f"""Desenvolvimento de programas: TriHydrogen
Página inicial do desenvolvedor Bilibili: https://space.bilibili.com/347752309
QQ do desenvolvedor: 2311804153
Grupo de comunicação QQ do desenvolvedor: 240742269
Versão do programa: {version}
Data de actualização: {u_day}/{u_month}/{u_year}
Endereço do projeto Gitee: https://gitee.com/cq-complex/TH-Bilibili-Toolbox
Endereço do projeto GitHub: {GITHUB_PROJECT_URL}
Atualmente, todos os idiomas, exceto chinês simplificado, inglês e chinês tradicional, dependem de tradução mecânica. Se houver algum erro, bem-vindo para corrigi-lo!
Se algumas funções expirarem, por favor me diga a tempo para que eu vou tentar corrigi-las o mais rápido possível!
Reconhecimento de fornecer API: SocialSisterYi""",
    f"""Desarrollo del programa: TriHydrogen
Página de inicio de Bilibili para desarrolladores: https://space.bilibili.com/347752309
QQ del desarrollador: 2311804153
Grupo de comunicación de QQ del desarrollador: 240742269
Versión del programa: {version}
Fecha de actualización: {u_day}/{u_month}/{u_year}
Dirección del proyecto Gitee: https://gitee.com/cq-complex/TH-Bilibili-Toolbox
Dirección del proyecto GitHub: {GITHUB_PROJECT_URL}
En la actualidad, todos los idiomas, excepto el chino simplificado, el inglés y el chino tradicional, dependen de la traducción mecánica. Si hay algún error, ¡bienvenido a corregirlo!
Si algunas funciones caducan, por favor dígame a tiempo para que intente solucionarlas lo antes posible.
Agradecimiento por facilitar la API: SocialSisterYi""",
    f"""Pengembangan Program: TriHydrogen
Halaman beranda Bilibili pengembang: https://space.bilibili.com/347752309
QQ Pengembang: 2311804153
Grup komunikasi QQ pengembang: 240742269
Versi program: {version}
Tanggal pembaruan: {u_day}/{u_month}/{u_year}
Alamat proyek Gitee: https://gitee.com/cq-complex/TH-Bilibili-Toolbox
Alamat proyek GitHub: {GITHUB_PROJECT_URL}
Saat ini, semua bahasa kecuali Cina Sederhana, Inggris dan Cina Tradisional bergantung pada terjemahan mekanis. Jika ada kesalahan, selamat datang untuk memperbaikinya!
Jika beberapa fungsi kedaluwarsa, tolong beri tahu saya tepat waktu sehingga saya akan mencoba memperbaikinya sesegera mungkin!
Ucapan terima kasih atas penyediaan API: SocialSisterYi""",
]
