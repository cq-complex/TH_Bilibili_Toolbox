"""Toolbox video tools."""

import time
from tkinter import DISABLED, INSERT

from . import app_runtime as rt
from .bili_api import api_code, api_message, read_api_response
from .home_ui import COMMENT_OPTIONS


def query_video_info() -> None:  # 查询视频信息
    inptl = [
        "输入B站视频av号或BV号或者链接（不加av或BV按av号算，链接目前只支持BV）...",
        "Input Bilibili video AVID, BVID, or link (Without AV or BV at the beginning of the ID, it will be treated as an AVID. Link only supports BVID)...",
        "輸入B站影片av號或BV號或者連結（不加av或BV按av號算，連結目前只支援BV）...",
        "Input Bilibili video AVID, BVID, or link (Without AV or BV at the beginning of the ID, it will be treated as an AVID. Link only supports BVID)...",
        "Input Bilibili video AVID, BVID, or link (Without AV or BV at the beginning of the ID, it will be treated as an AVID. Link only supports BVID)...",
        "Input Bilibili video AVID, BVID, or link (Without AV or BV at the beginning of the ID, it will be treated as an AVID. Link only supports BVID)...",
        "Input Bilibili video AVID, BVID, or link (Without AV or BV at the beginning of the ID, it will be treated as an AVID. Link only supports BVID)...",
        "Input Bilibili video AVID, BVID, or link (Without AV or BV at the beginning of the ID, it will be treated as an AVID. Link only supports BVID)...",
        "Input Bilibili video AVID, BVID, or link (Without AV or BV at the beginning of the ID, it will be treated as an AVID. Link only supports BVID)...",
        "Input Bilibili video AVID, BVID, or link (Without AV or BV at the beginning of the ID, it will be treated as an AVID. Link only supports BVID)...",
        "Input Bilibili video AVID, BVID, or link (Without AV or BV at the beginning of the ID, it will be treated as an AVID. Link only supports BVID)...",
        "Input Bilibili video AVID, BVID, or link (Without AV or BV at the beginning of the ID, it will be treated as an AVID. Link only supports BVID)...",
        "Input Bilibili video AVID, BVID, or link (Without AV or BV at the beginning of the ID, it will be treated as an AVID. Link only supports BVID)...",
    ]
    vid = rt.askstring(title=rt.window_title, prompt=inptl[rt.lang])
    if vid == None:
        return None
    lvid2 = ["av", "BV", "bv"]
    if vid[:4] == "http":
        try:
            vid = vid[vid.index("BV") :][:12]
        except Exception:
            vid = "ytdb"
    while vid != None and vid[0:2] not in lvid2 and not vid.isnumeric():
        if rt.lang == 0:
            rt.showwarning(title=rt.window_title, message="请重新输入")
            vid = rt.askstring(
                title=rt.window_title,
                prompt="输入B站视频av号或BV号或者链接（不加av或BV按av号算，链接目前只支持BV）...",
            )
        elif rt.lang == 1:
            rt.showwarning(title=rt.window_title, message="Please reinput")
            vid = rt.askstring(
                title=rt.window_title,
                prompt="Input Bilibili video AVID, BVID, or link (Without AV or BV at the beginning of the ID, it will be treated as an AVID. Link only supports BVID)......",
            )
        if vid == None:
            return None
        if vid[:4] == "http":
            try:
                vid = vid[vid.index("BV") :][:12]
            except Exception:
                vid = "ytdb"
    else:
        if vid == None:
            return None
        if vid[0:2] == "av" or vid[0:2] == "BV" or vid[0:2] == "bv":
            url = "https://www.bilibili.com/video/" + vid
        elif vid[0:1] in rt.lvid1:
            url = "https://www.bilibili.com/video/av" + vid
        if vid[0:2] == "av":
            avid = vid[2:]
            detail_url = "https://api.bilibili.com/x/web-interface/view?aid=" + avid
        elif vid[0:1] in rt.lvid1:
            avid = vid
            detail_url = "https://api.bilibili.com/x/web-interface/view?aid=" + vid
        elif vid[0:2] == "BV" or vid[0:2] == "bv":
            detail_url = "https://api.bilibili.com/x/web-interface/view?bvid=" + vid
        else:
            detail_url = "https://api.bilibili.com/x/web-interface/view?aid=1145141919810899999999999"
        for t in range(1, rt.MAX_RETRIES + 1):
            try:
                page2 = rt.request_api(detail_url, headers=rt.headers)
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
        soup2 = read_api_response(page2)
        status_code = api_code(soup2)
        if status_code != 0:
            msge = api_message(soup2)
            if rt.lang != 0:
                msge = rt.translated_api_message(status_code, msge)
            if msge == "啥都木有":
                if rt.lang == 0:
                    msge = "视频不存在"
                elif rt.lang == 1:
                    msge = "The video does not exist"
            rt.showwarning(title=rt.window_title, message=f"{msge} ({status_code})")
            return
        else:
            data2 = soup2["data"]
            vid = data2["bvid"]
            avid = data2["aid"]
            evaluate = data2["desc"]
            tit = data2["title"]
            dura = "%02d:%02d" % divmod(data2["duration"], 60)
            pubd = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(data2["ctime"]))
            stat2 = data2["stat"]
            view, danmaku, reply, like, favo, coin, name, user_id = (
                stat2["view"],
                stat2["danmaku"],
                stat2["reply"],
                stat2["like"],
                stat2["favorite"],
                stat2["coin"],
                data2["owner"]["name"],
                data2["owner"]["mid"],
            )
            rt.outsmall()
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
                    f"标题：\t\t{tit}"
                    + f"\nav号：\t\tav{avid}"
                    + f"\nBV号：\t\t{vid}"
                    + f"\n简介：\n{evaluate}"
                    + f"\n播放量：\t\t{view}"
                    + f"\n弹幕数量：\t\t{danmaku}"
                    + f"\n评论数量：\t\t{reply}"
                    + f"\n点赞数量：\t\t{like}"
                    + f"\n收藏数量：\t\t{favo}"
                    + f"\n投币数量：\t\t{coin}"
                    + f"\n视频总时长：\t\t{dura}"
                    + f"\n发布时间：\t\t{pubd}"
                    + f"\nUP主昵称：\t\t{name}"
                    + f"\nUP主UID：\t\t{user_id}"
                    + f"\n视频链接：\t\thttps://www.bilibili.com/video/av{avid}"
                    + f"\nUP主空间：\t\thttps://space.bilibili.com/{user_id}",
                )
            elif rt.lang == 1:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{tit}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{vid}"
                    + f"\nIntroduction:\n{evaluate}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nDanmaku count:\t\t\t{danmaku}"
                    + f"\nComment count:\t\t\t{reply}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nVideo duration:\t\t\t{dura}"
                    + f"\nRelease time:\t\t\t{pubd}"
                    + f"\nUP master's nickname:\t\t\t{name}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{avid}"
                    + f"\nUP master's space link:\t\t\thttps://space.bilibili.com/{user_id}",
                )
            elif rt.lang == 2:
                rt.output_text.insert(
                    INSERT,
                    f"標題：\t\t{rt.to_traditional(tit)}"
                    + f"\nav號：\t\tav{avid}"
                    + f"\nBV號：\t\t{vid}"
                    + f"\n簡介：\n{rt.to_traditional(evaluate)}"
                    + f"\n播放量：\t\t{view}"
                    + f"\n彈幕數量：\t\t{danmaku}"
                    + f"\n評論數量：\t\t{reply}"
                    + f"\n點贊數量：\t\t{like}"
                    + f"\n收藏數量：\t\t{favo}"
                    + f"\n投幣數量：\t\t{coin}"
                    + f"\n影片總時長：\t\t{dura}"
                    + f"\n釋出時間：\t\t{pubd}"
                    + f"\nUP主暱稱：\t\t{name}"
                    + f"\nUP主UID：\t\t{user_id}"
                    + f"\n影片連結：\t\thttps://www.bilibili.com/video/av{avid}"
                    + f"\nUP主空間：\t\thttps://space.bilibili.com/{user_id}",
                )
            elif rt.lang == 3:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{tit}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{vid}"
                    + f"\nIntroduction:\n{evaluate}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nDanmaku count:\t\t\t{danmaku}"
                    + f"\nComment count:\t\t\t{reply}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nVideo duration:\t\t\t{dura}"
                    + f"\nRelease time:\t\t\t{pubd}"
                    + f"\nUP master's nickname:\t\t\t{name}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{avid}"
                    + f"\nUP master's space link:\t\t\thttps://space.bilibili.com/{user_id}",
                )
            elif rt.lang == 4:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{tit}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{vid}"
                    + f"\nIntroduction:\n{evaluate}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nDanmaku count:\t\t\t{danmaku}"
                    + f"\nComment count:\t\t\t{reply}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nVideo duration:\t\t\t{dura}"
                    + f"\nRelease time:\t\t\t{pubd}"
                    + f"\nUP master's nickname:\t\t\t{name}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{avid}"
                    + f"\nUP master's space link:\t\t\thttps://space.bilibili.com/{user_id}",
                )
            elif rt.lang == 5:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{tit}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{vid}"
                    + f"\nIntroduction:\n{evaluate}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nDanmaku count:\t\t\t{danmaku}"
                    + f"\nComment count:\t\t\t{reply}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nVideo duration:\t\t\t{dura}"
                    + f"\nRelease time:\t\t\t{pubd}"
                    + f"\nUP master's nickname:\t\t\t{name}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{avid}"
                    + f"\nUP master's space link:\t\t\thttps://space.bilibili.com/{user_id}",
                )
            elif rt.lang == 6:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{tit}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{vid}"
                    + f"\nIntroduction:\n{evaluate}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nDanmaku count:\t\t\t{danmaku}"
                    + f"\nComment count:\t\t\t{reply}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nVideo duration:\t\t\t{dura}"
                    + f"\nRelease time:\t\t\t{pubd}"
                    + f"\nUP master's nickname:\t\t\t{name}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{avid}"
                    + f"\nUP master's space link:\t\t\thttps://space.bilibili.com/{user_id}",
                )
            elif rt.lang == 7:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{tit}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{vid}"
                    + f"\nIntroduction:\n{evaluate}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nDanmaku count:\t\t\t{danmaku}"
                    + f"\nComment count:\t\t\t{reply}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nVideo duration:\t\t\t{dura}"
                    + f"\nRelease time:\t\t\t{pubd}"
                    + f"\nUP master's nickname:\t\t\t{name}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{avid}"
                    + f"\nUP master's space link:\t\t\thttps://space.bilibili.com/{user_id}",
                )
            elif rt.lang == 8:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{tit}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{vid}"
                    + f"\nIntroduction:\n{evaluate}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nDanmaku count:\t\t\t{danmaku}"
                    + f"\nComment count:\t\t\t{reply}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nVideo duration:\t\t\t{dura}"
                    + f"\nRelease time:\t\t\t{pubd}"
                    + f"\nUP master's nickname:\t\t\t{name}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{avid}"
                    + f"\nUP master's space link:\t\t\thttps://space.bilibili.com/{user_id}",
                )
            elif rt.lang == 9:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{tit}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{vid}"
                    + f"\nIntroduction:\n{evaluate}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nDanmaku count:\t\t\t{danmaku}"
                    + f"\nComment count:\t\t\t{reply}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nVideo duration:\t\t\t{dura}"
                    + f"\nRelease time:\t\t\t{pubd}"
                    + f"\nUP master's nickname:\t\t\t{name}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{avid}"
                    + f"\nUP master's space link:\t\t\thttps://space.bilibili.com/{user_id}",
                )
            elif rt.lang == 10:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{tit}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{vid}"
                    + f"\nIntroduction:\n{evaluate}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nDanmaku count:\t\t\t{danmaku}"
                    + f"\nComment count:\t\t\t{reply}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nVideo duration:\t\t\t{dura}"
                    + f"\nRelease time:\t\t\t{pubd}"
                    + f"\nUP master's nickname:\t\t\t{name}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{avid}"
                    + f"\nUP master's space link:\t\t\thttps://space.bilibili.com/{user_id}",
                )
            elif rt.lang == 11:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{tit}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{vid}"
                    + f"\nIntroduction:\n{evaluate}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nDanmaku count:\t\t\t{danmaku}"
                    + f"\nComment count:\t\t\t{reply}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nVideo duration:\t\t\t{dura}"
                    + f"\nRelease time:\t\t\t{pubd}"
                    + f"\nUP master's nickname:\t\t\t{name}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{avid}"
                    + f"\nUP master's space link:\t\t\thttps://space.bilibili.com/{user_id}",
                )
            elif rt.lang == 12:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{tit}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{vid}"
                    + f"\nIntroduction:\n{evaluate}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nDanmaku count:\t\t\t{danmaku}"
                    + f"\nComment count:\t\t\t{reply}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nVideo duration:\t\t\t{dura}"
                    + f"\nRelease time:\t\t\t{pubd}"
                    + f"\nUP master's nickname:\t\t\t{name}"
                    + f"\nUP master's UID:\t\t\t{user_id}"
                    + f"\nVideo link:\t\t\thttps://www.bilibili.com/video/av{avid}"
                    + f"\nUP master's space link:\t\t\thttps://space.bilibili.com/{user_id}",
                )
            rt.output_text.configure(state=DISABLED)


def query_column_info() -> None:  # 查询专栏信息
    iptl = [
        "输入B站专栏cv号（不加cv）...",
        'Input Bilibili column CVID (Do not add "cv" at the beginning)...',
        "輸入B站專欄cv號（不加cv）...",
        "BilibiliコラムのCV番号を入力（cvは不要）...",
        "Bilibili-Kolumnen-CVID eingeben (ohne „cv“)...",
        "Saisissez le CVID de la colonne Bilibili (sans « cv »)...",
        "ป้อนหมายเลข CVID ของคอลัมน์ Bilibili (ไม่ต้องใส่ cv)...",
        "Bilibili 칼럼 CVID 입력(cv 제외)...",
        "Введите CVID колонки Bilibili (без «cv»)...",
        "Nhập CVID của bài viết Bilibili (không cần nhập cv)...",
        "Introduza o CVID da coluna Bilibili (sem «cv»)...",
        "Introduce el CVID de la columna de Bilibili (sin «cv»)...",
        "Masukkan CVID kolom Bilibili (tanpa cv)...",
    ]
    cid = rt.askinteger(title=rt.window_title, prompt=iptl[rt.lang])
    if cid == None:
        return None
    detail_url = f"https://api.bilibili.com/x/article/viewinfo?id={cid}"
    for t in range(1, rt.MAX_RETRIES + 1):
        try:
            page2 = rt.request_api(detail_url, headers=rt.headers)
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
    soup2 = read_api_response(page2)
    status_code = api_code(soup2)
    if status_code != 0:
        msge = api_message(soup2)
        warnl = [
            f"由于 {msge}({status_code}) ，信息获取失败！",
            f"Due to {msge}({status_code}), failed to get information!",
            f"由於 {msge}({status_code}) ，資訊獲取失敗！",
            f"Due to {msge}({status_code}), failed to get information!",
            f"Due to {msge}({status_code}), failed to get information!",
            f"Due to {msge}({status_code}), failed to get information!",
            f"Due to {msge}({status_code}), failed to get information!",
            f"Due to {msge}({status_code}), failed to get information!",
            f"Due to {msge}({status_code}), failed to get information!",
            f"Due to {msge}({status_code}), failed to get information!",
            f"Due to {msge}({status_code}), failed to get information!",
            f"Due to {msge}({status_code}), failed to get information!",
            f"Due to {msge}({status_code}), failed to get information!",
        ]
        rt.showwarning(title=rt.window_title, message=warnl[rt.lang])
    else:
        data = soup2["data"]
        stat = data["stats"]
        tit = data["title"]
        view = stat["view"]
        favo = stat["favorite"]
        like = stat["like"]
        authid = data["mid"]
        auth = data["author_name"]
        reply = stat["reply"]
        coin = stat["coin"]
        share = stat["share"]
        dyna = stat["dynamic"]
        article_types = {0: "文章", 2: "笔记"} if rt.lang == rt.LANG_CN else (
            {0: "文章", 2: "筆記"} if rt.lang == rt.LANG_TC else {0: "Article", 2: "Note"}
        )
        tpe = article_types.get(data.get("type"), "—")
        rt.outsmall()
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
        if rt.lang == 0:
            rt.output_text.insert(
                INSERT,
                f"标题：\t\t{tit}"
                + f"\nCV号：\t\tcv{cid}"
                + f"\n阅读量：\t\t{view}"
                + f"\n评论数量：\t\t{reply}"
                + f"\n点赞数量：\t\t{like}"
                + f"\n投币数量：\t\t{coin}"
                + f"\n收藏数量：\t\t{favo}"
                + f"\n分享数量：\t\t{share}"
                + f"\n动态转发数量：\t\t{dyna}"
                + f"\n专栏类型：\t\t{tpe}"
                + f"\nUP主昵称：\t\t{auth}"
                + f"\nUP主UID：\t\t{authid}"
                + f"\n专栏网站：\t\thttps://www.bilibili.com/read/cv{cid}"
                + f"\nUP主空间：\t\thttps://space.bilibili.com/{authid}",
            )
        elif rt.lang == 1:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{tit}"
                + f"\nCVID:\t\t\t\tcv{cid}"
                + f"\nView count:\t\t\t\t{view}"
                + f"\nComment count:\t\t\t\t{reply}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nShare count:\t\t\t\t{share}"
                + f"\nDynamic share count:\t\t\t\t{dyna}"
                + f"\nColumn type:\t\t\t\t{tpe}"
                + f"\nUP master's nickname:\t\t\t\t{auth}"
                + f"\nUP master's UID:\t\t\t\t{authid}"
                + f"\nColumn link:\t\t\t\thttps://www.bilibili.com/read/cv{cid}"
                + f"\nUP master's space:\t\t\t\thttps://space.bilibili.com/{authid}",
            )
        elif rt.lang == 2:
            rt.output_text.insert(
                INSERT,
                f"標題：\t\t{tit}"
                + f"\nCV號：\t\tcv{cid}"
                + f"\n閱讀量：\t\t{view}"
                + f"\n評論數量：\t\t{reply}"
                + f"\n點贊數量：\t\t{like}"
                + f"\n投幣數量：\t\t{coin}"
                + f"\n收藏數量：\t\t{favo}"
                + f"\n分享數量：\t\t{share}"
                + f"\n動態轉發數量：\t\t{dyna}"
                + f"\n專欄類型：\t\t{tpe}"
                + f"\nUP主暱稱：\t\t{auth}"
                + f"\nUP主UID：\t\t{authid}"
                + f"\n專欄網站：\t\thttps://www.bilibili.com/read/cv{cid}"
                + f"\nUP主空間：\t\thttps://space.bilibili.com/{authid}",
            )
        elif rt.lang == 3:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{tit}"
                + f"\nCVID:\t\t\t\tcv{cid}"
                + f"\nView count:\t\t\t\t{view}"
                + f"\nComment count:\t\t\t\t{reply}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nShare count:\t\t\t\t{share}"
                + f"\nDynamic share count:\t\t\t\t{dyna}"
                + f"\nColumn type:\t\t\t\t{tpe}"
                + f"\nUP master's nickname:\t\t\t\t{auth}"
                + f"\nUP master's UID:\t\t\t\t{authid}"
                + f"\nColumn link:\t\t\t\thttps://www.bilibili.com/read/cv{cid}"
                + f"\nUP master's space:\t\t\t\thttps://space.bilibili.com/{authid}",
            )
        elif rt.lang == 4:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{tit}"
                + f"\nCVID:\t\t\t\tcv{cid}"
                + f"\nView count:\t\t\t\t{view}"
                + f"\nComment count:\t\t\t\t{reply}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nShare count:\t\t\t\t{share}"
                + f"\nDynamic share count:\t\t\t\t{dyna}"
                + f"\nColumn type:\t\t\t\t{tpe}"
                + f"\nUP master's nickname:\t\t\t\t{auth}"
                + f"\nUP master's UID:\t\t\t\t{authid}"
                + f"\nColumn link:\t\t\t\thttps://www.bilibili.com/read/cv{cid}"
                + f"\nUP master's space:\t\t\t\thttps://space.bilibili.com/{authid}",
            )
        elif rt.lang == 5:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{tit}"
                + f"\nCVID:\t\t\t\tcv{cid}"
                + f"\nView count:\t\t\t\t{view}"
                + f"\nComment count:\t\t\t\t{reply}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nShare count:\t\t\t\t{share}"
                + f"\nDynamic share count:\t\t\t\t{dyna}"
                + f"\nColumn type:\t\t\t\t{tpe}"
                + f"\nUP master's nickname:\t\t\t\t{auth}"
                + f"\nUP master's UID:\t\t\t\t{authid}"
                + f"\nColumn link:\t\t\t\thttps://www.bilibili.com/read/cv{cid}"
                + f"\nUP master's space:\t\t\t\thttps://space.bilibili.com/{authid}",
            )
        elif rt.lang == 6:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{tit}"
                + f"\nCVID:\t\t\t\tcv{cid}"
                + f"\nView count:\t\t\t\t{view}"
                + f"\nComment count:\t\t\t\t{reply}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nShare count:\t\t\t\t{share}"
                + f"\nDynamic share count:\t\t\t\t{dyna}"
                + f"\nColumn type:\t\t\t\t{tpe}"
                + f"\nUP master's nickname:\t\t\t\t{auth}"
                + f"\nUP master's UID:\t\t\t\t{authid}"
                + f"\nColumn link:\t\t\t\thttps://www.bilibili.com/read/cv{cid}"
                + f"\nUP master's space:\t\t\t\thttps://space.bilibili.com/{authid}",
            )
        elif rt.lang == 7:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{tit}"
                + f"\nCVID:\t\t\t\tcv{cid}"
                + f"\nView count:\t\t\t\t{view}"
                + f"\nComment count:\t\t\t\t{reply}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nShare count:\t\t\t\t{share}"
                + f"\nDynamic share count:\t\t\t\t{dyna}"
                + f"\nColumn type:\t\t\t\t{tpe}"
                + f"\nUP master's nickname:\t\t\t\t{auth}"
                + f"\nUP master's UID:\t\t\t\t{authid}"
                + f"\nColumn link:\t\t\t\thttps://www.bilibili.com/read/cv{cid}"
                + f"\nUP master's space:\t\t\t\thttps://space.bilibili.com/{authid}",
            )
        elif rt.lang == 8:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{tit}"
                + f"\nCVID:\t\t\t\tcv{cid}"
                + f"\nView count:\t\t\t\t{view}"
                + f"\nComment count:\t\t\t\t{reply}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nShare count:\t\t\t\t{share}"
                + f"\nDynamic share count:\t\t\t\t{dyna}"
                + f"\nColumn type:\t\t\t\t{tpe}"
                + f"\nUP master's nickname:\t\t\t\t{auth}"
                + f"\nUP master's UID:\t\t\t\t{authid}"
                + f"\nColumn link:\t\t\t\thttps://www.bilibili.com/read/cv{cid}"
                + f"\nUP master's space:\t\t\t\thttps://space.bilibili.com/{authid}",
            )
        elif rt.lang == 9:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{tit}"
                + f"\nCVID:\t\t\t\tcv{cid}"
                + f"\nView count:\t\t\t\t{view}"
                + f"\nComment count:\t\t\t\t{reply}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nShare count:\t\t\t\t{share}"
                + f"\nDynamic share count:\t\t\t\t{dyna}"
                + f"\nColumn type:\t\t\t\t{tpe}"
                + f"\nUP master's nickname:\t\t\t\t{auth}"
                + f"\nUP master's UID:\t\t\t\t{authid}"
                + f"\nColumn link:\t\t\t\thttps://www.bilibili.com/read/cv{cid}"
                + f"\nUP master's space:\t\t\t\thttps://space.bilibili.com/{authid}",
            )
        elif rt.lang == 10:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{tit}"
                + f"\nCVID:\t\t\t\tcv{cid}"
                + f"\nView count:\t\t\t\t{view}"
                + f"\nComment count:\t\t\t\t{reply}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nShare count:\t\t\t\t{share}"
                + f"\nDynamic share count:\t\t\t\t{dyna}"
                + f"\nColumn type:\t\t\t\t{tpe}"
                + f"\nUP master's nickname:\t\t\t\t{auth}"
                + f"\nUP master's UID:\t\t\t\t{authid}"
                + f"\nColumn link:\t\t\t\thttps://www.bilibili.com/read/cv{cid}"
                + f"\nUP master's space:\t\t\t\thttps://space.bilibili.com/{authid}",
            )
        elif rt.lang == 11:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{tit}"
                + f"\nCVID:\t\t\t\tcv{cid}"
                + f"\nView count:\t\t\t\t{view}"
                + f"\nComment count:\t\t\t\t{reply}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nShare count:\t\t\t\t{share}"
                + f"\nDynamic share count:\t\t\t\t{dyna}"
                + f"\nColumn type:\t\t\t\t{tpe}"
                + f"\nUP master's nickname:\t\t\t\t{auth}"
                + f"\nUP master's UID:\t\t\t\t{authid}"
                + f"\nColumn link:\t\t\t\thttps://www.bilibili.com/read/cv{cid}"
                + f"\nUP master's space:\t\t\t\thttps://space.bilibili.com/{authid}",
            )
        elif rt.lang == 12:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{tit}"
                + f"\nCVID:\t\t\t\tcv{cid}"
                + f"\nView count:\t\t\t\t{view}"
                + f"\nComment count:\t\t\t\t{reply}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nShare count:\t\t\t\t{share}"
                + f"\nDynamic share count:\t\t\t\t{dyna}"
                + f"\nColumn type:\t\t\t\t{tpe}"
                + f"\nUP master's nickname:\t\t\t\t{auth}"
                + f"\nUP master's UID:\t\t\t\t{authid}"
                + f"\nColumn link:\t\t\t\thttps://www.bilibili.com/read/cv{cid}"
                + f"\nUP master's space:\t\t\t\thttps://space.bilibili.com/{authid}",
            )
        rt.output_text.config(state=DISABLED)


def query_media_info() -> None:  # 查询影视信息
    bid = rt.askstring(title=rt.window_title, prompt="输入B站影视ss/ep/md代码（请加前缀用以区分）...")
    bid = bid.lower()
    bangumid = ["ss", "md", "ep"]
    while bid[0:2] not in bangumid and bid != None:
        rt.showwarning(title=rt.window_title, message="请重新输入")
        bid = rt.askstring(title=rt.window_title, prompt="输入B站影视ss/ep/md代码（请加前缀用以区分）...")
    if bid == None:
        return None
    else:
        bid = bid.lower()
        if bid[0:2] == "ss":
            bid = bid[2:]
            tpe = 1
            codm = 0
        elif bid[0:2] == "ep":
            bid = bid[2:]
            tpe = 2
            codm = 0
        elif bid[0:2] == "md":
            mid = bid[2:]
            url3 = "https://api.bilibili.com/pgc/review/user?media_id=" + mid
            page3 = rt.request_api(url3, headers=rt.headers)
            soup3 = read_api_response(page3)
            codm = api_code(soup3)
            if codm != 0:
                errt1 = api_message(soup3)
            else:
                resultm = soup3["result"]["media"]
                bid = resultm["season_id"]
                tpe = 1
        if codm != 0:
            rt.showwarning(
                title=rt.window_title,
                message="由于 " + errt1 + "(" + str(codm) + ") ，信息获取失败！",
            )
        else:
            if tpe == 1:
                detail_url = "https://api.bilibili.com/pgc/view/web/season?season_id=" + str(
                    bid
                )
            elif tpe == 2:
                detail_url = "https://api.bilibili.com/pgc/view/web/season?ep_id=" + str(bid)
            page2 = rt.request_api(detail_url, headers=rt.headers)
            soup2 = read_api_response(page2)
            status_code = api_code(soup2)
            msge = api_message(soup2)
            if status_code != 0:
                rt.showwarning(
                    title=rt.window_title,
                    message="由于 " + msge + "(" + str(status_code) + ") ，信息获取失败！",
                )
            else:
                resl = soup2["result"]
                eva = resl["evaluate"]
                tit = resl["title"]
                stat = resl["stat"]
                view = stat["views"]
                fav = stat["favorites"]
                coin = stat["coins"]
                dmk = stat["danmakus"]
                mid = resl["media_id"]
                styles = resl["styles"]
                style = ""
                for i in styles:
                    style += i + "  "
                actors = resl["actors"].replace("\n", "\n\t\t")
                try:
                    sc = resl["rating"]["score"]
                except Exception:
                    sc = "<暂无评分>"
                tot = resl["total"]
                region = resl["areas"][0]["name"]
                if tot == -1:
                    tot = "<未完结>"
                rt.outpt()
                rt.output_text.insert(
                    INSERT,
                    f"标题：\t\t{tit}"
                    + f"\nss号或对应集ep号：\t\t{bid}"
                    + f"\nmd号：\t\t{mid}"
                    + f"\n简介：\n{eva}"
                    + f"\n评分：\t\t{sc}"
                    + f"\n风格：\t\t{style}"
                    + f"\n配音演员列表：\t\t{actors}"
                    + f"\n地区：\t\t{region}"
                    + f"\n总集数：\t\t{tot}"
                    + f"\n播放量：\t\t{view}"
                    + f"\n弹幕数量：\t\t{dmk}"
                    + f"\n追番人数：\t\t{fav}"
                    + f"\n投币数量：\t\t{coin}",
                )
                rt.output_text.config(state=DISABLED)


def query_video_comments(typeid=1) -> None:  # 查询视频评论
    kind = {1: "AV", 12: "CV", 14: "AU", 17: "Dynamic", 11: "Album"}[typeid]
    prompts = ["请输入 {kind} 的数字 ID（不含前缀）。","Enter the numeric {kind} ID without its prefix.","請輸入 {kind} 的數字 ID（不含前綴）。","{kind} の数字 ID を入力してください。接頭辞は不要です。","Gib die numerische {kind}-ID ohne Präfix ein.","Saisissez l’identifiant numérique {kind}, sans préfixe.","กรอกรหัสตัวเลข {kind} โดยไม่ใส่คำนำหน้า","접두사 없이 숫자 {kind} ID를 입력하세요.","Введите числовой идентификатор {kind} без префикса.","Nhập ID số {kind}, bỏ tiền tố.","Introduza o ID numérico {kind} sem prefixo.","Introduce el ID numérico {kind} sin prefijo.","Masukkan ID angka {kind} tanpa awalan."]
    vid = rt.askinteger(title=rt.window_title, prompt=prompts[rt.lang].format(kind=kind), minvalue=1)
    if vid == None:
        return None
    sort_prompt, page_prompt, empty_label = COMMENT_OPTIONS[rt.lang]
    sor = rt.askinteger(
        title=rt.window_title,
        prompt=sort_prompt,
        minvalue=0,
        maxvalue=2,
    )
    if sor == None:
        sor = 0
    pn = rt.askinteger(title=rt.window_title, prompt=page_prompt, minvalue=1)
    if pn == None:
        pn = 1
    detail_url = "https://api.bilibili.com/x/v2/reply"
    params = {"type": typeid, "ps": 15, "pn": pn, "sort": {0: 1, 1: 2, 2: 0}[sor], "oid": vid}
    referer = f"https://www.bilibili.com/video/av{vid}" if typeid == 1 else "https://www.bilibili.com/"
    for t in range(1, rt.MAX_RETRIES + 1):
        try:
            page2 = rt.request_api(detail_url, params=params, headers={**rt.headers, "Referer": referer})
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
    soup2 = read_api_response(page2)
    status_code = api_code(soup2)
    if status_code != 0:
        msge = api_message(soup2)
        rt.showwarning(title=rt.window_title, message="获取失败！原因：" + msge + "(" + str(status_code) + ")")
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
    rpls = (soup2.get("data") or {}).get("replies") or []
    if not rpls:
        rt.output_text.insert(INSERT, empty_label)
    for i in rpls:
        mbe = i["member"]
        ct = i["content"]
        user_id = i["mid"]
        uname = mbe["uname"]
        sex = mbe.get("sex") or "—"
        signature = mbe.get("sign") or mbe.get("signature") or ""
        msg = ct["message"]
        rpl = i.get("replies") or []
        if rt.lang == 0:
            rt.output_text.insert(
                INSERT,
                f"评论者UID：\t\t{user_id}"
                + f"\n评论者昵称：\t\t{uname}"
                + f"\n评论者性别：\t\t{sex}"
                + f"\n评论者签名：\n{signature}"
                + f"\n评论内容：\n{msg}"
                + f"\n回复内容：",
            )
        elif rt.lang == 1:
            rt.output_text.insert(
                INSERT,
                f"Commentator's UID: \t\t\t{user_id}"
                + f"\nCommentator's nickname: \t\t\t{uname}"
                + f"\nCommentator's sex: \t\t\t{sex}"
                + f"\nCommentator's signature: \n{signature}"
                + f"\nComment content: \n{msg}"
                + f"\nReply content: ",
            )
        elif rt.lang == 2:
            rt.output_text.insert(
                INSERT,
                f"評論者UID：\t\t{user_id}"
                + f"\n評論者暱稱：\t\t{uname}"
                + f"\n評論者性別：\t\t{sex}"
                + f"\n評論者簽名：\n{rt.to_traditional(signature)}"
                + f"\n評論內容：\n{rt.to_traditional(msg)}"
                + f"\n回覆內容：",
            )
        elif rt.lang == 3:
            rt.output_text.insert(
                INSERT,
                f"Commentator's UID: \t\t\t{user_id}"
                + f"\nCommentator's nickname: \t\t\t{uname}"
                + f"\nCommentator's sex: \t\t\t{sex}"
                + f"\nCommentator's signature: \n{signature}"
                + f"\nComment content: \n{msg}"
                + f"\nReply content: ",
            )
        elif rt.lang == 4:
            rt.output_text.insert(
                INSERT,
                f"Commentator's UID: \t\t\t{user_id}"
                + f"\nCommentator's nickname: \t\t\t{uname}"
                + f"\nCommentator's sex: \t\t\t{sex}"
                + f"\nCommentator's signature: \n{signature}"
                + f"\nComment content: \n{msg}"
                + f"\nReply content: ",
            )
        elif rt.lang == 5:
            rt.output_text.insert(
                INSERT,
                f"Commentator's UID: \t\t\t{user_id}"
                + f"\nCommentator's nickname: \t\t\t{uname}"
                + f"\nCommentator's sex: \t\t\t{sex}"
                + f"\nCommentator's signature: \n{signature}"
                + f"\nComment content: \n{msg}"
                + f"\nReply content: ",
            )
        elif rt.lang == 6:
            rt.output_text.insert(
                INSERT,
                f"Commentator's UID: \t\t\t{user_id}"
                + f"\nCommentator's nickname: \t\t\t{uname}"
                + f"\nCommentator's sex: \t\t\t{sex}"
                + f"\nCommentator's signature: \n{signature}"
                + f"\nComment content: \n{msg}"
                + f"\nReply content: ",
            )
        elif rt.lang == 7:
            rt.output_text.insert(
                INSERT,
                f"Commentator's UID: \t\t\t{user_id}"
                + f"\nCommentator's nickname: \t\t\t{uname}"
                + f"\nCommentator's sex: \t\t\t{sex}"
                + f"\nCommentator's signature: \n{signature}"
                + f"\nComment content: \n{msg}"
                + f"\nReply content: ",
            )
        elif rt.lang == 8:
            rt.output_text.insert(
                INSERT,
                f"Commentator's UID: \t\t\t{user_id}"
                + f"\nCommentator's nickname: \t\t\t{uname}"
                + f"\nCommentator's sex: \t\t\t{sex}"
                + f"\nCommentator's signature: \n{signature}"
                + f"\nComment content: \n{msg}"
                + f"\nReply content: ",
            )
        elif rt.lang == 9:
            rt.output_text.insert(
                INSERT,
                f"Commentator's UID: \t\t\t{user_id}"
                + f"\nCommentator's nickname: \t\t\t{uname}"
                + f"\nCommentator's sex: \t\t\t{sex}"
                + f"\nCommentator's signature: \n{signature}"
                + f"\nComment content: \n{msg}"
                + f"\nReply content: ",
            )
        elif rt.lang == 10:
            rt.output_text.insert(
                INSERT,
                f"Commentator's UID: \t\t\t{user_id}"
                + f"\nCommentator's nickname: \t\t\t{uname}"
                + f"\nCommentator's sex: \t\t\t{sex}"
                + f"\nCommentator's signature: \n{signature}"
                + f"\nComment content: \n{msg}"
                + f"\nReply content: ",
            )
        elif rt.lang == 11:
            rt.output_text.insert(
                INSERT,
                f"Commentator's UID: \t\t\t{user_id}"
                + f"\nCommentator's nickname: \t\t\t{uname}"
                + f"\nCommentator's sex: \t\t\t{sex}"
                + f"\nCommentator's signature: \n{signature}"
                + f"\nComment content: \n{msg}"
                + f"\nReply content: ",
            )
        elif rt.lang == 12:
            rt.output_text.insert(
                INSERT,
                f"Commentator's UID: \t\t\t{user_id}"
                + f"\nCommentator's nickname: \t\t\t{uname}"
                + f"\nCommentator's sex: \t\t\t{sex}"
                + f"\nCommentator's signature: \n{signature}"
                + f"\nComment content: \n{msg}"
                + f"\nReply content: ",
            )
        if rpl != None:
            rt.output_text.insert(INSERT, "\n****************")
            k = 0
            for n in rpl:
                k += 1
                mber = n["member"]
                user_id = n["mid"]
                uname = mber["uname"]
                sex = mber.get("sex") or "—"
                signature = mber.get("sign") or mber.get("signature") or ""
                ctr = n["content"]
                msg = ctr["message"]
                tme = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(n["ctime"]))
                if rt.lang == 0:
                    rt.output_text.insert(
                        INSERT,
                        f"回复者{k}"
                        + f"：\n回复者UID：\t\t{user_id}"
                        + f"\n回复者昵称：\t\t{uname}"
                        + f"\n回复者性别：\t\t{sex}"
                        + f"\n回复者签名：\n{signature}"
                        + f"\n回复内容：\n{msg}"
                        + f"\n回复发布时间：\t\t{tme}\n",
                    )
                elif rt.lang == 1:
                    rt.output_text.insert(
                        INSERT,
                        f"Respondent {k}"
                        + f": \nRespondent's UID: \t\t\t{user_id}"
                        + f"\nRespondent's nickname: \t\t\t{uname}"
                        + f"\nRespondent's sex: \t\t\t{sex}"
                        + f"\nRespondent's signature: \n{signature}"
                        + f"\nReply content: \n{msg}"
                        + f"\nReply release time: \t\t\t{tme}\n",
                    )
                elif rt.lang == 2:
                    rt.output_text.insert(
                        INSERT,
                        f"回覆者{k}"
                        + f"：\n回覆者UID：\t\t{user_id}"
                        + f"\n回覆者暱稱：\t\t{uname}"
                        + f"\n回覆者性別：\t\t{sex}"
                        + f"\n回覆者簽名：\n{rt.to_traditional(signature)}"
                        + f"\n回覆內容：\n{rt.to_traditional(msg)}"
                        + f"\n回覆釋出時間：\t\t{tme}\n",
                    )
                elif rt.lang == 3:
                    rt.output_text.insert(
                        INSERT,
                        f"Respondent {k}"
                        + f": \nRespondent's UID: \t\t\t{user_id}"
                        + f"\nRespondent's nickname: \t\t\t{uname}"
                        + f"\nRespondent's sex: \t\t\t{sex}"
                        + f"\nRespondent's signature: \n{signature}"
                        + f"\nReply content: \n{msg}"
                        + f"\nReply release time: \t\t\t{tme}\n",
                    )
                elif rt.lang == 4:
                    rt.output_text.insert(
                        INSERT,
                        f"Respondent {k}"
                        + f": \nRespondent's UID: \t\t\t{user_id}"
                        + f"\nRespondent's nickname: \t\t\t{uname}"
                        + f"\nRespondent's sex: \t\t\t{sex}"
                        + f"\nRespondent's signature: \n{signature}"
                        + f"\nReply content: \n{msg}"
                        + f"\nReply release time: \t\t\t{tme}\n",
                    )
                elif rt.lang == 5:
                    rt.output_text.insert(
                        INSERT,
                        f"Respondent {k}"
                        + f": \nRespondent's UID: \t\t\t{user_id}"
                        + f"\nRespondent's nickname: \t\t\t{uname}"
                        + f"\nRespondent's sex: \t\t\t{sex}"
                        + f"\nRespondent's signature: \n{signature}"
                        + f"\nReply content: \n{msg}"
                        + f"\nReply release time: \t\t\t{tme}\n",
                    )
                elif rt.lang == 6:
                    rt.output_text.insert(
                        INSERT,
                        f"Respondent {k}"
                        + f": \nRespondent's UID: \t\t\t{user_id}"
                        + f"\nRespondent's nickname: \t\t\t{uname}"
                        + f"\nRespondent's sex: \t\t\t{sex}"
                        + f"\nRespondent's signature: \n{signature}"
                        + f"\nReply content: \n{msg}"
                        + f"\nReply release time: \t\t\t{tme}\n",
                    )
                elif rt.lang == 7:
                    rt.output_text.insert(
                        INSERT,
                        f"Respondent {k}"
                        + f": \nRespondent's UID: \t\t\t{user_id}"
                        + f"\nRespondent's nickname: \t\t\t{uname}"
                        + f"\nRespondent's sex: \t\t\t{sex}"
                        + f"\nRespondent's signature: \n{signature}"
                        + f"\nReply content: \n{msg}"
                        + f"\nReply release time: \t\t\t{tme}\n",
                    )
                elif rt.lang == 8:
                    rt.output_text.insert(
                        INSERT,
                        f"Respondent {k}"
                        + f": \nRespondent's UID: \t\t\t{user_id}"
                        + f"\nRespondent's nickname: \t\t\t{uname}"
                        + f"\nRespondent's sex: \t\t\t{sex}"
                        + f"\nRespondent's signature: \n{signature}"
                        + f"\nReply content: \n{msg}"
                        + f"\nReply release time: \t\t\t{tme}\n",
                    )
                elif rt.lang == 9:
                    rt.output_text.insert(
                        INSERT,
                        f"Respondent {k}"
                        + f": \nRespondent's UID: \t\t\t{user_id}"
                        + f"\nRespondent's nickname: \t\t\t{uname}"
                        + f"\nRespondent's sex: \t\t\t{sex}"
                        + f"\nRespondent's signature: \n{signature}"
                        + f"\nReply content: \n{msg}"
                        + f"\nReply release time: \t\t\t{tme}\n",
                    )
                elif rt.lang == 10:
                    rt.output_text.insert(
                        INSERT,
                        f"Respondent {k}"
                        + f": \nRespondent's UID: \t\t\t{user_id}"
                        + f"\nRespondent's nickname: \t\t\t{uname}"
                        + f"\nRespondent's sex: \t\t\t{sex}"
                        + f"\nRespondent's signature: \n{signature}"
                        + f"\nReply content: \n{msg}"
                        + f"\nReply release time: \t\t\t{tme}\n",
                    )
                elif rt.lang == 11:
                    rt.output_text.insert(
                        INSERT,
                        f"Respondent {k}"
                        + f": \nRespondent's UID: \t\t\t{user_id}"
                        + f"\nRespondent's nickname: \t\t\t{uname}"
                        + f"\nRespondent's sex: \t\t\t{sex}"
                        + f"\nRespondent's signature: \n{signature}"
                        + f"\nReply content: \n{msg}"
                        + f"\nReply release time: \t\t\t{tme}\n",
                    )
                elif rt.lang == 12:
                    rt.output_text.insert(
                        INSERT,
                        f"Respondent {k}"
                        + f": \nRespondent's UID: \t\t\t{user_id}"
                        + f"\nRespondent's nickname: \t\t\t{uname}"
                        + f"\nRespondent's sex: \t\t\t{sex}"
                        + f"\nRespondent's signature: \n{signature}"
                        + f"\nReply content: \n{msg}"
                        + f"\nReply release time: \t\t\t{tme}\n",
                    )
                rt.output_text.insert(INSERT, "////////////////")
        else:
            norp = [
                "暂无回复\n",
                "No replies\n",
                "暫無回覆\n",
                "No replies\n",
                "No replies\n",
                "No replies\n",
                "No replies\n",
                "No replies\n",
                "No replies\n",
                "No replies\n",
                "No replies\n",
                "No replies\n",
                "No replies\n",
            ]
            rt.output_text.insert(INSERT, norp[rt.lang])
        if rt.lang in [0, 2, 3, 7]:
            tme = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(i["ctime"]))
        elif rt.lang in [1, 9]:
            tme = time.strftime("%m-%d-%Y %H:%M:%S", time.localtime(i["ctime"]))
        elif rt.lang in [4, 5, 6, 8, 10, 11, 12]:
            tme = time.strftime("%d-%m-%Y %H:%M:%S", time.localtime(i["ctime"]))
        mainrelease = [
            f"主评论发布时间：\t\t{tme}",
            f"Main comment release time: \t\t\t{tme}",
            f"主評論釋出時間：\t\t{tme}",
            f"メインコメントの投稿時間：\t\t\t{tme}",
            f"Veröffentlichungszeit des Hauptkommentars：\t\t\t{tme}",
            f"Date de publication du commentaire principal :\t\t\t{tme}",
            f"เวลาโพสต์ความคิดเห็นหลัก：\t\t\t{tme}",
            f"주요 댓글 게시 시간：\t\t\t{tme}",
            f"Время публикации основного комментария：\t\t\t{tme}",
            f"Thời gian đăng bình luận chính：\t\t\t{tme}",
            f"Hora de publicação do comentário principal：\t\t\t{tme}",
            f"Hora de publicación del comentario principal：\t\t\t{tme}",
            f"Waktu posting komentar utama：\t\t\t{tme}",
        ]
        rt.output_text.insert(INSERT, mainrelease[rt.lang])
        rt.output_text.insert(INSERT, "\n————————————————————\n")
    rt.output_text.configure(state=DISABLED)


def query_other_comments() -> None:  # 查询其他评论
    tool_labels = [
        ("专栏评论", "音频评论", "动态评论", "相簿评论"),
        ("Column comments", "Audio comments", "Dynamic comments", "Album comments"),
        ("專欄評論", "音訊評論", "動態評論", "相簿評論"),
        ("Column comments", "Audio comments", "Dynamic comments", "Album comments"),
        ("Column comments", "Audio comments", "Dynamic comments", "Album comments"),
        ("Column comments", "Audio comments", "Dynamic comments", "Album comments"),
        ("Column comments", "Audio comments", "Dynamic comments", "Album comments"),
        ("Column comments", "Audio comments", "Dynamic comments", "Album comments"),
        ("Column comments", "Audio comments", "Dynamic comments", "Album comments"),
        ("Column comments", "Audio comments", "Dynamic comments", "Album comments"),
        ("Column comments", "Audio comments", "Dynamic comments", "Album comments"),
        ("Column comments", "Audio comments", "Dynamic comments", "Album comments"),
        ("Column comments", "Audio comments", "Dynamic comments", "Album comments"),
    ]
    col = lambda tpid=12: query_video_comments(tpid)
    aud = lambda: col(14)
    dyn = lambda: col(17)
    alb = lambda: col(11)
    rt.tool_menu(rt.menu_items[rt.lang][10][0], zip(tool_labels[rt.lang], (col, aud, dyn, alb)), side="left")


def get_recommendations() -> None:  # 获取单视频推荐列表
    while True:
        vid = rt.askstring(
            title=rt.window_title,
            prompt="输入B站视频av号或BV号或者链接（不加av或BV按av号算，链接目前只支持BV，结果每次都有可能不一样）...",
        )
        if vid == None:
            return None
        lvid2 = ["av", "BV", "bv"]
        if vid[:4] == "http":
            try:
                vid = vid[vid.index("BV") :][:12]
            except Exception:
                vid = "ytdb"
        if (
            vid != None
            and vid[0:2] not in lvid2
            and vid[0:1] not in rt.lvid1
            and vid not in rt.lvid1
        ):
            rt.showwarning(title=rt.window_title, message="请重新输入")
        else:
            break
    if vid == None:
        return None
    if vid[0:2] == "av" or vid[0:2] == "BV" or vid[0:2] == "bv":
        url = "https://www.bilibili.com/video/" + vid
    elif vid[0:1] in rt.lvid1:
        url = "https://www.bilibili.com/video/av" + vid
    if vid[0:2] == "av":
        avid = vid[2:]
        detail_url = "https://api.bilibili.com/x/web-interface/archive/related?aid=" + avid
        page2 = rt.request_api(detail_url, headers=rt.headers)
        soup2 = read_api_response(page2)
    elif vid[0:1] in rt.lvid1:
        avid = vid
        detail_url = "https://api.bilibili.com/x/web-interface/archive/related?aid=" + vid
        page2 = rt.request_api(detail_url, headers=rt.headers)
        soup2 = read_api_response(page2)
    elif vid[0:2] == "BV" or vid[0:2] == "bv":
        url3 = "https://api.bilibili.com/x/web-interface/archive/related?bvid=" + vid
        page3 = rt.request_api(url3, headers=rt.headers)
        soup2 = read_api_response(page3)
    status_code = api_code(soup2)
    if status_code != 0:
        msge = api_message(soup2)
        if msge == "啥都木有":
            msge = "视频不存在"
        rt.showwarning(title=rt.window_title, message="由于 " + msge + "(" + str(status_code) + ") ，信息获取失败！")
    else:
        data = soup2["data"]
        if len(data) == 0:
            rt.showwarning(title=rt.window_title, message="无数据")
        else:
            rt.outpt()
            for i in data:
                avid = i["aid"]
                bvid = i["bvid"]
                tpn = i["tname"]
                tpid = i["tid"]
                description = i["desc"]
                title = i["title"]
                uname = i["owner"]["name"]
                user_id = i["owner"]["mid"]
                stat = i["stat"]
                play = stat["view"]
                danm = stat["danmaku"]
                rpl = stat["reply"]
                favo = stat["favorite"]
                coin = stat["coin"]
                shar = stat["share"]
                try:
                    location = i["dimension"]["pub_location"]
                except Exception:
                    location = "无"
                dura = "%02d:%02d" % divmod(i["duration"], 60)
                like = stat["like"]
                url4 = i["short_link_v2"]
                rt.output_text.insert(
                    INSERT,
                    f"视频标题：\t\t{title}"
                    + f"\n视频AV号：\t\tav{avid}"
                    + f"\n视频BV号：\t\t{bvid}"
                    + f"\n视频简介：\n{description}"
                    + f"\n视频时长：\t\t{dura}"
                    + f"\n视频分区：\t\t{tpn}（{tpid}）"
                    + f"\n视频发布地区：\t\t{location}"
                    + f"\n播放量：\t\t{play}"
                    + f"\n点赞量：\t\t{like}"
                    + f"\n收藏量：\t\t{favo}"
                    + f"\n弹幕量：\t\t{danm}"
                    + f"\n评论量：\t\t{rpl}"
                    + f"\n投币量：\t\t{coin}"
                    + f"\n分享量：\t\t{shar}"
                    + f"\n视频短链接：\t\t{url4}"
                    + f"\nUP主昵称 / UID：\t\t{uname} / {user_id}",
                )
                rt.output_text.insert(INSERT, "\n————————————————————————————————————————————————\n")
            rt.output_text.configure(state=DISABLED)
