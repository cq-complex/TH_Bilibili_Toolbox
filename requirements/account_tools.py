"""Toolbox account tools."""

import threading
import time
from tkinter import DISABLED, INSERT, Label, NORMAL

from . import app_runtime as rt
from .bili_api import APIError, api_code, api_data, api_message, read_api_response, require_api_success
from .bili_qr_ui import open_qr_login, prompt_cookie_login
from .follower_changes import collect_follower_changes
from .user_data import append_fan_log, log_generation


def view_fan_changes() -> None:  # 查看用户粉丝实时变动数据
    user_id = rt.askinteger(title=rt.window_title, minvalue=1, prompt={
        rt.LANG_CN: "输入B站UID...", rt.LANG_TC: "輸入B站UID...",
    }.get(rt.lang, "Input Bilibili UID..."))
    if user_id is None:
        return
    interval = rt.askfloat(title=rt.window_title, minvalue=1, prompt={
        rt.LANG_CN: "输入请求间隔（秒）...", rt.LANG_TC: "輸入請求間隔（秒）...",
    }.get(rt.lang, "Request interval in seconds..."))
    if interval is None:
        return

    from queue import Empty, SimpleQueue

    url = f"https://api.bilibili.com/x/web-interface/card?mid={user_id}"
    monitor_headers = {**rt.headers, "Referer": f"https://space.bilibili.com/{user_id}/"}
    caption = {
        rt.LANG_CN: "UID：{}，昵称：{}，粉丝数量：{}",
        rt.LANG_TC: "UID：{}，暱稱：{}，粉絲數量：{}",
    }.get(rt.lang, "UID: {}, Nickname: {}, Fan count: {}")

    def sample():
        try:
            result = api_data(rt.request_api(url, headers=monitor_headers))
            card = result.get("card")
            if not isinstance(card, dict):
                raise APIError("未返回用户名片 / No user card returned")
            text = caption.format(user_id, card.get("name", "—"), result.get("follower", card.get("fans", "—")))
        except APIError as error:
            text = str(error)
        except OSError:
            text = "请求失败或超时 / Request failed or timed out"
        return time.strftime("%Y-%m-%d %H:%M:%S") + "  " + text

    generation = log_generation()

    def log_sample(text):
        try:
            if not append_fan_log(user_id, text, generation):
                return None
        except (OSError, UnicodeError):
            text += "\n日志写入失败 / Could not write the log"
        return text

    if rt.console is not None:
        rt.showinfo(message="按 Ctrl+C 停止 / Press Ctrl+C to stop")
        while True:
            logged = log_sample(sample())
            if logged is None:
                return
            rt.showinfo(message=logged)
            time.sleep(interval)

    rt.outlabel()
    monitor_window = rt.output_window
    label = Label(monitor_window, font=rt.default_font)
    label.pack()
    stopped = threading.Event()
    updates = SimpleQueue()
    monitor_window.bind("<Destroy>", lambda event: stopped.set() if event.widget == monitor_window else None)

    def collect():
        while not stopped.is_set():
            text = sample()
            if stopped.is_set():
                break
            logged = log_sample(text)
            if logged is None:
                break
            updates.put(logged)
            stopped.wait(interval)

    def show_update():
        try:
            while True:
                label.configure(text=updates.get_nowait())
        except Empty:
            monitor_window.after(200, show_update)

    threading.Thread(target=collect, daemon=True).start()
    show_update()


def logged_user_info() -> None:  # 登录用户信息
    url = "https://api.bilibili.com/x/space/myinfo?"
    for t in range(1, rt.MAX_RETRIES + 1):
        try:
            page = rt.request_api(url, headers=rt.headers)
        except Exception as e:
            if t < rt.MAX_RETRIES:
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
                rt.showwarning(title=rt.window_title, message=error_msgs[rt.lang])
                return None
        else:
            break
    response_data = read_api_response(page)
    status_code = api_code(response_data)
    if status_code != 0:
        msge = api_message(response_data) if rt.lang == 0 else rt.translated_api_message(status_code, api_message(response_data))
        rt.showwarning(title=rt.window_title, message=msge + "(" + str(status_code) + ")")
    else:
        data = response_data["data"]
        user_id = str(data["mid"])
        uname = data["name"]
        sex = rt.translated_api_message(data.get("sex"), data.get("sex") or "—")
        account_status = data["silence"]
        signature = data.get("sign") or data.get("signature") or ""
        lv = str(data["level"])
        banl = [
            ("正常", "被封禁"),
            ("Normal", "Banned"),
            ("正常", "被封禁"),
            ("正常", "禁止"),
            ("Normal", "Verboten"),
            ("Normal", "Interdit"),
            ("ปกติ", "ห้าม"),
            ("보통", "금지"),
            ("Нормальный", "Запрещены"),
            ("Bình thường", "Bị cấm"),
            ("Normal", "Banned"),
            ("Normal", "Banned"),
            ("Normal", "Banned"),
        ]
        account_status = banl[rt.lang][account_status]
        vip = data.get("vip") or {}
        vip_status = (vip.get("label") or vip.get("Label") or {}).get("text") or ""
        if vip_status == "":
            novipl = [
                "未开通大会员或已过期",
                "Big Member is not activated or has expired",
                "未開通大會員或已過期",
                "ビッグメンバーが開いていないか、古くなっています",
                "Big-Member ist nicht aktiviert oder abgelaufen",
                "Big Member n’est pas activé ou a expiré",
                "สมาชิกรายใหญ่ไม่ได้เปิดหรือล้าสมัย",
                "큰 멤버가 열려 있지 않거나 오래되었습니다.",
                "Big Member не активирован или срок его действия истёк",
                "Thành viên lớn không được mở hoặc lỗi thời",
                "Big Member is not activated or has expired",
                "Big Member is not activated or has expired",
                "Big Member is not activated or has expired",
            ]
            vip_status = novipl[rt.lang]
        elif rt.lang != 0:
            vip_status = rt.translated_api_message(vip_status, vip_status)
        official = data.get("Official") or data.get("official") or {}
        verification_status = official.get("role", 0)
        offict = official.get("title") or ""
        if verification_status == 0:
            verification_status = "未认证"
        elif 1 <= verification_status <= 2 or 7 <= verification_status <= 9:
            verification_status = "个人认证："
        elif 3 <= verification_status <= 6:
            verification_status = "机构认证："
        verification_status = rt.translated_api_message(verification_status, str(verification_status)) + offict
        coin = str(data.get("coins", "—"))
        birth = data.get("birthday")
        if not isinstance(birth, (int, float)) or birth <= 0:
            nobirthday = [
                "无生日数据",
                "No birthday data",
                "無生日數據",
                "誕生日データなし",
                "Keine Geburtstagsdaten",
                "Pas de données sur la date de naissance",
                "ไม่มีข้อมูลวันเกิด",
                "생일 데이터 없음",
                "Нет данных о дате рождения",
                "Không có dữ liệu ngày sinh",
                "No birthday data",
                "No birthday data",
                "No birthday data",
            ]
            birthday = nobirthday[rt.lang]
        else:
            birthday = rt.time_convert(birth, 2)
        pend = data["pendant"]
        pendid = pend["pid"]
        nothing = [
            "无",
            "Nothing",
            "無",
            "何もない",
            "Nichts",
            "Rien",
            "ไม่มีอะไร",
            "무",
            "Ничто",
            "Không có",
            "Nothing",
            "Nothing",
            "Nothing",
        ]
        if pendid == 0:
            pendn = nothing[rt.lang]
        else:
            pendn = pend["name"]
        np = data["nameplate"]
        npid = np["nid"]
        if npid == 0:
            npn = nothing[rt.lang]
        else:
            if rt.lang == 0:
                npn = np["name"] + "——" + np["level"] + "：" + np["condition"]
            else:
                npl = rt.foreign.lang1[np["level"]][rt.lang - 1]
                npn = np["name"] + "——" + npl + ": " + np["condition"]
        detail_url = "https://api.bilibili.com/x/relation/stat?vmid=" + user_id
        soup2 = require_api_success(read_api_response(rt.request_api(detail_url, headers=rt.headers)))
        fans = str(soup2["data"]["follower"])
        follow = str(soup2["data"]["following"])
        jointime = "—"
        try:
            calendar = api_data(rt.request_api(
                "https://member.bilibili.com/x2/creative/h5/calendar/event?ts=0", headers=rt.headers,
            ))
            profile = ((calendar.get("pfs") or {}).get("profile") or {})
            joined_at = profile.get("jointime")
            if isinstance(joined_at, (int, float)) and joined_at > 0:
                jointime = rt.time_convert(joined_at)
        except (APIError, OSError):
            # The creator calendar may be unavailable to this account.
            pass
        url4 = "https://api.bilibili.com/x/web-interface/nav?"
        data4 = api_data(rt.request_api(url4, headers=rt.headers))
        vip_due = data4.get("vipDueDate")
        viptime = rt.time_convert(vip_due // 1000) if isinstance(vip_due, int) and vip_due > 0 else "—"
        issm = data4.get("is_senior_member")
        moral = str(data4.get("moral", data.get("moral", "—")))
        em = data4.get("email_verified", data.get("email_status"))
        mble = data4.get("mobile_verified", data.get("tel_status"))
        isjr = data4.get("is_jury")
        smjr = [
            [("否", "是"), ("未验证", "已验证")],
            [("No", "Yes"), ("Uncertificated", "Certificated")],
            [("否", "是"), ("未驗證", "已驗證")],
            [("いいえ", "はい"), ("未認証", "認定済み")],
            [("Nein", "Ja"), ("Unzertifiziert", "Zertifiziert")],
            [("Non", "Oui"), ("Sans certificat", "Certifié")],
            [("ไม่ใช่", "ใช่"), ("ไม่ได้รับการรับรอง", "รับรอง")],
            [("아니요", "예"), ("인증되지 않음", "인증")],
            [("Нет", "Да"), ("Не подтверждён", "Подтверждён")],
            [("Không", "Có"), ("Chưa được cấp giấy chứng nhận", "Chứng nhận")],
            [("No", "Yes"), ("Uncertificated", "Certificated")],
            [("No", "Yes"), ("Uncertificated", "Certificated")],
            [("No", "Yes"), ("Uncertificated", "Certificated")],
        ]
        seniormember = smjr[rt.lang][0][issm] if issm in (0, 1) else "—"
        jury = smjr[rt.lang][0][isjr] if isjr in (0, 1) else "—"
        mobile = smjr[rt.lang][1][mble] if mble in (0, 1) else "—"
        email = smjr[rt.lang][1][em] if em in (0, 1) else "—"
        wallet = data4.get("wallet") or {}
        bcoin = str(wallet.get("bcoin_balance", "—"))
        coupon = str(wallet.get("coupon_balance", "—"))
        exp = str((data4.get("level_info") or {}).get("current_exp", "—"))
        rt.outpt()
        attempt_msg = [
            f"请求共尝试了{t}次。\n",
            f"The request was attempted {t} time(s).\n",
            f"請求共嘗試了{t}次。\n",
            f"要求は {t} 回試行されました。\n",
            f"Die Anfrage wurde {t} Mal versucht.\n",
            f"La demande a été tentée {t} fois.\n",
            f"คําขอถูกพยายามเป็นเวลา {t} ครั้ง\n",
            f"요청이 {t}번 시도되었습니다.\n",
            f"Запрос был выполнен в течение {t} раз.\n",
            f"Yêu cầu đã được cố gắng cho {t} lần.\n",
            f"O pedido foi tentado por {t} vezes.\n",
            f"La solicitud se intentó {t} veces.\n",
            f"Permintaan itu dicoba untuk {t} kali.\n",
        ]
        rt.output_text.insert(INSERT, attempt_msg[rt.lang])
        if rt.lang == 0:
            rt.output_text.insert(
                INSERT,
                f"昵称：\t\t{uname}"
                + f"\nUID：\t\t{user_id}"
                + f"\n性别：\t\t{sex}"
                + f"\n大会员状态：\t\t{vip_status}"
                + f"\n大会员到期时间：\t\t{viptime}"
                + f"\n入站时间：\t\t{jointime}"
                + f"\n认证状态：\t\t{verification_status}"
                + f"\n账号状态：\t\t{account_status}"
                + f"\n粉丝数：\t\t{fans}"
                + f"\n关注数：\t\t{follow}"
                + f"\n硬币数量：\t\t{coin}"
                + f"\nB币数量：\t\t{bcoin}"
                + f"\n其中B币券数量：\t\t{coupon}"
                + f"\n签名：\n{signature}"
                + f"\n等级：\t\t{lv}"
                + f"\n当前经验：\t\t{exp}"
                + f"\n生日：\t\t{birthday}"
                + f"\n头像框：\t\t{pendn}"
                + f"\n勋章：\t\t{npn}"
                + f"\n手机验证状态：\t\t{mobile}"
                + f"\n邮箱验证状态：\t\t{email}"
                + f"\n是否为硬核会员：\t\t{seniormember}"
                + f"\n是否为风纪委员：\t\t{jury}"
                + f"\n节操值：\t\t{moral}"
                + f"\nB站空间：\t\thttps://space.bilibili.com/{user_id}",
            )
        elif rt.lang == 1:
            rt.output_text.insert(
                INSERT,
                f"Nickname:\t\t\t\t{uname}"
                + f"\nUID:\t\t\t\t{user_id}"
                + f"\nGender:\t\t\t\t{sex}"
                + f"\nBig Member status:\t\t\t\t{vip_status}"
                + f"\nBig Member expiration date:\t\t\t\t{viptime}"
                + f"\nTime of joining Bilibili:\t\t\t\t{jointime}"
                + f"\nCertification status:\t\t\t\t{verification_status}"
                + f"\nAccount Status:\t\t\t\t{account_status}"
                + f"\nFans count:\t\t\t\t{fans}"
                + f"\nFollow count:\t\t\t\t{follow}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nB Coin count:\t\t\t\t{bcoin}"
                + f"\nB Coin coupons:\t\t\t\t{coupon}"
                + f"\nSign:\n{signature}"
                + f"\nLevel:\t\t\t\t{lv}"
                + f"\nCurrent EXP:\t\t\t\t{exp}"
                + f"\nBirthday:\t\t\t\t{birthday}"
                + f"\nAvatar frame:\t\t\t\t{pendn}"
                + f"\nNameplate:\t\t\t\t{npn}"
                + f"\nPhone verification status:\t\t\t\t{mobile}"
                + f"\nEmail verification status:\t\t\t\t{email}"
                + f"\nSenior member:\t\t\t\t{seniormember}"
                + f"\nJury member:\t\t\t\t{jury}"
                + f"\nMoral value:\t\t\t\t{moral}"
                + f"\nBilibili space link:\t\t\t\thttps://space.bilibili.com/{user_id}",
            )
        elif rt.lang == 2:
            rt.output_text.insert(
                INSERT,
                f"暱稱：\t\t{uname}"
                + f"\nUID：\t\t{user_id}"
                + f"\n性別：\t\t{sex}"
                + f"\n大會員狀態：\t\t{vip_status}"
                + f"\n大會員到期時間：\t\t{viptime}"
                + f"\n入站時間：\t\t{jointime}"
                + f"\n認證狀態：\t\t{rt.to_traditional(verification_status)}"
                + f"\n賬號狀態：\t\t{account_status}"
                + f"\n粉絲數：\t\t{fans}"
                + f"\n關注數：\t\t{follow}"
                + f"\n硬幣數量：\t\t{coin}"
                + f"\nB幣數量：\t\t{bcoin}"
                + f"\n其中B幣券數量：\t\t{coupon}"
                + f"\n簽名：\n{rt.to_traditional(signature)}"
                + f"\n等級：\t\t{lv}"
                + f"\n當前經驗：\t\t{exp}"
                + f"\n生日：\t\t{birthday}"
                + f"\n頭像框：\t\t{rt.to_traditional(pendn)}"
                + f"\n勳章：\t\t{rt.to_traditional(npn)}"
                + f"\n手機驗證狀態：\t\t{mobile}"
                + f"\n郵箱驗證狀態：\t\t{email}"
                + f"\n是否為硬核會員：\t\t{seniormember}"
                + f"\n是否為風紀委員：\t\t{jury}"
                + f"\n節操值：\t\t{moral}"
                + f"\nB站空間：\t\thttps://space.bilibili.com/{user_id}",
            )
        elif rt.lang == 3:
            rt.output_text.insert(
                INSERT,
                f"Nickname:\t\t\t\t{uname}"
                + f"\nUID:\t\t\t\t{user_id}"
                + f"\nGender:\t\t\t\t{sex}"
                + f"\nBig Member status:\t\t\t\t{vip_status}"
                + f"\nBig Member expiration date:\t\t\t\t{viptime}"
                + f"\nTime of joining Bilibili:\t\t\t\t{jointime}"
                + f"\nCertification status:\t\t\t\t{verification_status}"
                + f"\nAccount Status:\t\t\t\t{account_status}"
                + f"\nFans count:\t\t\t\t{fans}"
                + f"\nFollow count:\t\t\t\t{follow}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nB Coin count:\t\t\t\t{bcoin}"
                + f"\nB Coin coupons:\t\t\t\t{coupon}"
                + f"\nSign:\n{signature}"
                + f"\nLevel:\t\t\t\t{lv}"
                + f"\nCurrent EXP:\t\t\t\t{exp}"
                + f"\nBirthday:\t\t\t\t{birthday}"
                + f"\nAvatar frame:\t\t\t\t{pendn}"
                + f"\nNameplate:\t\t\t\t{npn}"
                + f"\nPhone verification status:\t\t\t\t{mobile}"
                + f"\nEmail verification status:\t\t\t\t{email}"
                + f"\nSenior member:\t\t\t\t{seniormember}"
                + f"\nJury member:\t\t\t\t{jury}"
                + f"\nMoral value:\t\t\t\t{moral}"
                + f"\nBilibili space link:\t\t\t\thttps://space.bilibili.com/{user_id}",
            )
        elif rt.lang == 4:
            rt.output_text.insert(
                INSERT,
                f"Nickname:\t\t\t\t{uname}"
                + f"\nUID:\t\t\t\t{user_id}"
                + f"\nGender:\t\t\t\t{sex}"
                + f"\nBig Member status:\t\t\t\t{vip_status}"
                + f"\nBig Member expiration date:\t\t\t\t{viptime}"
                + f"\nTime of joining Bilibili:\t\t\t\t{jointime}"
                + f"\nCertification status:\t\t\t\t{verification_status}"
                + f"\nAccount Status:\t\t\t\t{account_status}"
                + f"\nFans count:\t\t\t\t{fans}"
                + f"\nFollow count:\t\t\t\t{follow}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nB Coin count:\t\t\t\t{bcoin}"
                + f"\nB Coin coupons:\t\t\t\t{coupon}"
                + f"\nSign:\n{signature}"
                + f"\nLevel:\t\t\t\t{lv}"
                + f"\nCurrent EXP:\t\t\t\t{exp}"
                + f"\nBirthday:\t\t\t\t{birthday}"
                + f"\nAvatar frame:\t\t\t\t{pendn}"
                + f"\nNameplate:\t\t\t\t{npn}"
                + f"\nPhone verification status:\t\t\t\t{mobile}"
                + f"\nEmail verification status:\t\t\t\t{email}"
                + f"\nSenior member:\t\t\t\t{seniormember}"
                + f"\nJury member:\t\t\t\t{jury}"
                + f"\nMoral value:\t\t\t\t{moral}"
                + f"\nBilibili space link:\t\t\t\thttps://space.bilibili.com/{user_id}",
            )
        elif rt.lang == 5:
            rt.output_text.insert(
                INSERT,
                f"Nickname:\t\t\t\t{uname}"
                + f"\nUID:\t\t\t\t{user_id}"
                + f"\nGender:\t\t\t\t{sex}"
                + f"\nBig Member status:\t\t\t\t{vip_status}"
                + f"\nBig Member expiration date:\t\t\t\t{viptime}"
                + f"\nTime of joining Bilibili:\t\t\t\t{jointime}"
                + f"\nCertification status:\t\t\t\t{verification_status}"
                + f"\nAccount Status:\t\t\t\t{account_status}"
                + f"\nFans count:\t\t\t\t{fans}"
                + f"\nFollow count:\t\t\t\t{follow}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nB Coin count:\t\t\t\t{bcoin}"
                + f"\nB Coin coupons:\t\t\t\t{coupon}"
                + f"\nSign:\n{signature}"
                + f"\nLevel:\t\t\t\t{lv}"
                + f"\nCurrent EXP:\t\t\t\t{exp}"
                + f"\nBirthday:\t\t\t\t{birthday}"
                + f"\nAvatar frame:\t\t\t\t{pendn}"
                + f"\nNameplate:\t\t\t\t{npn}"
                + f"\nPhone verification status:\t\t\t\t{mobile}"
                + f"\nEmail verification status:\t\t\t\t{email}"
                + f"\nSenior member:\t\t\t\t{seniormember}"
                + f"\nJury member:\t\t\t\t{jury}"
                + f"\nMoral value:\t\t\t\t{moral}"
                + f"\nBilibili space link:\t\t\t\thttps://space.bilibili.com/{user_id}",
            )
        elif rt.lang == 6:
            rt.output_text.insert(
                INSERT,
                f"Nickname:\t\t\t\t{uname}"
                + f"\nUID:\t\t\t\t{user_id}"
                + f"\nGender:\t\t\t\t{sex}"
                + f"\nBig Member status:\t\t\t\t{vip_status}"
                + f"\nBig Member expiration date:\t\t\t\t{viptime}"
                + f"\nTime of joining Bilibili:\t\t\t\t{jointime}"
                + f"\nCertification status:\t\t\t\t{verification_status}"
                + f"\nAccount Status:\t\t\t\t{account_status}"
                + f"\nFans count:\t\t\t\t{fans}"
                + f"\nFollow count:\t\t\t\t{follow}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nB Coin count:\t\t\t\t{bcoin}"
                + f"\nB Coin coupons:\t\t\t\t{coupon}"
                + f"\nSign:\n{signature}"
                + f"\nLevel:\t\t\t\t{lv}"
                + f"\nCurrent EXP:\t\t\t\t{exp}"
                + f"\nBirthday:\t\t\t\t{birthday}"
                + f"\nAvatar frame:\t\t\t\t{pendn}"
                + f"\nNameplate:\t\t\t\t{npn}"
                + f"\nPhone verification status:\t\t\t\t{mobile}"
                + f"\nEmail verification status:\t\t\t\t{email}"
                + f"\nSenior member:\t\t\t\t{seniormember}"
                + f"\nJury member:\t\t\t\t{jury}"
                + f"\nMoral value:\t\t\t\t{moral}"
                + f"\nBilibili space link:\t\t\t\thttps://space.bilibili.com/{user_id}",
            )
        elif rt.lang == 7:
            rt.output_text.insert(
                INSERT,
                f"Nickname:\t\t\t\t{uname}"
                + f"\nUID:\t\t\t\t{user_id}"
                + f"\nGender:\t\t\t\t{sex}"
                + f"\nBig Member status:\t\t\t\t{vip_status}"
                + f"\nBig Member expiration date:\t\t\t\t{viptime}"
                + f"\nTime of joining Bilibili:\t\t\t\t{jointime}"
                + f"\nCertification status:\t\t\t\t{verification_status}"
                + f"\nAccount Status:\t\t\t\t{account_status}"
                + f"\nFans count:\t\t\t\t{fans}"
                + f"\nFollow count:\t\t\t\t{follow}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nB Coin count:\t\t\t\t{bcoin}"
                + f"\nB Coin coupons:\t\t\t\t{coupon}"
                + f"\nSign:\n{signature}"
                + f"\nLevel:\t\t\t\t{lv}"
                + f"\nCurrent EXP:\t\t\t\t{exp}"
                + f"\nBirthday:\t\t\t\t{birthday}"
                + f"\nAvatar frame:\t\t\t\t{pendn}"
                + f"\nNameplate:\t\t\t\t{npn}"
                + f"\nPhone verification status:\t\t\t\t{mobile}"
                + f"\nEmail verification status:\t\t\t\t{email}"
                + f"\nSenior member:\t\t\t\t{seniormember}"
                + f"\nJury member:\t\t\t\t{jury}"
                + f"\nMoral value:\t\t\t\t{moral}"
                + f"\nBilibili space link:\t\t\t\thttps://space.bilibili.com/{user_id}",
            )
        elif rt.lang == 8:
            rt.output_text.insert(
                INSERT,
                f"Nickname:\t\t\t\t{uname}"
                + f"\nUID:\t\t\t\t{user_id}"
                + f"\nGender:\t\t\t\t{sex}"
                + f"\nBig Member status:\t\t\t\t{vip_status}"
                + f"\nBig Member expiration date:\t\t\t\t{viptime}"
                + f"\nTime of joining Bilibili:\t\t\t\t{jointime}"
                + f"\nCertification status:\t\t\t\t{verification_status}"
                + f"\nAccount Status:\t\t\t\t{account_status}"
                + f"\nFans count:\t\t\t\t{fans}"
                + f"\nFollow count:\t\t\t\t{follow}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nB Coin count:\t\t\t\t{bcoin}"
                + f"\nB Coin coupons:\t\t\t\t{coupon}"
                + f"\nSign:\n{signature}"
                + f"\nLevel:\t\t\t\t{lv}"
                + f"\nCurrent EXP:\t\t\t\t{exp}"
                + f"\nBirthday:\t\t\t\t{birthday}"
                + f"\nAvatar frame:\t\t\t\t{pendn}"
                + f"\nNameplate:\t\t\t\t{npn}"
                + f"\nPhone verification status:\t\t\t\t{mobile}"
                + f"\nEmail verification status:\t\t\t\t{email}"
                + f"\nSenior member:\t\t\t\t{seniormember}"
                + f"\nJury member:\t\t\t\t{jury}"
                + f"\nMoral value:\t\t\t\t{moral}"
                + f"\nBilibili space link:\t\t\t\thttps://space.bilibili.com/{user_id}",
            )
        elif rt.lang == 9:
            rt.output_text.insert(
                INSERT,
                f"Nickname:\t\t\t\t{uname}"
                + f"\nUID:\t\t\t\t{user_id}"
                + f"\nGender:\t\t\t\t{sex}"
                + f"\nBig Member status:\t\t\t\t{vip_status}"
                + f"\nBig Member expiration date:\t\t\t\t{viptime}"
                + f"\nTime of joining Bilibili:\t\t\t\t{jointime}"
                + f"\nCertification status:\t\t\t\t{verification_status}"
                + f"\nAccount Status:\t\t\t\t{account_status}"
                + f"\nFans count:\t\t\t\t{fans}"
                + f"\nFollow count:\t\t\t\t{follow}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nB Coin count:\t\t\t\t{bcoin}"
                + f"\nB Coin coupons:\t\t\t\t{coupon}"
                + f"\nSign:\n{signature}"
                + f"\nLevel:\t\t\t\t{lv}"
                + f"\nCurrent EXP:\t\t\t\t{exp}"
                + f"\nBirthday:\t\t\t\t{birthday}"
                + f"\nAvatar frame:\t\t\t\t{pendn}"
                + f"\nNameplate:\t\t\t\t{npn}"
                + f"\nPhone verification status:\t\t\t\t{mobile}"
                + f"\nEmail verification status:\t\t\t\t{email}"
                + f"\nSenior member:\t\t\t\t{seniormember}"
                + f"\nJury member:\t\t\t\t{jury}"
                + f"\nMoral value:\t\t\t\t{moral}"
                + f"\nBilibili space link:\t\t\t\thttps://space.bilibili.com/{user_id}",
            )
        elif rt.lang == 10:
            rt.output_text.insert(
                INSERT,
                f"Nickname:\t\t\t\t{uname}"
                + f"\nUID:\t\t\t\t{user_id}"
                + f"\nGender:\t\t\t\t{sex}"
                + f"\nBig Member status:\t\t\t\t{vip_status}"
                + f"\nBig Member expiration date:\t\t\t\t{viptime}"
                + f"\nTime of joining Bilibili:\t\t\t\t{jointime}"
                + f"\nCertification status:\t\t\t\t{verification_status}"
                + f"\nAccount Status:\t\t\t\t{account_status}"
                + f"\nFans count:\t\t\t\t{fans}"
                + f"\nFollow count:\t\t\t\t{follow}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nB Coin count:\t\t\t\t{bcoin}"
                + f"\nB Coin coupons:\t\t\t\t{coupon}"
                + f"\nSign:\n{signature}"
                + f"\nLevel:\t\t\t\t{lv}"
                + f"\nCurrent EXP:\t\t\t\t{exp}"
                + f"\nBirthday:\t\t\t\t{birthday}"
                + f"\nAvatar frame:\t\t\t\t{pendn}"
                + f"\nNameplate:\t\t\t\t{npn}"
                + f"\nPhone verification status:\t\t\t\t{mobile}"
                + f"\nEmail verification status:\t\t\t\t{email}"
                + f"\nSenior member:\t\t\t\t{seniormember}"
                + f"\nJury member:\t\t\t\t{jury}"
                + f"\nMoral value:\t\t\t\t{moral}"
                + f"\nBilibili space link:\t\t\t\thttps://space.bilibili.com/{user_id}",
            )
        elif rt.lang == 11:
            rt.output_text.insert(
                INSERT,
                f"Nickname:\t\t\t\t{uname}"
                + f"\nUID:\t\t\t\t{user_id}"
                + f"\nGender:\t\t\t\t{sex}"
                + f"\nBig Member status:\t\t\t\t{vip_status}"
                + f"\nBig Member expiration date:\t\t\t\t{viptime}"
                + f"\nTime of joining Bilibili:\t\t\t\t{jointime}"
                + f"\nCertification status:\t\t\t\t{verification_status}"
                + f"\nAccount Status:\t\t\t\t{account_status}"
                + f"\nFans count:\t\t\t\t{fans}"
                + f"\nFollow count:\t\t\t\t{follow}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nB Coin count:\t\t\t\t{bcoin}"
                + f"\nB Coin coupons:\t\t\t\t{coupon}"
                + f"\nSign:\n{signature}"
                + f"\nLevel:\t\t\t\t{lv}"
                + f"\nCurrent EXP:\t\t\t\t{exp}"
                + f"\nBirthday:\t\t\t\t{birthday}"
                + f"\nAvatar frame:\t\t\t\t{pendn}"
                + f"\nNameplate:\t\t\t\t{npn}"
                + f"\nPhone verification status:\t\t\t\t{mobile}"
                + f"\nEmail verification status:\t\t\t\t{email}"
                + f"\nSenior member:\t\t\t\t{seniormember}"
                + f"\nJury member:\t\t\t\t{jury}"
                + f"\nMoral value:\t\t\t\t{moral}"
                + f"\nBilibili space link:\t\t\t\thttps://space.bilibili.com/{user_id}",
            )
        elif rt.lang == 12:
            rt.output_text.insert(
                INSERT,
                f"Nickname:\t\t\t\t{uname}"
                + f"\nUID:\t\t\t\t{user_id}"
                + f"\nGender:\t\t\t\t{sex}"
                + f"\nBig Member status:\t\t\t\t{vip_status}"
                + f"\nBig Member expiration date:\t\t\t\t{viptime}"
                + f"\nTime of joining Bilibili:\t\t\t\t{jointime}"
                + f"\nCertification status:\t\t\t\t{verification_status}"
                + f"\nAccount Status:\t\t\t\t{account_status}"
                + f"\nFans count:\t\t\t\t{fans}"
                + f"\nFollow count:\t\t\t\t{follow}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nB Coin count:\t\t\t\t{bcoin}"
                + f"\nB Coin coupons:\t\t\t\t{coupon}"
                + f"\nSign:\n{signature}"
                + f"\nLevel:\t\t\t\t{lv}"
                + f"\nCurrent EXP:\t\t\t\t{exp}"
                + f"\nBirthday:\t\t\t\t{birthday}"
                + f"\nAvatar frame:\t\t\t\t{pendn}"
                + f"\nNameplate:\t\t\t\t{npn}"
                + f"\nPhone verification status:\t\t\t\t{mobile}"
                + f"\nEmail verification status:\t\t\t\t{email}"
                + f"\nSenior member:\t\t\t\t{seniormember}"
                + f"\nJury member:\t\t\t\t{jury}"
                + f"\nMoral value:\t\t\t\t{moral}"
                + f"\nBilibili space link:\t\t\t\thttps://space.bilibili.com/{user_id}",
            )
        rt.output_text.configure(state=DISABLED)


def watch_later() -> None:
    result = api_data(rt.request_api(
        "https://api.bilibili.com/x/v2/history/toview",
        headers={**rt.headers, "Referer": "https://www.bilibili.com/"},
    ))
    items = result.get("list") or []
    if not items:
        rt.showinfo(message="稍后再看列表为空 / Your Watch Later list is empty")
        return
    rt.outpt()
    for item in items:
        video_id = item.get("bvid") or (f"av{item['aid']}" if item.get("aid") else "")
        rt.output_text.insert(INSERT, f"{item.get('title', '—')}\n")
        if video_id:
            rt.output_text.insert(INSERT, f"https://www.bilibili.com/video/{video_id}\n")
        rt.output_text.insert(INSERT, "\n")
    rt.output_text.configure(state=DISABLED)


def logged_user_operations() -> None:
    tool_labels = [
        (
            "查看是否有风纪委员会资格",
            "查询用户黑名单",
            "查看视频历史记录",
            "查看稍后再看列表",
            "查看UP主视频状态",
            "直播签到",
            "获取用户关注列表",
            "获取用户粉丝列表",
        ),
        (
            "Check if there is a qualification for the Jury Committee",
            "Query user blacklist",
            "View video history",
            "View the list of videos to watch",
            "View the video status of UP master",
            "Live check-in",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "查看是否有風紀委員會資格",
            "查詢用戶黑名單",
            "查看視頻歷史記錄",
            "查看稍後再看清單",
            "查看UP主的視頻狀態",
            "直播簽到",
            "獲取使用者關注列表",
            "獲取使用者粉絲列表",
        ),
        (
            "Check if there is a qualification for the Jury Committee",
            "Query user blacklist",
            "View video history",
            "View the list of videos to watch",
            "View the video status of UP master",
            "Live check-in",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Check if there is a qualification for the Jury Committee",
            "Query user blacklist",
            "View video history",
            "View the list of videos to watch",
            "View the video status of UP master",
            "Live check-in",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Check if there is a qualification for the Jury Committee",
            "Query user blacklist",
            "View video history",
            "View the list of videos to watch",
            "View the video status of UP master",
            "Live check-in",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Check if there is a qualification for the Jury Committee",
            "Query user blacklist",
            "View video history",
            "View the list of videos to watch",
            "View the video status of UP master",
            "Live check-in",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Check if there is a qualification for the Jury Committee",
            "Query user blacklist",
            "View video history",
            "View the list of videos to watch",
            "View the video status of UP master",
            "Live check-in",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Check if there is a qualification for the Jury Committee",
            "Query user blacklist",
            "View video history",
            "View the list of videos to watch",
            "View the video status of UP master",
            "Live check-in",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Check if there is a qualification for the Jury Committee",
            "Query user blacklist",
            "View video history",
            "View the list of videos to watch",
            "View the video status of UP master",
            "Live check-in",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Check if there is a qualification for the Jury Committee",
            "Query user blacklist",
            "View video history",
            "View the list of videos to watch",
            "View the video status of UP master",
            "Live check-in",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Check if there is a qualification for the Jury Committee",
            "Query user blacklist",
            "View video history",
            "View the list of videos to watch",
            "View the video status of UP master",
            "Live check-in",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Check if there is a qualification for the Jury Committee",
            "Query user blacklist",
            "View video history",
            "View the list of videos to watch",
            "View the video status of UP master",
            "Live check-in",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
    ]
    attb = [
        {0: "未关注", 2: "已关注", 6: "已互粉", 128: "已拉黑"},
        {
            0: "Not following",
            2: "Following",
            6: "Followed each other",
            128: "Blacklisted",
        },
        {0: "未關注", 2: "已關注", 6: "已互相關注", 128: "已拉入黑名單"},
        {
            0: "Not following",
            2: "Following",
            6: "Followed each other",
            128: "Blacklisted",
        },
        {
            0: "Not following",
            2: "Following",
            6: "Followed each other",
            128: "Blacklisted",
        },
        {
            0: "Not following",
            2: "Following",
            6: "Followed each other",
            128: "Blacklisted",
        },
        {
            0: "Not following",
            2: "Following",
            6: "Followed each other",
            128: "Blacklisted",
        },
        {
            0: "Not following",
            2: "Following",
            6: "Followed each other",
            128: "Blacklisted",
        },
        {
            0: "Not following",
            2: "Following",
            6: "Followed each other",
            128: "Blacklisted",
        },
        {
            0: "Not following",
            2: "Following",
            6: "Followed each other",
            128: "Blacklisted",
        },
        {
            0: "Not following",
            2: "Following",
            6: "Followed each other",
            128: "Blacklisted",
        },
        {
            0: "Not following",
            2: "Following",
            6: "Followed each other",
            128: "Blacklisted",
        },
        {
            0: "Not following",
            2: "Following",
            6: "Followed each other",
            128: "Blacklisted",
        },
    ]

    def juryqualify() -> None:
        page = rt.request_api(
            "https://api.bilibili.com/x/credit/v2/jury/requirement?", headers=rt.headers
        )
        response_data = read_api_response(page)
        status_code = api_code(response_data)
        if status_code != 0:
            msg = api_message(response_data) if rt.lang == 0 else rt.translated_api_message(status_code, api_message(response_data))
            warning_msg = [
                f"出现错误：{msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"發生錯誤：{msg}({status_code})",
                f"エラーが発生しました：{msg}({status_code})",
                f"Ein Fehler ist aufgetreten: {msg}({status_code})",
                f"Une erreur est survenue: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
            ]
            rt.showwarning(title=rt.window_title, message=warning_msg[rt.lang])
            return None
        data = response_data["data"]
        blocked, cert, rule = data["blocked"], data["cert"], data["rule"]
        if not blocked and cert and rule:
            juryok = [
                "恭喜你有资格加入风纪委员会！",
                "Congratulations! You are eligible to join the Jury Committee!",
                "恭喜你有資格加入風紀委員會！",
                "風紀委員会に参加する資格があります。おめでとうございます！",
                "Herzlichen Glückwunsch! Sie sind berechtigt, dem Jurykomitee beizutreten!",
                "Félicitations ! Vous êtes éligible pour rejoindre le Comité de révision!",
                "Congratulations! You are eligible to join the Jury Committee!",
                "Congratulations! You are eligible to join the Jury Committee!",
                "Congratulations! You are eligible to join the Jury Committee!",
                "Congratulations! You are eligible to join the Jury Committee!",
                "Congratulations! You are eligible to join the Jury Committee!",
                "Congratulations! You are eligible to join the Jury Committee!",
                "Congratulations! You are eligible to join the Jury Committee!",
            ]
            rt.showinfo(title=rt.window_title, message=juryok[rt.lang])
        else:
            juryfalse = [
                "你现在无法加入风纪委员会，原因如下：",
                "You are currently not eligible to join the Jury Committee for the following reasons:",
                "你現在無法加入風紀委員會，原因如下：",
                "現在、風紀委員会に参加できません。理由は次の通りです。",
                "Derzeit sind Sie aus folgenden Gründen nicht berechtigt, dem Jurykomitee beizutreten:",
                "Vous n'êtes actuellement pas admissible au Comité d'évaluation pour les raisons suivantes:",
                "You are currently not eligible to join the Jury Committee for the following reasons:",
                "You are currently not eligible to join the Jury Committee for the following reasons:",
                "You are currently not eligible to join the Jury Committee for the following reasons:",
                "You are currently not eligible to join the Jury Committee for the following reasons:",
                "You are currently not eligible to join the Jury Committee for the following reasons:",
                "You are currently not eligible to join the Jury Committee for the following reasons:",
                "You are currently not eligible to join the Jury Committee for the following reasons:",
            ]
            falsereas = [
                ("\n账号被封禁", "\n未实名认证", "\n90天内有违规记录"),
                (
                    "\nAccount is banned",
                    "\nNo real name authentication conducted",
                    "\nThere is a violation record within 90 days",
                ),
                ("\n帳號被封停", "\n未進行實名認證", "\n90天內存在違規記錄"),
                (
                    "\nアカウントが禁止されています",
                    "\n実名認証を行っていない",
                    "\n90日以内に違反記録があります",
                ),
                (
                    "\nKonto ist gesperrt",
                    "\nKeine Echtnamen-Authentifizierung durchgeführt",
                    "\nInnerhalb von 90 Tagen liegt ein Verstoß vor.",
                ),
                (
                    "\nLe compte est interdit",
                    "\nNon certifié par nom réel",
                    "\nViolation enregistrée dans les 90 jours",
                ),
                (
                    "\nAccount is banned",
                    "\nNo real name authentication conducted",
                    "\nThere is a violation record within 90 days",
                ),
                (
                    "\nAccount is banned",
                    "\nNo real name authentication conducted",
                    "\nThere is a violation record within 90 days",
                ),
                (
                    "\nAccount is banned",
                    "\nNo real name authentication conducted",
                    "\nThere is a violation record within 90 days",
                ),
                (
                    "\nAccount is banned",
                    "\nNo real name authentication conducted",
                    "\nThere is a violation record within 90 days",
                ),
                (
                    "\nAccount is banned",
                    "\nNo real name authentication conducted",
                    "\nThere is a violation record within 90 days",
                ),
                (
                    "\nAccount is banned",
                    "\nNo real name authentication conducted",
                    "\nThere is a violation record within 90 days",
                ),
                (
                    "\nAccount is banned",
                    "\nNo real name authentication conducted",
                    "\nThere is a violation record within 90 days",
                ),
            ]
            jf = juryfalse[rt.lang]
            if blocked:
                jf += falsereas[rt.lang][0]
            if not cert:
                jf += falsereas[rt.lang][1]
            if not rule:
                jf += falsereas[rt.lang][2]
            rt.showerror(title=rt.window_title, message=jf)

    def blacklist() -> None:
        page = rt.request_api(
            "https://api.bilibili.com/x/relation/blacks?", headers=rt.headers
        )
        response_data = read_api_response(page)
        status_code = api_code(response_data)
        if status_code != 0:
            msg = api_message(response_data) if rt.lang == 0 else rt.translated_api_message(status_code, api_message(response_data))
            warning_msg = [
                f"出现错误：{msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"出现错误：{msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
            ]
            rt.showwarning(title=rt.window_title, message=warning_msg[rt.lang])
            return None
        data = response_data["data"]
        ls = data["list"]
        rt.outpt()
        for i in ls:
            vtp = [
                ("无", "大会员", "年度及以上大会员"),
                ("No", "Big member", "Annual big member or greater"),
                ("無", "大會員", "年度及以上大會員"),
                ("No", "Big member", "Annual big member or greater"),
                ("No", "Big member", "Annual big member or greater"),
                ("No", "Big member", "Annual big member or greater"),
                ("No", "Big member", "Annual big member or greater"),
                ("No", "Big member", "Annual big member or greater"),
                ("No", "Big member", "Annual big member or greater"),
                ("No", "Big member", "Annual big member or greater"),
                ("No", "Big member", "Annual big member or greater"),
                ("No", "Big member", "Annual big member or greater"),
                ("No", "Big member", "Annual big member or greater"),
            ]
            user_id = i["mid"]
            attribute = attb[rt.lang][i["attribute"]]
            mt = i["mtime"]
            if rt.lang == 0 or rt.lang == 2 or rt.lang == 3 or rt.lang == 7:
                mtm = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(mt))
            elif rt.lang == 1 or rt.lang == 9:
                mtm = time.strftime("%m-%d-%Y %H:%M:%S", time.localtime(mt))
            elif rt.lang == 4 or rt.lang == 5 or rt.lang == 6 or rt.lang == 8:
                mtm = time.strftime("%d-%m-%Y %H:%M:%S", time.localtime(mt))
            nickname = i["uname"]
            signature = i["signature"]
            viptype = vtp[rt.lang][i["vip"]["vipType"]]
            rt.output_text.insert(
                INSERT,
                f"昵称：\t\t{nickname}"
                + f"\nUID：\t\t{user_id}"
                + f"\n关系状态：\t\t{attribute}"
                + f"\n拉黑时间：\t\t{mtm}"
                + f"\n大会员状态：\t\t{viptype}"
                + f"\n用户签名：\n{signature}",
            )
            rt.output_text.insert(INSERT, "\n——————————————————————————————————————————————————\n")
        rt.output_text.configure(state=DISABLED)

    def history() -> None:
        page = rt.request_api(
            "https://api.bilibili.com/x/web-interface/history/cursor?ps=30&type=archive",
            headers=rt.headers,
        )
        response_data = read_api_response(page)
        status_code = api_code(response_data)
        if status_code != 0:
            msg = api_message(response_data) if rt.lang == 0 else rt.translated_api_message(status_code, api_message(response_data))
            rt.showwarning(title=rt.window_title, message=f"{msg} ({status_code})")
            return None
        data = response_data["data"]
        ls = data["list"]
        rt.outpt()
        platform = [
            {
                0: "其他",
                1: "手机端",
                3: "手机端",
                5: "手机端",
                7: "手机端",
                2: "web端",
                4: "pad端",
                6: "pad端",
                33: "TV端",
            },
            {
                0: "Other",
                1: "Mobile",
                3: "Mobile",
                5: "Mobile",
                7: "Mobile",
                2: "Web",
                4: "Pad",
                6: "Pad",
                33: "TV",
            },
            {
                0: "其他",
                1: "手機端",
                3: "手機端",
                5: "手機端",
                7: "手機端",
                2: "web端",
                4: "pad端",
                6: "pad端",
                33: "TV端",
            },
            {
                0: "Other",
                1: "Mobile",
                3: "Mobile",
                5: "Mobile",
                7: "Mobile",
                2: "Web",
                4: "Pad",
                6: "Pad",
                33: "TV",
            },
            {
                0: "Other",
                1: "Mobile",
                3: "Mobile",
                5: "Mobile",
                7: "Mobile",
                2: "Web",
                4: "Pad",
                6: "Pad",
                33: "TV",
            },
            {
                0: "Other",
                1: "Mobile",
                3: "Mobile",
                5: "Mobile",
                7: "Mobile",
                2: "Web",
                4: "Pad",
                6: "Pad",
                33: "TV",
            },
            {
                0: "Other",
                1: "Mobile",
                3: "Mobile",
                5: "Mobile",
                7: "Mobile",
                2: "Web",
                4: "Pad",
                6: "Pad",
                33: "TV",
            },
            {
                0: "Other",
                1: "Mobile",
                3: "Mobile",
                5: "Mobile",
                7: "Mobile",
                2: "Web",
                4: "Pad",
                6: "Pad",
                33: "TV",
            },
            {
                0: "Other",
                1: "Mobile",
                3: "Mobile",
                5: "Mobile",
                7: "Mobile",
                2: "Web",
                4: "Pad",
                6: "Pad",
                33: "TV",
            },
            {
                0: "Other",
                1: "Mobile",
                3: "Mobile",
                5: "Mobile",
                7: "Mobile",
                2: "Web",
                4: "Pad",
                6: "Pad",
                33: "TV",
            },
            {
                0: "Other",
                1: "Mobile",
                3: "Mobile",
                5: "Mobile",
                7: "Mobile",
                2: "Web",
                4: "Pad",
                6: "Pad",
                33: "TV",
            },
            {
                0: "Other",
                1: "Mobile",
                3: "Mobile",
                5: "Mobile",
                7: "Mobile",
                2: "Web",
                4: "Pad",
                6: "Pad",
                33: "TV",
            },
            {
                0: "Other",
                1: "Mobile",
                3: "Mobile",
                5: "Mobile",
                7: "Mobile",
                2: "Web",
                4: "Pad",
                6: "Pad",
                33: "TV",
            },
        ]
        yn = [
            ("否", "是"),
            ("No", "Yes"),
            ("否", "是"),
            ("No", "Yes"),
            ("No", "Yes"),
            ("No", "Yes"),
            ("No", "Yes"),
            ("No", "Yes"),
            ("No", "Yes"),
            ("No", "Yes"),
            ("No", "Yes"),
            ("No", "Yes"),
            ("No", "Yes"),
        ]
        for i in ls:
            title = i["title"] if rt.lang != 2 else rt.to_traditional(i["title"])
            hsr = i["history"]
            aid = hsr["oid"]
            bvid = hsr["bvid"]
            pg = hsr["page"]
            cid = hsr["cid"]
            ptitle = hsr["part"]
            plf = platform[rt.lang][hsr["dt"]]
            pgs = i["videos"]
            uname = i["author_name"]
            user_id = i["author_mid"]
            vtime = i["view_at"]
            if rt.lang == 0 or rt.lang == 2 or rt.lang == 3 or rt.lang == 7:
                vt = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(vtime))
            elif rt.lang == 1 or rt.lang == 9:
                vt = time.strftime("%m-%d-%Y %H:%M:%S", time.localtime(vtime))
            elif rt.lang == 4 or rt.lang == 5 or rt.lang == 6:
                vt = time.strftime("%d-%m-%Y %H:%M:%S", time.localtime(vtime))
            progress = i["progress"]
            prgs = "%02d:%02d" % divmod(progress, 60) if progress >= 0 else ""
            duration = i["duration"]
            dura = "%02d:%02d" % divmod(duration, 60)
            badge = i["badge"]
            tag = i["tag_name"]
            fav = yn[rt.lang][i["is_fav"]]
            if rt.lang == 0:
                rt.output_text.insert(
                    INSERT,
                    f"视频标题：\t\t{title}"
                    + f"\n视频AV号：\t\tav{aid}"
                    + f"\n视频BV号：\t\t{bvid}"
                    + f"\n观看分P的CID：\t\t{cid}"
                    + f"\n观看视频分P：\t\t{pg}"
                    + f"\n视频分P标题：\t\t{ptitle}"
                    + f"\n观看平台：\t\t{plf}"
                    + f"\n视频分P总数：\t\t{pgs}"
                    + f"\n观看时间：\t\t{vt}"
                    + f"\n视频观看时长：\t\t{prgs}"
                    + f"\n视频总时长：\t\t{dura}"
                    + f"\n角标文字：\t\t{badge}"
                    + f"\n子分区名：\t\t{tag}"
                    + f"\n是否已收藏：\t\t{fav}"
                    + f"\nUP主昵称：\t\t{uname}"
                    + f"\nUP主UID：\t\t{user_id}"
                    + f"\n视频链接：\t\thttps://www.bilibili.com/video/av{aid}",
                )
            elif rt.lang == 1:
                rt.output_text.insert(
                    INSERT,
                    f"Video title:\t\t\t{title}"
                    + f"\nVideo AVID:\t\t\tav{aid}"
                    + f"\nVideo BVID:\t\t\t{bvid}"
                    + f"\nCID of current video:\t\t\t{cid}"
                    + f"\nCurrent part:\t\t\t{pg}"
                    + f"\nCurrent video title:\t\t\t{ptitle}"
                    + f"\nPlatform:\t\t\t{plf}"
                    + f"\nNumber of parts:\t\t\t{pgs}"
                    + f"\nTime of watching:\t\t\t{vt}"
                    + f"\nVideo viewing duration:\t\t\t{prgs}"
                    + f"\nTotal video duration:\t\t\t{dura}"
                    + f"\nBadge text:\t\t\t{badge}"
                    + f"\nSub partition name:\t\t\t{tag}"
                    + f"\nBookmarked:\t\t\t{fav}"
                    + f"\nUP master's nickname:\t\t\t{uname}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{aid}",
                )
            elif rt.lang == 2:
                rt.output_text.insert(
                    INSERT,
                    f"視頻標題：\t\t{rt.to_traditional(title)}"
                    + f"\n視頻AV號：\t\tav{aid}"
                    + f"\n視頻BV號：\t\t{bvid}"
                    + f"\n觀看分P的CID：\t\t{cid}"
                    + f"\n觀看視頻分P：\t\t{pg}"
                    + f"\n視頻分P標題：\t\t{rt.to_traditional(ptitle)}"
                    + f"\n觀看平臺：\t\t{plf}"
                    + f"\n視頻分P總數：\t\t{pgs}"
                    + f"\n觀看時間：\t\t{vt}"
                    + f"\n視頻觀看時長：\t\t{prgs}"
                    + f"\n視頻總時長：\t\t{dura}"
                    + f"\n角標文字：\t\t{rt.to_traditional(badge)}"
                    + f"\n子分區名：\t\t{rt.to_traditional(tag)}"
                    + f"\n是否已收藏：\t\t{fav}"
                    + f"\nUP主暱稱：\t\t{uname}"
                    + f"\nUP主UID：\t\t{user_id}"
                    + f"\n視頻連結：\t\thttps://www.bilibili.com/video/av{aid}",
                )
            elif rt.lang == 3:
                rt.output_text.insert(
                    INSERT,
                    f"Video title:\t\t\t{title}"
                    + f"\nVideo AVID:\t\t\tav{aid}"
                    + f"\nVideo BVID:\t\t\t{bvid}"
                    + f"\nCID of current video:\t\t\t{cid}"
                    + f"\nCurrent part:\t\t\t{pg}"
                    + f"\nCurrent video title:\t\t\t{ptitle}"
                    + f"\nPlatform:\t\t\t{plf}"
                    + f"\nNumber of parts:\t\t\t{pgs}"
                    + f"\nTime of watching:\t\t\t{vt}"
                    + f"\nVideo viewing duration:\t\t\t{prgs}"
                    + f"\nTotal video duration:\t\t\t{dura}"
                    + f"\nBadge text:\t\t\t{badge}"
                    + f"\nSub partition name:\t\t\t{tag}"
                    + f"\nBookmarked:\t\t\t{fav}"
                    + f"\nUP master's nickname:\t\t\t{uname}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{aid}",
                )
            elif rt.lang == 4:
                rt.output_text.insert(
                    INSERT,
                    f"Video title:\t\t\t{title}"
                    + f"\nVideo AVID:\t\t\tav{aid}"
                    + f"\nVideo BVID:\t\t\t{bvid}"
                    + f"\nCID of current video:\t\t\t{cid}"
                    + f"\nCurrent part:\t\t\t{pg}"
                    + f"\nCurrent video title:\t\t\t{ptitle}"
                    + f"\nPlatform:\t\t\t{plf}"
                    + f"\nNumber of parts:\t\t\t{pgs}"
                    + f"\nTime of watching:\t\t\t{vt}"
                    + f"\nVideo viewing duration:\t\t\t{prgs}"
                    + f"\nTotal video duration:\t\t\t{dura}"
                    + f"\nBadge text:\t\t\t{badge}"
                    + f"\nSub partition name:\t\t\t{tag}"
                    + f"\nBookmarked:\t\t\t{fav}"
                    + f"\nUP master's nickname:\t\t\t{uname}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{aid}",
                )
            elif rt.lang == 5:
                rt.output_text.insert(
                    INSERT,
                    f"Video title:\t\t\t{title}"
                    + f"\nVideo AVID:\t\t\tav{aid}"
                    + f"\nVideo BVID:\t\t\t{bvid}"
                    + f"\nCID of current video:\t\t\t{cid}"
                    + f"\nCurrent part:\t\t\t{pg}"
                    + f"\nCurrent video title:\t\t\t{ptitle}"
                    + f"\nPlatform:\t\t\t{plf}"
                    + f"\nNumber of parts:\t\t\t{pgs}"
                    + f"\nTime of watching:\t\t\t{vt}"
                    + f"\nVideo viewing duration:\t\t\t{prgs}"
                    + f"\nTotal video duration:\t\t\t{dura}"
                    + f"\nBadge text:\t\t\t{badge}"
                    + f"\nSub partition name:\t\t\t{tag}"
                    + f"\nBookmarked:\t\t\t{fav}"
                    + f"\nUP master's nickname:\t\t\t{uname}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{aid}",
                )
            elif rt.lang == 6:
                rt.output_text.insert(
                    INSERT,
                    f"Video title:\t\t\t{title}"
                    + f"\nVideo AVID:\t\t\tav{aid}"
                    + f"\nVideo BVID:\t\t\t{bvid}"
                    + f"\nCID of current video:\t\t\t{cid}"
                    + f"\nCurrent part:\t\t\t{pg}"
                    + f"\nCurrent video title:\t\t\t{ptitle}"
                    + f"\nPlatform:\t\t\t{plf}"
                    + f"\nNumber of parts:\t\t\t{pgs}"
                    + f"\nTime of watching:\t\t\t{vt}"
                    + f"\nVideo viewing duration:\t\t\t{prgs}"
                    + f"\nTotal video duration:\t\t\t{dura}"
                    + f"\nBadge text:\t\t\t{badge}"
                    + f"\nSub partition name:\t\t\t{tag}"
                    + f"\nBookmarked:\t\t\t{fav}"
                    + f"\nUP master's nickname:\t\t\t{uname}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{aid}",
                )
            elif rt.lang == 7:
                rt.output_text.insert(
                    INSERT,
                    f"Video title:\t\t\t{title}"
                    + f"\nVideo AVID:\t\t\tav{aid}"
                    + f"\nVideo BVID:\t\t\t{bvid}"
                    + f"\nCID of current video:\t\t\t{cid}"
                    + f"\nCurrent part:\t\t\t{pg}"
                    + f"\nCurrent video title:\t\t\t{ptitle}"
                    + f"\nPlatform:\t\t\t{plf}"
                    + f"\nNumber of parts:\t\t\t{pgs}"
                    + f"\nTime of watching:\t\t\t{vt}"
                    + f"\nVideo viewing duration:\t\t\t{prgs}"
                    + f"\nTotal video duration:\t\t\t{dura}"
                    + f"\nBadge text:\t\t\t{badge}"
                    + f"\nSub partition name:\t\t\t{tag}"
                    + f"\nBookmarked:\t\t\t{fav}"
                    + f"\nUP master's nickname:\t\t\t{uname}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{aid}",
                )
            elif rt.lang == 8:
                rt.output_text.insert(
                    INSERT,
                    f"Video title:\t\t\t{title}"
                    + f"\nVideo AVID:\t\t\tav{aid}"
                    + f"\nVideo BVID:\t\t\t{bvid}"
                    + f"\nCID of current video:\t\t\t{cid}"
                    + f"\nCurrent part:\t\t\t{pg}"
                    + f"\nCurrent video title:\t\t\t{ptitle}"
                    + f"\nPlatform:\t\t\t{plf}"
                    + f"\nNumber of parts:\t\t\t{pgs}"
                    + f"\nTime of watching:\t\t\t{vt}"
                    + f"\nVideo viewing duration:\t\t\t{prgs}"
                    + f"\nTotal video duration:\t\t\t{dura}"
                    + f"\nBadge text:\t\t\t{badge}"
                    + f"\nSub partition name:\t\t\t{tag}"
                    + f"\nBookmarked:\t\t\t{fav}"
                    + f"\nUP master's nickname:\t\t\t{uname}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{aid}",
                )
            elif rt.lang == 9:
                rt.output_text.insert(
                    INSERT,
                    f"Video title:\t\t\t{title}"
                    + f"\nVideo AVID:\t\t\tav{aid}"
                    + f"\nVideo BVID:\t\t\t{bvid}"
                    + f"\nCID of current video:\t\t\t{cid}"
                    + f"\nCurrent part:\t\t\t{pg}"
                    + f"\nCurrent video title:\t\t\t{ptitle}"
                    + f"\nPlatform:\t\t\t{plf}"
                    + f"\nNumber of parts:\t\t\t{pgs}"
                    + f"\nTime of watching:\t\t\t{vt}"
                    + f"\nVideo viewing duration:\t\t\t{prgs}"
                    + f"\nTotal video duration:\t\t\t{dura}"
                    + f"\nBadge text:\t\t\t{badge}"
                    + f"\nSub partition name:\t\t\t{tag}"
                    + f"\nBookmarked:\t\t\t{fav}"
                    + f"\nUP master's nickname:\t\t\t{uname}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{aid}",
                )
            elif rt.lang == 10:
                rt.output_text.insert(
                    INSERT,
                    f"Video title:\t\t\t{title}"
                    + f"\nVideo AVID:\t\t\tav{aid}"
                    + f"\nVideo BVID:\t\t\t{bvid}"
                    + f"\nCID of current video:\t\t\t{cid}"
                    + f"\nCurrent part:\t\t\t{pg}"
                    + f"\nCurrent video title:\t\t\t{ptitle}"
                    + f"\nPlatform:\t\t\t{plf}"
                    + f"\nNumber of parts:\t\t\t{pgs}"
                    + f"\nTime of watching:\t\t\t{vt}"
                    + f"\nVideo viewing duration:\t\t\t{prgs}"
                    + f"\nTotal video duration:\t\t\t{dura}"
                    + f"\nBadge text:\t\t\t{badge}"
                    + f"\nSub partition name:\t\t\t{tag}"
                    + f"\nBookmarked:\t\t\t{fav}"
                    + f"\nUP master's nickname:\t\t\t{uname}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{aid}",
                )
            elif rt.lang == 11:
                rt.output_text.insert(
                    INSERT,
                    f"Video title:\t\t\t{title}"
                    + f"\nVideo AVID:\t\t\tav{aid}"
                    + f"\nVideo BVID:\t\t\t{bvid}"
                    + f"\nCID of current video:\t\t\t{cid}"
                    + f"\nCurrent part:\t\t\t{pg}"
                    + f"\nCurrent video title:\t\t\t{ptitle}"
                    + f"\nPlatform:\t\t\t{plf}"
                    + f"\nNumber of parts:\t\t\t{pgs}"
                    + f"\nTime of watching:\t\t\t{vt}"
                    + f"\nVideo viewing duration:\t\t\t{prgs}"
                    + f"\nTotal video duration:\t\t\t{dura}"
                    + f"\nBadge text:\t\t\t{badge}"
                    + f"\nSub partition name:\t\t\t{tag}"
                    + f"\nBookmarked:\t\t\t{fav}"
                    + f"\nUP master's nickname:\t\t\t{uname}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{aid}",
                )
            elif rt.lang == 12:
                rt.output_text.insert(
                    INSERT,
                    f"Video title:\t\t\t{title}"
                    + f"\nVideo AVID:\t\t\tav{aid}"
                    + f"\nVideo BVID:\t\t\t{bvid}"
                    + f"\nCID of current video:\t\t\t{cid}"
                    + f"\nCurrent part:\t\t\t{pg}"
                    + f"\nCurrent video title:\t\t\t{ptitle}"
                    + f"\nPlatform:\t\t\t{plf}"
                    + f"\nNumber of parts:\t\t\t{pgs}"
                    + f"\nTime of watching:\t\t\t{vt}"
                    + f"\nVideo viewing duration:\t\t\t{prgs}"
                    + f"\nTotal video duration:\t\t\t{dura}"
                    + f"\nBadge text:\t\t\t{badge}"
                    + f"\nSub partition name:\t\t\t{tag}"
                    + f"\nBookmarked:\t\t\t{fav}"
                    + f"\nUP master's nickname:\t\t\t{uname}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{aid}",
                )
            rt.output_text.insert(INSERT, "\n——————————————————————————————————————————————————\n")
        rt.output_text.configure(state=DISABLED)

    def upmaster() -> None:
        for t in range(1, rt.MAX_RETRIES + 1):
            try:
                page = rt.request_api(
                    "https://member.bilibili.com/x/web/index/stat?", headers=rt.headers
                )
            except Exception as e:
                if t < rt.MAX_RETRIES:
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
                    rt.showwarning(title=rt.window_title, message=error_msgs[rt.lang])
                    return None
            else:
                break
        response_data = read_api_response(page)
        status_code = api_code(response_data)
        if status_code != 0:
            msg = api_message(response_data) if rt.lang == 0 else rt.translated_api_message(status_code, api_message(response_data))
            warning_msg = [
                f"出现错误：{msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"發生錯誤：{msg}({status_code})",
                f"エラーが発生しました：{msg}({status_code})",
                f"Ein Fehler ist aufgetreten: {msg}({status_code})",
                f"Une erreur est survenue: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
            ]
            rt.showwarning(title=rt.window_title, message=warning_msg[rt.lang])
            return None
        try:
            data = response_data["data"]
        except Exception:
            notupm = [
                "你不是UP主！",
                "You are not an UP master!",
                "你不是UP主！",
                "あなたはUPマスターではありません！",
                "You are not an UP master!",
                "You are not an UP master!",
                "You are not an UP master!",
                "You are not an UP master!",
                "You are not an UP master!",
                "You are not an UP master!",
                "You are not an UP master!",
                "You are not an UP master!",
                "You are not an UP master!",
            ]
            rt.showwarning(title=rt.window_title, message=notupm[rt.lang])
            return None
        for t in range(1, rt.MAX_RETRIES + 1):
            try:
                page2 = rt.request_api(
                    "https://api.bilibili.com/studio/up-rating/v3/rating/info?",
                    headers=rt.headers,
                )
            except Exception as e:
                if t < rt.MAX_RETRIES:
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
                    rt.showwarning(title=rt.window_title, message=error_msgs[rt.lang])
                    return None
            else:
                break
        soup2 = require_api_success(read_api_response(page2))
        data2 = soup2["data"]
        user_id = data2["mid"]
        lv = data2["level"]
        score = data2["score"]
        credit = data2["credit"]
        upd = data2.get("update_date")
        upddate = rt.time_convert(upd) if isinstance(upd, (int, float)) and upd > 0 else "—"
        rt.outpt(24)
        if rt.lang == 0:
            rt.output_text.insert(
                INSERT,
                f"用户UID：\t\t{user_id}"
                + f"\n电磁力等级：\t\t{lv}"
                + f"\n电磁力分数：\t\t{score}"
                + f"\n信用分：\t\t{credit}"
                + f"\n电磁力更新时间：\t\t{upddate}"
                + f'\n新增投币：\t\t{data["inc_coin"]}'
                + f'\n新增充电：\t\t{data["inc_elec"]}'
                + f'\n新增收藏：\t\t{data["inc_fav"]}'
                + f'\n新增点赞：\t\t{data["inc_like"]}'
                + f'\n新增分享：\t\t{data["inc_share"]}'
                + f'\n新增播放：\t\t{data["incr_click"]}'
                + f'\n新增弹幕：\t\t{data["incr_dm"]}'
                + f'\n新增粉丝：\t\t{data["incr_fans"]}'
                + f'\n新增评论：\t\t{data["incr_reply"]}'
                + f'\n总计播放：\t\t{data["total_click"]}'
                + f'\n总计投币：\t\t{data["total_coin"]}'
                + f'\n总计弹幕：\t\t{data["total_dm"]}'
                + f'\n总计充电：\t\t{data["total_elec"]}'
                + f'\n总计粉丝：\t\t{data["total_fans"]}'
                + f'\n总计收藏：\t\t{data["total_fav"]}'
                + f'\n总计点赞：\t\t{data["total_like"]}'
                + f'\n总计评论：\t\t{data["total_reply"]}'
                + f'\n总计分享：\t\t{data["total_share"]}',
            )
        elif rt.lang == 1:
            rt.output_text.insert(
                INSERT,
                f"用户UID：\t\t{user_id}"
                + f"\n电磁力等级：\t\t{lv}"
                + f"\n电磁力分数：\t\t{score}"
                + f"\n信用分：\t\t{credit}"
                + f"\n电磁力更新时间：\t\t{upddate}"
                + f'\n新增投币：\t\t{data["inc_coin"]}'
                + f'\n新增充电：\t\t{data["inc_elec"]}'
                + f'\n新增收藏：\t\t{data["inc_fav"]}'
                + f'\n新增点赞：\t\t{data["inc_like"]}'
                + f'\n新增分享：\t\t{data["inc_share"]}'
                + f'\n新增播放：\t\t{data["incr_click"]}'
                + f'\n新增弹幕：\t\t{data["incr_dm"]}'
                + f'\n新增粉丝：\t\t{data["incr_fans"]}'
                + f'\n新增评论：\t\t{data["incr_reply"]}'
                + f'\n总计播放：\t\t{data["total_click"]}'
                + f'\n总计投币：\t\t{data["total_coin"]}'
                + f'\n总计弹幕：\t\t{data["total_dm"]}'
                + f'\n总计充电：\t\t{data["total_elec"]}'
                + f'\n总计粉丝：\t\t{data["total_fans"]}'
                + f'\n总计收藏：\t\t{data["total_fav"]}'
                + f'\n总计点赞：\t\t{data["total_like"]}'
                + f'\n总计评论：\t\t{data["total_reply"]}'
                + f'\n总计分享：\t\t{data["total_share"]}',
            )
        elif rt.lang == 2:
            rt.output_text.insert(
                INSERT,
                f"使用者UID：\t\t{user_id}"
                + f"\n電磁力等級：\t\t{lv}"
                + f"\n電磁力分數：\t\t{score}"
                + f"\n信用分：\t\t{credit}"
                + f"\n電磁力更新時間：\t\t{upddate}"
                + f'\n新增投幣：\t\t{data["inc_coin"]}'
                + f'\n新增充電：\t\t{data["inc_elec"]}'
                + f'\n新增收藏：\t\t{data["inc_fav"]}'
                + f'\n新增點贊：\t\t{data["inc_like"]}'
                + f'\n新增分享：\t\t{data["inc_share"]}'
                + f'\n新增播放：\t\t{data["incr_click"]}'
                + f'\n新增彈幕：\t\t{data["incr_dm"]}'
                + f'\n新增粉絲：\t\t{data["incr_fans"]}'
                + f'\n新增評論：\t\t{data["incr_reply"]}'
                + f'\n總計播放：\t\t{data["total_click"]}'
                + f'\n總計投幣：\t\t{data["total_coin"]}'
                + f'\n總計彈幕：\t\t{data["total_dm"]}'
                + f'\n總計充電：\t\t{data["total_elec"]}'
                + f'\n總計粉絲：\t\t{data["total_fans"]}'
                + f'\n總計收藏：\t\t{data["total_fav"]}'
                + f'\n總計點贊：\t\t{data["total_like"]}'
                + f'\n總計評論：\t\t{data["total_reply"]}'
                + f'\n總計分享：\t\t{data["total_share"]}',
            )
        rt.output_text.config(state=DISABLED)

    def signin() -> None:
        page = rt.request_api(
            "https://api.live.bilibili.com/xlive/web-ucenter/v1/sign/DoSign?",
            headers=rt.headers,
        )
        response_data = read_api_response(page)
        status_code = api_code(response_data)
        if status_code != 0:
            msg = api_message(response_data) if rt.lang == 0 else rt.translated_api_message(status_code, api_message(response_data))
            warning_msg = [
                f"出现错误：{msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"發生錯誤：{msg}({status_code})",
                f"エラーが発生しました：{msg}({status_code})",
                f"Ein Fehler ist aufgetreten: {msg}({status_code})",
                f"Une erreur est survenue: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
            ]
            rt.showwarning(title=rt.window_title, message=warning_msg[rt.lang])
            return
        data = response_data["data"]
        success = [
            f'签到成功！\n获得 {data["text"]}\n{data["specialText"]}\n本月共 {data["allDays"]} 天\n本月已签到 {data["hadSignDays"]} 天',
            f'Sign in successful! \nYou have obtained {data["text"]}\n{data["specialText"]}\nDays this month: {data["allDays"]}\nDays signed in this month: {data["hadSignDays"]}',
            f'簽到成功！\n獲得 {rt.to_traditional(data["text"])}\n{rt.to_traditional(data["specialText"])}\n本月共 {data["allDays"]} 天\n本月已簽到 {data["hadSignDays"]} 天',
            f'Sign in successful! \nYou have obtained {data["text"]}\n{data["specialText"]}\nDays this month: {data["allDays"]}\nDays signed in this month: {data["hadSignDays"]}',
            f'Sign in successful! \nYou have obtained {data["text"]}\n{data["specialText"]}\nDays this month: {data["allDays"]}\nDays signed in this month: {data["hadSignDays"]}',
            f'Sign in successful! \nYou have obtained {data["text"]}\n{data["specialText"]}\nDays this month: {data["allDays"]}\nDays signed in this month: {data["hadSignDays"]}',
            f'Sign in successful! \nYou have obtained {data["text"]}\n{data["specialText"]}\nDays this month: {data["allDays"]}\nDays signed in this month: {data["hadSignDays"]}',
            f'Sign in successful! \nYou have obtained {data["text"]}\n{data["specialText"]}\nDays this month: {data["allDays"]}\nDays signed in this month: {data["hadSignDays"]}',
            f'Sign in successful! \nYou have obtained {data["text"]}\n{data["specialText"]}\nDays this month: {data["allDays"]}\nDays signed in this month: {data["hadSignDays"]}',
            f'Sign in successful! \nYou have obtained {data["text"]}\n{data["specialText"]}\nDays this month: {data["allDays"]}\nDays signed in this month: {data["hadSignDays"]}',
            f'Sign in successful! \nYou have obtained {data["text"]}\n{data["specialText"]}\nDays this month: {data["allDays"]}\nDays signed in this month: {data["hadSignDays"]}',
            f'Sign in successful! \nYou have obtained {data["text"]}\n{data["specialText"]}\nDays this month: {data["allDays"]}\nDays signed in this month: {data["hadSignDays"]}',
            f'Sign in successful! \nYou have obtained {data["text"]}\n{data["specialText"]}\nDays this month: {data["allDays"]}\nDays signed in this month: {data["hadSignDays"]}',
        ]
        rt.showinfo(title=rt.window_title, message=success[rt.lang])

    def follow(types="followings") -> None:
        vmid = rt.askinteger(title=rt.window_title, prompt="输入B站用户UID...")
        if vmid == None:
            return None
        pn = rt.askinteger(title=rt.window_title, prompt="输入查询页码（每页50个，默认为第一页）...")
        url = f"https://api.bilibili.com/x/relation/{types}?vmid={vmid}&pn={pn if pn!=None else 1}"
        for t in range(1, rt.MAX_RETRIES + 1):
            try:
                page = rt.request_api(url, headers=rt.headers)
            except Exception as e:
                if t < rt.MAX_RETRIES:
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
                    rt.showwarning(title=rt.window_title, message=error_msgs[rt.lang])
                    return None
            else:
                break
        response_data = read_api_response(page)
        status_code = api_code(response_data)
        msg = api_message(response_data)
        if status_code != 0:
            msg = msg if rt.lang == 0 else rt.translated_api_message(status_code, msg)
            warning_msg = [
                f"出现错误：{msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"發生錯誤：{msg}({status_code})",
                f"エラーが発生しました：{msg}({status_code})",
                f"Ein Fehler ist aufgetreten: {msg}({status_code})",
                f"Une erreur est survenue: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
            ]
            rt.showwarning(title=rt.window_title, message=warning_msg[rt.lang])
            return None
        data = response_data["data"]
        ls = data["list"]
        if len(ls) == 0:
            rt.showwarning(
                title=rt.window_title,
                message="查询结果为空，可能查询超出了限定范围或没有那么多关注的用户。",
            )
            return None
        rt.outpt()
        attempt_msg = [
            f"请求共尝试了{t}次。\n",
            f"The request was attempted {t} time(s).\n",
            f"請求共嘗試了{t}次。\n",
            f"The request was attempted {t} times.\n",
            f"The request was attempted {t} times.\n",
            f"The request was attempted {t} times.\n",
            f"The request was attempted {t} times.\n",
            f"The request was attempted {t} times.\n",
            f"The request was attempted {t} times.\n",
            f"The request was attempted {t} times.\n",
            f"The request was attempted {t} times.\n",
            f"The request was attempted {t} times.\n",
            f"Permintaan itu dicoba untuk {t} kali.\n",
        ]
        rt.output_text.insert(INSERT, attempt_msg[rt.lang])
        for i in ls:
            user_id = i["mid"]
            attribute = attb[rt.lang][i["attribute"]]
            mtime = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(i["mtime"]))
            special = i["special"]
            uname = i["uname"]
            signature = i["signature"]
            official = i["official_verify"]
            offtype = official["type"]
            offdesc = official["desc"]
            vip = i["vip"]
            vtext = vip["Label"]["text"]
            offi = [
                {-1: "无", 0: "个人认证", 1: "机构认证"},
                {-1: "无", 0: "个人认证", 1: "机构认证"},
                {-1: "無", 0: "個人認證", 1: "機構認證"},
            ]
            if rt.lang == 0:
                rt.output_text.insert(
                    INSERT,
                    f"昵称：\t\t{uname}"
                    + f"\nUID：\t\t{user_id}"
                    + f"\n关系状态：\t\t{attribute}"
                    + f"\n关注时间：\t\t{mtime}"
                    + f'\n是否特别关注：\t\t{"是" if special else "否"}'
                    + f"\n用户签名：\n{signature}"
                    + f"\n认证状态：\t\t{offi[0][offtype]}：{offdesc}"
                    + f'\n大会员状态：\t\t{vtext if len(vtext)!=0 else "无"}'
                    + f"\n主页链接：\t\thttps://space.bilibili.com/{user_id}",
                )
            elif rt.lang == 2:
                rt.output_text.insert(
                    INSERT,
                    f"暱稱：\t\t{uname}"
                    + f"\nUID：\t\t{user_id}"
                    + f"\n關係狀態：\t\t{attribute}"
                    + f"\n關注時間：\t\t{mtime}"
                    + f'\n是否特別關注：\t\t{"是" if special else "否"}'
                    + f"\n使用者簽名：\n{rt.to_traditional(signature)}"
                    + f"\n認證狀態：\t\t{offi[2][offtype]}：{rt.to_traditional(offdesc)}"
                    + f'\n大會員狀態：\t\t{rt.foreign.lang1[vtext][1] if len(vtext)!=0 else "無"}'
                    + f"\n主頁連結：\t\thttps://space.bilibili.com/{user_id}",
                )
            rt.output_text.insert(INSERT, "\n————————————————————————————————————————————————————\n")
        rt.output_text.config(state=DISABLED)

    def check_follower_changes():
        from queue import Empty, Queue

        if not rt.requests_available:
            rt.showwarning(title=rt.window_title, message="缺少 requests 依赖 / The requests package is required")
            return
        text_language = rt.lang
        title = follower_change_labels[text_language]
        labels = {
            rt.LANG_CN: ("正在采集…", "已建立首次基准", "本次采集到的 UID 数", "疑似新增粉丝 UID", "疑似取关或已手动移除的 UID", "已保存至", "采集未完成",
                      "接口可能只返回部分粉丝。请在哔哩哔哩手动核对这些变动。"),
            rt.LANG_TC: ("正在收集…", "已建立首次基準", "本次取得的 UID 數", "疑似新增粉絲 UID", "疑似取消追蹤或已手動移除的 UID", "已儲存至", "收集未完成",
                      "介面可能只回傳部分粉絲。請在嗶哩嗶哩手動確認這些變動。"),
            rt.LANG_JP: ("取得中…", "初回の一覧を保存しました", "取得した UID 数", "新規フォロワー候補 UID", "フォロー解除または手動削除の可能性がある UID", "保存先", "取得できませんでした",
                      "一部のフォロワーしか取得できない場合があります。変更内容をBilibiliでご確認ください。"),
        }.get(text_language, ("Collecting…", "Initial baseline saved", "UIDs collected", "Suspected new follower UIDs",
                             "UIDs that may have unfollowed or been manually removed", "Saved to", "Collection failed",
                             "The API may return only part of your follower list. Please verify these changes manually in Bilibili."))
        collecting, baseline, current, added, removed, saved, failed, verify_note = labels
        result_queue = Queue()
        request_headers = rt.headers.copy()
        cookies = rt.requests.cookies.copy()
        if rt.console is not None:
            rt.showinfo(message=collecting)
        else:
            changes_button.configure(state=DISABLED, text=collecting)

        def worker():
            try:
                with rt.rq.Session() as session:
                    session.cookies.update(cookies)
                    result_queue.put((True, collect_follower_changes(session.get, request_headers)))
            except (APIError, OSError) as error:
                result_queue.put((False, str(error)))

        def display_result(success, result):
            if rt.console is None and changes_button.winfo_exists():
                changes_button.configure(state=NORMAL, text=title)
            if not success:
                rt.showwarning(title=title, message=f"{failed}\n{result}", parent=rt.loading_window)
                return
            path, snapshot = result
            output = [f"UID: {snapshot['account_uid']}", f"{current}: {len(snapshot['follower_uids'])}"]
            if snapshot["previous_collected_at"] is None:
                output.append(baseline)
            else:
                for label, key in ((added, "suspected_new_follower_uids"), (removed, "suspected_unfollowed_uids")):
                    uids = snapshot[key]
                    output.extend((f"{label} ({len(uids)})", ", ".join(map(str, uids)) or "—"))
            output.extend(("", verify_note, f"{saved}: {path}"))
            rt.outsmall()
            rt.output_window.title(title)
            rt.output_text.insert(INSERT, "\n".join(output))
            rt.output_text.configure(state=DISABLED)

        if rt.console is not None:
            worker()
            display_result(*result_queue.get_nowait())
            return

        def poll():
            try:
                result = result_queue.get_nowait()
            except Empty:
                rt.loading_window.after(100, poll)
            else:
                display_result(*result)

        threading.Thread(target=worker, daemon=True).start()
        rt.loading_window.after(100, poll)

    follower_change_labels = (
        "检索用户粉丝变动情况", "Compare follower changes", "檢索使用者粉絲變動",
        "フォロワーの増減を確認", "Follower-Änderungen prüfen", "Comparer les abonnés",
        "ตรวจสอบการเปลี่ยนแปลงของผู้ติดตาม", "팔로워 변동 확인", "Сравнить список подписчиков",
        "Kiểm tra thay đổi người theo dõi", "Comparar alterações de seguidores",
        "Comparar cambios de seguidores", "Bandingkan perubahan pengikut",
    )
    fans = lambda: follow(types="followers")
    callbacks = (juryqualify, blacklist, history, watch_later, upmaster, signin, follow, fans, check_follower_changes)
    labels = (*tool_labels[rt.lang], follower_change_labels[rt.lang])
    buttons = rt.tool_menu(rt.menu_items[rt.lang]["luop"][0], zip(labels, callbacks))
    changes_button = buttons[-1] if buttons else None


def login_qrcode() -> None:
    if rt.requests_available:
        if rt.console is not None:
            rt.console.qr_login(rt.requests, rt.rq.Session, rt.headers)
            return
        open_qr_login(rt.loading_window, rt.requests, rt.rq.Session, rt.headers,
                      rt.current_menu["login"][0], rt.lang, rt.default_font, rt.dpi_scale)


def login_cookies() -> None:
    if rt.requests_available:
        prompt_cookie_login(rt.loading_window, rt.requests, rt.rq.Session, rt.headers, rt.window_title, rt.lang,
                            ask_string=rt.askstring, warn=rt.showwarning, info=rt.showinfo)
