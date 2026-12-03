"""Toolbox lookup tools."""

from tkinter import DISABLED, INSERT

from . import app_runtime as rt
from .bili_api import APIError, api_code, api_data, api_message, read_api_response


def query_user_info() -> None:  # 查询用户信息
    uid_prompt = [
        "输入B站UID...",
        "Input Bilibili User ID...",
        "輸入B站UID...",
        "BilibiliユーザーIDを入力...",
        "Bitte geben Sie die Bilibili-Benutzer-ID ein...",
        "Entrez l’ID utilisateur Bilibili...",
        "ใส่ ID ผู้ใช้ Bilibili...",
        "Bilibili 사용자 ID 입력...",
        "Введите идентификатор пользователя...",
        "Nhập ID người dùng Bilibili...",
        "Input Bilibili User ID...",
        "Input Bilibili User ID...",
        "Input Bilibili User ID...",
    ]
    user_id = rt.askinteger(title=rt.window_title, prompt=uid_prompt[rt.lang], minvalue=1)
    if user_id is None:
        return
    url = f"https://space.bilibili.com/{user_id}"
    try:
        result = api_data(rt.request_api(
            "https://api.bilibili.com/x/web-interface/card",
            params={"mid": user_id}, headers={**rt.headers, "Referer": url + "/"}, timeout=8,
        ))
        card = result.get("card")
        if not isinstance(card, dict) or not card.get("name"):
            raise APIError("No user card returned")
    except (OSError, ValueError) as error:
        rt.showwarning(title=rt.window_title, message=str(error))
        return

    def localize(value):
        translations = rt.foreign.lang1.get(value) if rt.foreign_available and rt.lang else None
        return translations[rt.lang - 1] if translations and len(translations) >= rt.lang else value

    t = 1
    nickname = card["name"]
    gender = localize(card.get("sex") or "—")
    signature = card.get("sign") or card.get("signature") or ""
    if rt.lang == rt.LANG_TC:
        signature = rt.to_traditional(signature)
    lv = (card.get("level_info") or {}).get("current_level", "—")
    birthday = card.get("birthday") or "—"
    fans = result.get("follower", card.get("fans", "—"))
    follow = card.get("friend", card.get("attention", "—"))
    vip = card.get("vip") or {}
    vip_label = vip.get("label") or vip.get("Label") or {}
    vip_status = localize(vip_label.get("text") or {0: "未开通或已过期", 1: "Active"}.get(vip.get("vipStatus"), "—"))
    official = card.get("Official") or card.get("official") or {}
    verification_status = official.get("title") or localize("未认证")
    states = {0: "正常", -2: "被封禁"} if rt.lang in (rt.LANG_CN, rt.LANG_TC) else {0: "Normal", -2: "Banned"}
    account_status = states.get(card.get("spacesta"), "—")
    if rt.lang == 0:
        output_message = (
            f"请求共尝试了{t}次。"
            + f"\n昵称：\t\t{nickname}"
            + f"\nUID：\t\t{user_id}"
            + f"\n性别：\t\t{gender}"
            + f"\n大会员状态：\t\t{vip_status}"
            + f"\n认证状态：\t\t{verification_status}"
            + f"\n账号状态：\t\t{account_status}"
            + f"\n粉丝数：\t\t{fans}"
            + f"\n关注数：\t\t{follow}"
            + f"\n签名：\n{signature}"
            + f"\n等级：\t\t{lv}"
            + f"\n生日：\t\t{birthday}"
            + f"\nB站空间：\t\t{url}"
        )
    elif rt.lang == 1:
        output_message = (
            f"The request was attempted {t} time(s)."
            + f"\nNickname:\t\t\t{nickname}"
            + f"\nUID:\t\t\t{user_id}"
            + f"\nGender:\t\t\t{gender}"
            + f"\nBig Member status:\t\t\t{vip_status}"
            + f"\nCertification status:\t\t\t{verification_status}"
            + f"\nAccount Status:\t\t\t{account_status}"
            + f"\nFans count:\t\t\t{fans}"
            + f"\nFollow count:\t\t\t{follow}"
            + f"\nSign:\n{signature}"
            + f"\nLevel:\t\t\t{lv}"
            + f"\nBirthday: \t\t\t{birthday}"
            + f"\nBilibili space link:\t\t\t{url}"
        )
    elif rt.lang == 2:
        output_message = (
            f"請求共嘗試了{t}次。"
            + f"\n暱稱：\t\t{nickname}"
            + f"\nUID：\t\t{user_id}"
            + f"\n性別：\t\t{gender}"
            + f"\n大會員狀態：\t\t{vip_status}"
            + f"\n認證狀態：\t\t{verification_status}"
            + f"\n賬號狀態：\t\t{account_status}"
            + f"\n粉絲數：\t\t{fans}"
            + f"\n關注數：\t\t{follow}"
            + f"\n簽名：\n{signature}"
            + f"\n等級：\t\t{lv}"
            + f"\n生日：\t\t{birthday}"
            + f"\nB站空間：\t\t{url}"
        )
    elif rt.lang == 3:
        output_message = (
            f"The request was attempted {t} times."
            + f"\nユーザー名：\t\t{nickname}"
            + f"\nUID：\t\t{user_id}"
            + f"\nジェンダー：\t\t{gender}"
            + f"\nビッグメンバーのステータス：\t\t{vip_status}"
            + f"\n認証取得状況：\t\t{verification_status}"
            + f"\nアカウントステータス：\t\t{account_status}"
            + f"\nファン数：\t\t{fans}"
            + f"\nフォローするユーザーの数：\t\t{follow}"
            + f"\n署名：\n{signature}"
            + f"\n等級：\t\t{lv}"
            + f"\n誕生日：\t\t{birthday}"
            + f"\n空間リンク：\t\t{url}"
        )
    elif rt.lang == 4:
        output_message = (
            f"Die Anfrage wurde {t} Mal versucht."
            + f"\nNutzername:\t\t\t{nickname}"
            + f"\nUID:\t\t\t{user_id}"
            + f"\nGeschlecht:\t\t\t{gender}"
            + f"\nBig-Member-Status:\t\t\t{vip_status}"
            + f"\nStatus der Zertifizierung:\t\t\t{verification_status}"
            + f"\nKontostatus:\t\t\t{account_status}"
            + f"\nAnzahl der Follower:\t\t\t{fans}"
            + f"\nAnzahl der gefolgten Konten:\t\t\t{follow}"
            + f"\nSignatur:\n{signature}"
            + f"\nNiveau:\t\t\t{lv}"
            + f"\nGeburtstag: \t\t\t{birthday}"
            + f"\nLink des Bilibili-Raums:\t\t\t{url}"
        )
    elif rt.lang == 5:
        output_message = (
            f"The request was attempted {t} time(s)."
            + f"\nNom d’utilisateur:\t\t\t{nickname}"
            + f"\nUID:\t\t\t{user_id}"
            + f"\nGenre:\t\t\t{gender}"
            + f"\nStatut Big Member:\t\t\t{vip_status}"
            + f"\nStatut de la certification:\t\t\t{verification_status}"
            + f"\nStatut du compte:\t\t\t{account_status}"
            + f"\nNombre de fans:\t\t\t{fans}"
            + f"\nNombre d’abonnements:\t\t\t{follow}"
            + f"\nSignature :\n{signature}"
            + f"\nNiveau:\t\t\t{lv}"
            + f"\nAnniversaire: \t\t\t{birthday}"
            + f"\nLien de l’espace Bilibili:\t\t\t{url}"
        )
    elif rt.lang == 6:
        output_message = (
            f"The request was attempted {t} time(s)."
            + f"\nชื่อผู้ใช้:\t\t\t{nickname}"
            + f"\nยูไอดี:\t\t\t{user_id}"
            + f"\nเพศ:\t\t\t{gender}"
            + f"\nสถานะสมาชิกขนาดใหญ่:\t\t\t{vip_status}"
            + f"\nสถานะการรับรอง:\t\t\t{verification_status}"
            + f"\nสถานะบัญชี:\t\t\t{account_status}"
            + f"\nจํานวนแฟนๆ:\t\t\t{fans}"
            + f"\nจํานวนเงินที่ติดตาม:\t\t\t{follow}"
            + f"\nสัญลักษณ์:\n{signature}"
            + f"\nระดับ:\t\t\t{lv}"
            + f"\nวันเกิด: \t\t\t{birthday}"
            + f"\nลิงก์พื้นที่ Bilibili:\t\t\t{url}"
        )
    elif rt.lang == 7:
        output_message = (
            f"The request was attempted {t} time(s)."
            + f"\n사용자 이름:\t\t\t{nickname}"
            + f"\n사용자 ID:\t\t\t{user_id}"
            + f"\n성별:\t\t\t{gender}"
            + f"\n빅 회원 상태:\t\t\t{vip_status}"
            + f"\n인증현황:\t\t\t{verification_status}"
            + f"\n계정 상태:\t\t\t{account_status}"
            + f"\n팬 금액:\t\t\t{fans}"
            + f"\n팔로우 금액:\t\t\t{follow}"
            + f"\n기호:\n{signature}"
            + f"\n수준:\t\t\t{lv}"
            + f"\n생일: \t\t\t{birthday}"
            + f"\n빌리빌리 스페이스 링크:\t\t\t{url}"
        )
    elif rt.lang == 8:
        output_message = (
            f"The request was attempted {t} time(s)."
            + f"\nNickname:\t\t\t{nickname}"
            + f"\nUID:\t\t\t{user_id}"
            + f"\nGender:\t\t\t{gender}"
            + f"\nBig Member status:\t\t\t{vip_status}"
            + f"\nCertification status:\t\t\t{verification_status}"
            + f"\nAccount Status:\t\t\t{account_status}"
            + f"\nFans count:\t\t\t{fans}"
            + f"\nFollow count:\t\t\t{follow}"
            + f"\nSign:\n{signature}"
            + f"\nLevel:\t\t\t{lv}"
            + f"\nBirthday: \t\t\t{birthday}"
            + f"\nBilibili space link:\t\t\t{url}"
        )
    elif rt.lang == 9:
        output_message = (
            f"The request was attempted {t} time(s)."
            + f"\nTên đăng nhập:\t\t\t{nickname}"
            + f"\nUID:\t\t\t{user_id}"
            + f"\nGiống:\t\t\t{gender}"
            + f"\nTrạng thái thành viên lớn:\t\t\t{vip_status}"
            + f"\nTình trạng chứng nhận:\t\t\t{verification_status}"
            + f"\nTrạng thái tài khoản:\t\t\t{account_status}"
            + f"\nSố tiền người hâm mộ:\t\t\t{fans}"
            + f"\nTheo dõi số tiền:\t\t\t{follow}"
            + f"\nDấu:\n{signature}"
            + f"\nMức:\t\t\t{lv}"
            + f"\nSinh nhật: \t\t\t{birthday}"
            + f"\nLiên kết không gian Bilibili:\t\t\t{url}"
        )
    elif rt.lang == 10:
        output_message = (
            f"The request was attempted {t} time(s)."
            + f"\nNickname:\t\t\t{nickname}"
            + f"\nUID:\t\t\t{user_id}"
            + f"\nGender:\t\t\t{gender}"
            + f"\nBig Member status:\t\t\t{vip_status}"
            + f"\nCertification status:\t\t\t{verification_status}"
            + f"\nAccount Status:\t\t\t{account_status}"
            + f"\nFans count:\t\t\t{fans}"
            + f"\nFollow count:\t\t\t{follow}"
            + f"\nSign:\n{signature}"
            + f"\nLevel:\t\t\t{lv}"
            + f"\nBirthday: \t\t\t{birthday}"
            + f"\nBilibili space link:\t\t\t{url}"
        )
    elif rt.lang == 11:
        output_message = (
            f"The request was attempted {t} time(s)."
            + f"\nNickname:\t\t\t{nickname}"
            + f"\nUID:\t\t\t{user_id}"
            + f"\nGender:\t\t\t{gender}"
            + f"\nBig Member status:\t\t\t{vip_status}"
            + f"\nCertification status:\t\t\t{verification_status}"
            + f"\nAccount Status:\t\t\t{account_status}"
            + f"\nFans count:\t\t\t{fans}"
            + f"\nFollow count:\t\t\t{follow}"
            + f"\nSign:\n{signature}"
            + f"\nLevel:\t\t\t{lv}"
            + f"\nBirthday: \t\t\t{birthday}"
            + f"\nBilibili space link:\t\t\t{url}"
        )
    elif rt.lang == 12:
        output_message = (
            f"Permintaan itu dicoba untuk {t} kali."
            + f"\nNickname:\t\t\t{nickname}"
            + f"\nUID:\t\t\t{user_id}"
            + f"\nGender:\t\t\t{gender}"
            + f"\nBig Member status:\t\t\t{vip_status}"
            + f"\nCertification status:\t\t\t{verification_status}"
            + f"\nAccount Status:\t\t\t{account_status}"
            + f"\nFans count:\t\t\t{fans}"
            + f"\nFollow count:\t\t\t{follow}"
            + f"\nSign:\n{signature}"
            + f"\nLevel:\t\t\t{lv}"
            + f"\nBirthday: \t\t\t{birthday}"
            + f"\nBilibili space link:\t\t\t{url}"
        )
    if rt.lang == 0:
        try:
            output_message += "\n" + rt.UsersEgg.eggd[int(user_id)]
        except Exception:
            pass
    rt.outsmall()
    rt.output_text.insert(INSERT, output_message)
    rt.output_text.configure(state=DISABLED)


def check_nickname() -> None:  # 查询昵称是否可用
    notice=[
        "6月20日测试时，此功能所用api已经出现异常，无论如何都会显示昵称可注册。请等待后续版本修复。",
        "On June 20th, during testing, the API used for this feature had already encountered an exception, and regardless, it would display that the nickname can be registered. Please wait for future versions to fix.",
        "6月20日測試時，此功能所用api已經出現異常，無論如何都會顯示暱稱可註冊。請等待後續版本修復。",
        "On June 20th, during testing, the API used for this feature had already encountered an exception, and regardless, it would display that the nickname can be registered. Please wait for future versions to fix.",
        "On June 20th, during testing, the API used for this feature had already encountered an exception, and regardless, it would display that the nickname can be registered. Please wait for future versions to fix.",
        "On June 20th, during testing, the API used for this feature had already encountered an exception, and regardless, it would display that the nickname can be registered. Please wait for future versions to fix.",
        "On June 20th, during testing, the API used for this feature had already encountered an exception, and regardless, it would display that the nickname can be registered. Please wait for future versions to fix.",
        "On June 20th, during testing, the API used for this feature had already encountered an exception, and regardless, it would display that the nickname can be registered. Please wait for future versions to fix.",
        "On June 20th, during testing, the API used for this feature had already encountered an exception, and regardless, it would display that the nickname can be registered. Please wait for future versions to fix.",
        "On June 20th, during testing, the API used for this feature had already encountered an exception, and regardless, it would display that the nickname can be registered. Please wait for future versions to fix.",
        "On June 20th, during testing, the API used for this feature had already encountered an exception, and regardless, it would display that the nickname can be registered. Please wait for future versions to fix.",
        "On June 20th, during testing, the API used for this feature had already encountered an exception, and regardless, it would display that the nickname can be registered. Please wait for future versions to fix.",
        "On June 20th, during testing, the API used for this feature had already encountered an exception, and regardless, it would display that the nickname can be registered. Please wait for future versions to fix.",
    ]
    rt.showwarning(title=rt.window_title, message=notice[rt.lang])
    nniptl = [
        "输入一个昵称检查可用性...",
        "Input a nickname to check if it can be used...",
        "輸入一個暱稱檢查是否可用...",
        "ニックネームを入力して、使用できるかどうかを確認します...",
        "Geben Sie einen Spitznamen ein, um zu prüfen, ob er verwendet werden kann...",
        "Entrez un pseudo pour vérifier s’il peut être utilisé...",
        "Input a nickname to check if it can be used...",
        "Input a nickname to check if it can be used...",
        "Input a nickname to check if it can be used...",
        "Input a nickname to check if it can be used...",
        "Input a nickname to check if it can be used...",
        "Input a nickname to check if it can be used...",
        "Input a nickname to check if it can be used...",
    ]
    name = rt.askstring(title=rt.window_title, prompt=nniptl[rt.lang])
    if name == None:
        return None
    url = "https://passport.bilibili.com/web/generic/check/nickname?nickName=" + name
    for t in range(1, rt.MAX_RETRIES + 1):
        try:
            pg = rt.request_api(url, headers=rt.headers)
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
    response_data = read_api_response(pg)
    codes = api_code(response_data)
    if codes == 0:
        available_list = [
            "昵称可用",
            "Nickname can be used",
            "暱稱可用",
            "ニックネームは使用できます",
            "Spitzname kann verwendet werden",
            "Le surnom peut être utilisé",
            "Nickname can be used",
            "Nickname can be used",
            "Nickname can be used",
            "Nickname can be used",
            "Nickname can be used",
            "Nickname can be used",
            "Nickname can be used",
        ]
        rt.showinfo(title=rt.window_title, message=available_list[rt.lang])
    else:
        msg = api_message(response_data) if rt.lang == 0 else rt.translated_api_message(codes, api_message(response_data))
        unavailable = [
            f"昵称不可用\n原因：{msg}({codes})",
            f"Nickname cannot be used\nReason: {msg}({codes})",
            f"暱稱不可用\n原因：{msg}({codes})",
            f"ニックネームは使用できません\n理由：{msg}({codes})",
            f"Spitzname kann nicht verwendet werden\nGrund: {msg}({codes})",
            f"Le surnom ne peut pas être utilisé\nRaison: {msg}({codes})",
            f"Nickname cannot be used\nReason: {msg}({codes})",
            f"Nickname cannot be used\nReason: {msg}({codes})",
            f"Nickname cannot be used\nReason: {msg}({codes})",
            f"Nickname cannot be used\nReason: {msg}({codes})",
            f"Nickname cannot be used\nReason: {msg}({codes})",
            f"Nickname cannot be used\nReason: {msg}({codes})",
            f"Nickname cannot be used\nReason: {msg}({codes})",
        ]
        rt.showerror(title=rt.window_title, message=unavailable[rt.lang])


def query_audio_info() -> None:  # 查询音频信息
    sid = rt.askinteger(title=rt.window_title, prompt="输入B站音频AUID（不加au）")
    if sid == None:
        return None
    sid = str(sid)
    url = "https://www.bilibili.com/audio/music-service-c/web/song/info?sid=" + sid
    page = rt.request_api(url, headers=rt.headers)
    response_data = read_api_response(page)
    status_code = api_code(response_data)
    if status_code != 0:
        msg = api_message(response_data) if rt.lang == 0 else rt.translated_api_message(status_code, api_message(response_data))
        rt.showwarning(title=rt.window_title, message=f"{msg} ({status_code})")
        return None
    else:
        data = response_data["data"]
        detail_url = "https://www.bilibili.com/audio/au" + sid
        user_id = data.get("uid", data.get("user_id", "—"))
        uname = data["uname"]
        title = data["title"]
        description = data["intro"]
        avid = data["aid"]
        if avid == 0:
            avid, bvid = "无", "无"
        else:
            avid = str(avid)
            bvid = data["bvid"]
        rt.outsmall()
        rt.output_text.insert(
            INSERT,
            f"音频标题：\t\t{title}"
            + f"\n音频简介：\n{description}"
            + f"\n关联视频AV号：\t\t{avid}"
            + f"\n关联视频BV号：\t\t{bvid}"
            + f"\nUP主昵称：\t\t{uname}"
            + f"\nUP主UID：\t\t{user_id}"
            + f"\n音频链接：\t\t{detail_url}",
        )
        rt.output_text.config(state=DISABLED)


def query_liveroom_info() -> None:  # 查询直播间信息（直播间ID）
    rid = rt.askinteger(title=rt.window_title, prompt="输入直播间ID...")
    if rid == None:
        return None
    rid = str(rid)
    url = "https://api.live.bilibili.com/room/v1/Room/get_info?room_id=" + rid
    page = rt.request_api(url, headers=rt.headers)
    response_data = read_api_response(page)
    status_code = api_code(response_data)
    if status_code != 0:
        msg = api_message(response_data) if rt.lang == 0 else rt.translated_api_message(status_code, api_message(response_data))
        rt.showwarning(title=rt.window_title, message=f"{msg} ({status_code})")
        return None
    else:
        data = response_data["data"]
        user_id = data["user_id"]
        rid = data["room_id"]
        if data["short_id"] == 0:
            shortid = "无短号"
        else:
            shortid = data["short_id"]
        prid = data["parent_area_id"]
        prea = data["parent_area_name"]
        arid = data["area_id"]
        area = data["area_name"]
        title = data["title"]
        livt = data["live_time"]
        if livt == "0000-00-00 00:00:00":
            livt = "未开播"
        badgedict = {"v_company": "机构认证：", "v_person": "个人认证："}
        badge = (data.get("new_pendants") or {}).get("badge")
        desc = data["description"]
        badg = ""
        if badge == None:
            badg += "未认证"
        else:
            badg += badgedict.get(badge.get("name"), "") + (badge.get("desc") or "")
        rt.outsmall()
        rt.output_text.insert(
            INSERT,
            f"直播间标题：\t\t{title}"
            + f"\n直播间简介：\n{desc}"
            + f"\n开播时间：\t\t{livt}"
            + f"\n分区：\t\t{area}（{arid}）"
            + f"\n父分区：\t\t{prea}（{prid}）"
            + f"\n播主UID：\t\t{user_id}"
            + f"\n直播间号：\t\t{rid}"
            + f"\n直播间短号：\t\t{shortid}",
        )
        rt.output_text.config(state=DISABLED)


def query_user_liveroom() -> None:  # 查询用户对应直播间信息
    user_id = rt.askinteger(title=rt.window_title, prompt="输入播主UID...")
    if user_id == None:
        return None
    user_id = str(user_id)
    url = "https://api.live.bilibili.com/live_user/v1/Master/info?uid=" + user_id
    response_data = read_api_response(rt.request_api(url, headers=rt.headers))
    status_code = api_code(response_data)
    if status_code != 0:
        emsg = api_message(response_data)
        rt.showwarning(title=rt.window_title, message="发生错误：" + emsg + "(" + str(status_code) + ")")
    else:
        data = response_data["data"]
        uname = data["info"]["uname"]
        lv = data["exp"]["master_level"]["level"]
        fans = data["follower_num"]
        rid = data["room_id"]
        medalname = data["medal_name"]
        news = data.get("room_news") or {}
        content = news.get("content") or "—"
        ctime = news.get("ctime") or "—"
        rt.outsmall()
        rt.output_text.insert(
            INSERT,
            f"播主昵称：\t\t{uname}"
            + f"\n播主UID：\t\t{user_id}"
            + f"\n播主直播等级：\t\t{lv}"
            + f"\n粉丝数：\t\t{fans}"
            + f"\n粉丝勋章名称：\t\t{medalname}"
            + f"\n直播间公告：\n{content}"
            + f"\n公告发布时间：\t\t{ctime}"
            + f"\n直播间号：\t\t{rid}",
        )
        rt.output_text.config(state=DISABLED)
