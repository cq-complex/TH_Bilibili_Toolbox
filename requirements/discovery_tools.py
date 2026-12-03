"""Toolbox discovery tools."""

import time
from tkinter import DISABLED, INSERT
from webbrowser import open as wopen

from . import app_runtime as rt
from .bili_api import api_code, api_data, api_message, read_api_response, require_api_success


def get_wallpaper() -> None:  # 获取APP首页壁纸
    # 此接口会拒绝普通浏览器请求（HTTP 412）；使用 APP 请求头并保留正确的 sign 参数。
    url = "https://app.bilibili.com/x/v2/splash/brand/list?appkey=1d8b6e7d45233436&ts=0&sign=78a89e153cd6231a4a4d55013aa063ce"
    wallpaper_headers = {
        "User-Agent": "Mozilla/5.0 BiliDroid/7.16.0 (bbcallen@gmail.com)",
        "Referer": "https://www.bilibili.com/",
    }
    try:
        page = rt.request_api(url, headers=wallpaper_headers, timeout=10)
        ls = api_data(page).get("list") or []
    except Exception as error:
        rt.showwarning(title=rt.window_title, message=f"获取开屏壁纸失败：{error}")
        return None
    rt.outpt()
    widget = rt.output_text

    def open_wallpaper_link(event) -> None:
        """在默认浏览器中打开被点击的壁纸链接。"""
        click_index = widget.index(f"@{event.x},{event.y}")
        ranges = widget.tag_ranges("wallpaper_link")
        for start, end in zip(ranges[0::2], ranges[1::2]):
            if widget.compare(start, "<=", click_index) and widget.compare(click_index, "<", end):
                wopen(widget.get(start, end))
                break

    if rt.console is None:
        widget.configure(tabs=(round(60 * rt.dpi_scale), round(260 * rt.dpi_scale)))
        widget.tag_configure("wallpaper_link", foreground="#0a58ca", underline=True)
        widget.tag_bind("wallpaper_link", "<Button-1>", open_wallpaper_link)
        widget.tag_bind("wallpaper_link", "<Enter>", lambda event: widget.configure(cursor="hand2"))
        widget.tag_bind("wallpaper_link", "<Leave>", lambda event: widget.configure(cursor=""))
    rt.output_text.insert(INSERT, "编号\t名称\t壁纸链接\n")
    rt.output_text.insert(INSERT, "─" * 80 + "\n")
    for i in ls:
        ids = str(i.get("id", ""))
        thumb = str(i.get("thumb", ""))
        thumb_name = str(i.get("thumb_name", ""))
        if not thumb:
            continue
        rt.output_text.insert(INSERT, f"{ids}\t{thumb_name}\t")
        rt.output_text.insert(INSERT, thumb, ("wallpaper_link",))
        rt.output_text.insert(INSERT, "\n")
    rt.output_text.configure(state=DISABLED)


def search_video() -> None:  # 搜索视频
    for t in range(1, rt.MAX_RETRIES + 1):
        try:
            page = rt.request_api(
                "https://api.bilibili.com/x/web-interface/search/type?search_type=video&keyword=114514",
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
    response_data = read_api_response(page)
    if api_code(response_data) == -412:
        rt.showwarning(title=rt.window_title, message=api_message(response_data) + "，请先登录！")
    elif api_code(response_data) != 0:
        rt.showwarning(
            title=rt.window_title,
            message="出现错误：" + api_message(response_data) + "(" + str(api_code(response_data)) + ")",
        )
    else:
        searkey = rt.askstring(title=rt.window_title, prompt="输入你要搜索的内容...")
        if searkey == None:
            return None
        pge = rt.askinteger(title=rt.window_title, prompt="输入搜索内容页码（一页20个，默认第一页）...")
        if pge == None:
            pge = 1
        detail_url = f"https://api.bilibili.com/x/web-interface/search/type?search_type=video&keyword={searkey}&page={pge}"
        order_list = {
            0: "totalrank",
            1: "click",
            2: "pubdate",
            3: "dm",
            4: "stow",
            5: "scores",
            None: "totalrank",
        }
        odri = rt.askinteger(
            title=rt.window_title,
            prompt="输入排序方式：\n0:综合排序（默认）\n1:最多点击\n2:最新发布\n3:最多弹幕\n4:最多收藏\n5:最多评论",
        )
        try:
            order = order_list[odri]
        except Exception:
            order = order_list[0]
        dura = rt.askinteger(
            title=rt.window_title,
            prompt="输入视频时长：\n0:全部（默认）\n1:10min以下\n2:10-30min\n3:30-60min\n4:60min以上",
        )
        if dura == None or not 0 <= dura <= 4:
            dura = 0
        detail_url += f"&order={order}&duration={dura}"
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
        soup2 = require_api_success(read_api_response(page2))
        try:
            resl = soup2["data"]["result"] or []
        except Exception:
            rt.showwarning(title=rt.window_title, message="无结果")
        else:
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
            for i in resl:
                uname = i["author"]
                user_id = i["mid"]
                title = i["title"].replace("&quot;", '"').replace("&amp;", "&")
                title = title.replace('<em class="keyword">', "[[[").replace(
                    "</em>", "]]]"
                )
                avid = i["aid"]
                bvid = i["bvid"]
                urls = "https://www.bilibili.com/video/" + bvid
                dura = i["duration"]
                tpn = i["typename"]
                tpid = i["typeid"]
                play = i["play"]
                like = i["like"]
                favo = i["favorites"]
                pubdate = time.strftime(
                    "%Y-%m-%d %H:%M:%S", time.localtime(i["pubdate"])
                )
                desc = i["description"]
                tag = i["tag"]
                if rt.lang == 0:
                    rt.output_text.insert(
                        INSERT,
                        f"视频标题：\t\t{title}"
                        + f"\n视频AV号：\t\tav{avid}"
                        + f"\n视频BV号：\t\t{bvid}"
                        + f"\n视频标签：\t\t{tag}"
                        + f"\n视频总时长：\t\t{dura}"
                        + f"\n视频发布时间：\t\t{pubdate}"
                        + f"\n视频分区：\t\t{tpn}（{tpid}）"
                        + f"\n视频简介：\n{desc}"
                        + f'\n合作视频：\t\t{"是" if i["is_union_video"] else "否"}'
                        + f"\n播放量：\t\t{play}"
                        + f"\n点赞量：\t\t{like}"
                        + f"\n收藏量：\t\t{favo}"
                        + f"\n视频链接：\t\t{urls}"
                        + f"\nUP主昵称 / UID：\t\t{uname} / {user_id}",
                    )
                elif rt.lang == 1:
                    rt.output_text.insert(
                        INSERT,
                        f"Title: \t\t\t{title}"
                        + f"\nAVID: \t\t\tav{avid}"
                        + f"\nBVID: \t\t\t{bvid}"
                        + f"\nVideo tag: \t\t\t{tag}"
                        + f"\nVideo duration: \t\t\t{dura}"
                        + f"\nRelease time: \t\t\t{pubdate}"
                        + f"\nVideo partition: \t\t\t{tpn} ({tpid})"
                        + f"\nVideo introduction: \n{desc}"
                        + f'\nUnion video: \t\t\t{"Yes" if i["is_union_video"] else "No"}'
                        + f"\nPlay count: \t\t\t{play}"
                        + f"\nLike count: \t\t\t{like}"
                        + f"\nFavorite count: \t\t\t{favo}"
                        + f"\nVideo link: \t\t\t{urls}"
                        + f"\nUP master's nickname / UID: \t\t\t{uname} / {user_id}",
                    )
                elif rt.lang == 2:
                    rt.output_text.insert(
                        INSERT,
                        f"影片標題：\t\t{rt.to_traditional(title)}"
                        + f"\n影片AV號：\t\tav{avid}"
                        + f"\n影片BV號：\t\t{bvid}"
                        + f"\n影片標籤：\t\t{rt.to_traditional(tag)}"
                        + f"\n影片總時長：\t\t{dura}"
                        + f"\n影片釋出時間：\t\t{pubdate}"
                        + f"\n影片分區：\t\t{rt.to_traditional(tpn)}（{tpid}）"
                        + f"\n影片簡介：\n{rt.to_traditional(desc)}"
                        + f'\n合作影片：\t\t{"是" if i["is_union_video"] else "否"}'
                        + f"\n播放量：\t\t{play}"
                        + f"\n點贊量：\t\t{like}"
                        + f"\n收藏量：\t\t{favo}"
                        + f"\n影片連結：\t\t{urls}"
                        + f"\nUP主暱稱 / UID：\t\t{uname} / {user_id}",
                    )
                elif rt.lang == 3:
                    rt.output_text.insert(
                        INSERT,
                        f"Title: \t\t\t{title}"
                        + f"\nAVID: \t\t\tav{avid}"
                        + f"\nBVID: \t\t\t{bvid}"
                        + f"\nVideo tag: \t\t\t{tag}"
                        + f"\nVideo duration: \t\t\t{dura}"
                        + f"\nRelease time: \t\t\t{pubdate}"
                        + f"\nVideo partition: \t\t\t{tpn} ({tpid})"
                        + f"\nVideo introduction: \n{desc}"
                        + f'\nUnion video: \t\t\t{"Yes" if i["is_union_video"] else "No"}'
                        + f"\nPlay count: \t\t\t{play}"
                        + f"\nLike count: \t\t\t{like}"
                        + f"\nFavorite count: \t\t\t{favo}"
                        + f"\nVideo link: \t\t\t{urls}"
                        + f"\nUP master's nickname / UID: \t\t\t{uname} / {user_id}",
                    )
                elif rt.lang == 4:
                    rt.output_text.insert(
                        INSERT,
                        f"Title: \t\t\t{title}"
                        + f"\nAVID: \t\t\tav{avid}"
                        + f"\nBVID: \t\t\t{bvid}"
                        + f"\nVideo tag: \t\t\t{tag}"
                        + f"\nVideo duration: \t\t\t{dura}"
                        + f"\nRelease time: \t\t\t{pubdate}"
                        + f"\nVideo partition: \t\t\t{tpn} ({tpid})"
                        + f"\nVideo introduction: \n{desc}"
                        + f'\nUnion video: \t\t\t{"Yes" if i["is_union_video"] else "No"}'
                        + f"\nPlay count: \t\t\t{play}"
                        + f"\nLike count: \t\t\t{like}"
                        + f"\nFavorite count: \t\t\t{favo}"
                        + f"\nVideo link: \t\t\t{urls}"
                        + f"\nUP master's nickname / UID: \t\t\t{uname} / {user_id}",
                    )
                elif rt.lang == 5:
                    rt.output_text.insert(
                        INSERT,
                        f"Title: \t\t\t{title}"
                        + f"\nAVID: \t\t\tav{avid}"
                        + f"\nBVID: \t\t\t{bvid}"
                        + f"\nVideo tag: \t\t\t{tag}"
                        + f"\nVideo duration: \t\t\t{dura}"
                        + f"\nRelease time: \t\t\t{pubdate}"
                        + f"\nVideo partition: \t\t\t{tpn} ({tpid})"
                        + f"\nVideo introduction: \n{desc}"
                        + f'\nUnion video: \t\t\t{"Yes" if i["is_union_video"] else "No"}'
                        + f"\nPlay count: \t\t\t{play}"
                        + f"\nLike count: \t\t\t{like}"
                        + f"\nFavorite count: \t\t\t{favo}"
                        + f"\nVideo link: \t\t\t{urls}"
                        + f"\nUP master's nickname / UID: \t\t\t{uname} / {user_id}",
                    )
                elif rt.lang == 6:
                    rt.output_text.insert(
                        INSERT,
                        f"Title: \t\t\t{title}"
                        + f"\nAVID: \t\t\tav{avid}"
                        + f"\nBVID: \t\t\t{bvid}"
                        + f"\nVideo tag: \t\t\t{tag}"
                        + f"\nVideo duration: \t\t\t{dura}"
                        + f"\nRelease time: \t\t\t{pubdate}"
                        + f"\nVideo partition: \t\t\t{tpn} ({tpid})"
                        + f"\nVideo introduction: \n{desc}"
                        + f'\nUnion video: \t\t\t{"Yes" if i["is_union_video"] else "No"}'
                        + f"\nPlay count: \t\t\t{play}"
                        + f"\nLike count: \t\t\t{like}"
                        + f"\nFavorite count: \t\t\t{favo}"
                        + f"\nVideo link: \t\t\t{urls}"
                        + f"\nUP master's nickname / UID: \t\t\t{uname} / {user_id}",
                    )
                elif rt.lang == 7:
                    rt.output_text.insert(
                        INSERT,
                        f"Title: \t\t\t{title}"
                        + f"\nAVID: \t\t\tav{avid}"
                        + f"\nBVID: \t\t\t{bvid}"
                        + f"\nVideo tag: \t\t\t{tag}"
                        + f"\nVideo duration: \t\t\t{dura}"
                        + f"\nRelease time: \t\t\t{pubdate}"
                        + f"\nVideo partition: \t\t\t{tpn} ({tpid})"
                        + f"\nVideo introduction: \n{desc}"
                        + f'\nUnion video: \t\t\t{"Yes" if i["is_union_video"] else "No"}'
                        + f"\nPlay count: \t\t\t{play}"
                        + f"\nLike count: \t\t\t{like}"
                        + f"\nFavorite count: \t\t\t{favo}"
                        + f"\nVideo link: \t\t\t{urls}"
                        + f"\nUP master's nickname / UID: \t\t\t{uname} / {user_id}",
                    )
                elif rt.lang == 8:
                    rt.output_text.insert(
                        INSERT,
                        f"Title: \t\t\t{title}"
                        + f"\nAVID: \t\t\tav{avid}"
                        + f"\nBVID: \t\t\t{bvid}"
                        + f"\nVideo tag: \t\t\t{tag}"
                        + f"\nVideo duration: \t\t\t{dura}"
                        + f"\nRelease time: \t\t\t{pubdate}"
                        + f"\nVideo partition: \t\t\t{tpn} ({tpid})"
                        + f"\nVideo introduction: \n{desc}"
                        + f'\nUnion video: \t\t\t{"Yes" if i["is_union_video"] else "No"}'
                        + f"\nPlay count: \t\t\t{play}"
                        + f"\nLike count: \t\t\t{like}"
                        + f"\nFavorite count: \t\t\t{favo}"
                        + f"\nVideo link: \t\t\t{urls}"
                        + f"\nUP master's nickname / UID: \t\t\t{uname} / {user_id}",
                    )
                elif rt.lang == 9:
                    rt.output_text.insert(
                        INSERT,
                        f"Title: \t\t\t{title}"
                        + f"\nAVID: \t\t\tav{avid}"
                        + f"\nBVID: \t\t\t{bvid}"
                        + f"\nVideo tag: \t\t\t{tag}"
                        + f"\nVideo duration: \t\t\t{dura}"
                        + f"\nRelease time: \t\t\t{pubdate}"
                        + f"\nVideo partition: \t\t\t{tpn} ({tpid})"
                        + f"\nVideo introduction: \n{desc}"
                        + f'\nUnion video: \t\t\t{"Yes" if i["is_union_video"] else "No"}'
                        + f"\nPlay count: \t\t\t{play}"
                        + f"\nLike count: \t\t\t{like}"
                        + f"\nFavorite count: \t\t\t{favo}"
                        + f"\nVideo link: \t\t\t{urls}"
                        + f"\nUP master's nickname / UID: \t\t\t{uname} / {user_id}",
                    )
                elif rt.lang == 10:
                    rt.output_text.insert(
                        INSERT,
                        f"Title: \t\t\t{title}"
                        + f"\nAVID: \t\t\tav{avid}"
                        + f"\nBVID: \t\t\t{bvid}"
                        + f"\nVideo tag: \t\t\t{tag}"
                        + f"\nVideo duration: \t\t\t{dura}"
                        + f"\nRelease time: \t\t\t{pubdate}"
                        + f"\nVideo partition: \t\t\t{tpn} ({tpid})"
                        + f"\nVideo introduction: \n{desc}"
                        + f'\nUnion video: \t\t\t{"Yes" if i["is_union_video"] else "No"}'
                        + f"\nPlay count: \t\t\t{play}"
                        + f"\nLike count: \t\t\t{like}"
                        + f"\nFavorite count: \t\t\t{favo}"
                        + f"\nVideo link: \t\t\t{urls}"
                        + f"\nUP master's nickname / UID: \t\t\t{uname} / {user_id}",
                    )
                elif rt.lang == 11:
                    rt.output_text.insert(
                        INSERT,
                        f"Title: \t\t\t{title}"
                        + f"\nAVID: \t\t\tav{avid}"
                        + f"\nBVID: \t\t\t{bvid}"
                        + f"\nVideo tag: \t\t\t{tag}"
                        + f"\nVideo duration: \t\t\t{dura}"
                        + f"\nRelease time: \t\t\t{pubdate}"
                        + f"\nVideo partition: \t\t\t{tpn} ({tpid})"
                        + f"\nVideo introduction: \n{desc}"
                        + f'\nUnion video: \t\t\t{"Yes" if i["is_union_video"] else "No"}'
                        + f"\nPlay count: \t\t\t{play}"
                        + f"\nLike count: \t\t\t{like}"
                        + f"\nFavorite count: \t\t\t{favo}"
                        + f"\nVideo link: \t\t\t{urls}"
                        + f"\nUP master's nickname / UID: \t\t\t{uname} / {user_id}",
                    )
                elif rt.lang == 12:
                    rt.output_text.insert(
                        INSERT,
                        f"Title: \t\t\t{title}"
                        + f"\nAVID: \t\t\tav{avid}"
                        + f"\nBVID: \t\t\t{bvid}"
                        + f"\nVideo tag: \t\t\t{tag}"
                        + f"\nVideo duration: \t\t\t{dura}"
                        + f"\nRelease time: \t\t\t{pubdate}"
                        + f"\nVideo partition: \t\t\t{tpn} ({tpid})"
                        + f"\nVideo introduction: \n{desc}"
                        + f'\nUnion video: \t\t\t{"Yes" if i["is_union_video"] else "No"}'
                        + f"\nPlay count: \t\t\t{play}"
                        + f"\nLike count: \t\t\t{like}"
                        + f"\nFavorite count: \t\t\t{favo}"
                        + f"\nVideo link: \t\t\t{urls}"
                        + f"\nUP master's nickname / UID: \t\t\t{uname} / {user_id}",
                    )
                rt.output_text.insert(INSERT, "\n————————————————————————————————————————————————\n")
            rt.output_text.configure(state=DISABLED)


def search_other() -> None:  # 搜索其他
    tool_labels = [
        (
            "搜索专栏",
            "搜索番剧",
            "搜索影视",
            "搜索直播间及主播",
            "搜索话题",
            "搜索用户",
            "搜索相簿",
        ),
        (
            "Search Columns",
            "Search Bangumi",
            "Search Movies",
            "Search live streaming rooms and anchors",
            "Search Subjects(Tags)",
            "Search accounts",
            "Search Albums",
        ),
        (
            "搜尋專欄",
            "搜尋番劇",
            "搜尋影視",
            "搜尋直播間及主播",
            "搜尋話題",
            "搜尋用戶",
            "搜尋相簿",
        ),
        (
            "Search Columns",
            "Search Bangumi",
            "Search Movies",
            "Search live streaming rooms and anchors",
            "Search Subjects(Tags)",
            "Search accounts",
            "Search Albums",
        ),
        (
            "Search Columns",
            "Search Bangumi",
            "Search Movies",
            "Search live streaming rooms and anchors",
            "Search Subjects(Tags)",
            "Search accounts",
            "Search Albums",
        ),
        (
            "Search Columns",
            "Search Bangumi",
            "Search Movies",
            "Search live streaming rooms and anchors",
            "Search Subjects(Tags)",
            "Search accounts",
            "Search Albums",
        ),
        (
            "Search Columns",
            "Search Bangumi",
            "Search Movies",
            "Search live streaming rooms and anchors",
            "Search Subjects(Tags)",
            "Search accounts",
            "Search Albums",
        ),
        (
            "Search Columns",
            "Search Bangumi",
            "Search Movies",
            "Search live streaming rooms and anchors",
            "Search Subjects(Tags)",
            "Search accounts",
            "Search Albums",
        ),
        (
            "Search Columns",
            "Search Bangumi",
            "Search Movies",
            "Search live streaming rooms and anchors",
            "Search Subjects(Tags)",
            "Search accounts",
            "Search Albums",
        ),
        (
            "Search Columns",
            "Search Bangumi",
            "Search Movies",
            "Search live streaming rooms and anchors",
            "Search Subjects(Tags)",
            "Search accounts",
            "Search Albums",
        ),
        (
            "Search Columns",
            "Search Bangumi",
            "Search Movies",
            "Search live streaming rooms and anchors",
            "Search Subjects(Tags)",
            "Search accounts",
            "Search Albums",
        ),
        (
            "Search Columns",
            "Search Bangumi",
            "Search Movies",
            "Search live streaming rooms and anchors",
            "Search Subjects(Tags)",
            "Search accounts",
            "Search Albums",
        ),
        (
            "Search Columns",
            "Search Bangumi",
            "Search Movies",
            "Search live streaming rooms and anchors",
            "Search Subjects(Tags)",
            "Search accounts",
            "Search Albums",
        ),
    ]

    def col() -> None:
        page = rt.request_api(
            "https://api.bilibili.com/x/web-interface/search/type?search_type=article&keyword=114514",
            headers=rt.headers,
        )
        response_data = read_api_response(page)
        msg = api_message(response_data)
        if rt.lang != 0 and api_code(response_data) != 0:
            msg = rt.translated_api_message(api_code(response_data), msg)
        if api_code(response_data) == -412:
            nologin = [
                f"{msg}，请先登录！",
                f"{msg}. Please log in first!",
                f"{msg}，請先登入！",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
            ]
            rt.showwarning(title=rt.window_title, message=nologin[rt.lang])
        elif api_code(response_data) != 0:
            erroroccur = [
                f'出现错误：{msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'出現錯誤：{msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
            ]
            rt.showwarning(title=rt.window_title, message=erroroccur[rt.lang])
        else:
            search = [
                "输入你要搜索的内容...",
                "Enter the content you want to search for...",
                "輸入你要搜尋的內容...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
            ]
            searkey = rt.askstring(title=rt.window_title, prompt=search[rt.lang])
            if searkey == None:
                return None
            pginput = [
                "输入搜索内容页码（一页20个，默认第一页）...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "輸入搜尋內容頁碼（一頁20個，默認為第一頁）...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
            ]
            pge = rt.askinteger(title=rt.window_title, prompt=pginput[rt.lang])
            if pge == None:
                pge = 1
            detail_url = f"https://api.bilibili.com/x/web-interface/search/type?search_type=article&keyword={searkey}&page={pge}"
            order_list = {
                0: "totalrank",
                1: "click",
                2: "pubdate",
                3: "dm",
                4: "stow",
                5: "scores",
                6: "attention",
                None: "totalrank",
            }
            odrinput = [
                "输入排序方式：\n0:综合排序（默认）\n1:最多点击\n2:最新发布\n3:最多弹幕\n4:最多收藏\n5:最多评论\n6:最多喜欢",
                "Enter sorting method:\n0:Comprehensive sorting(default)\n1:Maximum clicks\n2:Latest released\n3:Maximum danmaku\n4:Maximum Collections\n5:Most commented\n6:Most Likes",
                "輸入排序方式：\n0:綜合排序（默認）\n1:最多點擊\n2:最新發佈\n3:最多彈幕\n4:最多收藏\n5:最多評論\n6:最多點贊",
                "Enter sorting method:\n0:Comprehensive sorting(default)\n1:Maximum clicks\n2:Latest released\n3:Maximum danmaku\n4:Maximum Collections\n5:Most commented\n6:Most Likes",
                "Enter sorting method:\n0:Comprehensive sorting(default)\n1:Maximum clicks\n2:Latest released\n3:Maximum danmaku\n4:Maximum Collections\n5:Most commented\n6:Most Likes",
                "Enter sorting method:\n0:Comprehensive sorting(default)\n1:Maximum clicks\n2:Latest released\n3:Maximum danmaku\n4:Maximum Collections\n5:Most commented\n6:Most Likes",
                "Enter sorting method:\n0:Comprehensive sorting(default)\n1:Maximum clicks\n2:Latest released\n3:Maximum danmaku\n4:Maximum Collections\n5:Most commented\n6:Most Likes",
                "Enter sorting method:\n0:Comprehensive sorting(default)\n1:Maximum clicks\n2:Latest released\n3:Maximum danmaku\n4:Maximum Collections\n5:Most commented\n6:Most Likes",
                "Enter sorting method:\n0:Comprehensive sorting(default)\n1:Maximum clicks\n2:Latest released\n3:Maximum danmaku\n4:Maximum Collections\n5:Most commented\n6:Most Likes",
                "Enter sorting method:\n0:Comprehensive sorting(default)\n1:Maximum clicks\n2:Latest released\n3:Maximum danmaku\n4:Maximum Collections\n5:Most commented\n6:Most Likes",
                "Enter sorting method:\n0:Comprehensive sorting(default)\n1:Maximum clicks\n2:Latest released\n3:Maximum danmaku\n4:Maximum Collections\n5:Most commented\n6:Most Likes",
                "Enter sorting method:\n0:Comprehensive sorting(default)\n1:Maximum clicks\n2:Latest released\n3:Maximum danmaku\n4:Maximum Collections\n5:Most commented\n6:Most Likes",
                "Enter sorting method:\n0:Comprehensive sorting(default)\n1:Maximum clicks\n2:Latest released\n3:Maximum danmaku\n4:Maximum Collections\n5:Most commented\n6:Most Likes",
            ]
            odri = rt.askinteger(title=rt.window_title, prompt=odrinput[rt.lang])
            try:
                order = order_list[odri]
            except Exception:
                order = order_list[0]
            duration_prompt = [
                "输入专栏分区：\n0:全部（默认）\n1:游戏\n2:动画\n3:生活\n16:轻小说\n17:科技\n28:影视\n29:兴趣",
                "Enter column partition: \n0:All(default)\n1:Game\n2:Animation(Douga)\n3:Life\n16:Light Novel\n17:Technology\n28:Film & TV\n29:Interest",
                "輸入專欄分區：\n0:全部（默認）\n1:遊戲\n2:動畫\n3:生活\n16:輕小說\n17:科技\n28:影視\n29:興趣",
                "Enter column partition: \n0:All(default)\n1:Game\n2:Animation(Douga)\n3:Life\n16:Light Novel\n17:Technology\n28:Film & TV\n29:Interest",
                "Enter column partition: \n0:All(default)\n1:Game\n2:Animation(Douga)\n3:Life\n16:Light Novel\n17:Technology\n28:Film & TV\n29:Interest",
                "Enter column partition: \n0:All(default)\n1:Game\n2:Animation(Douga)\n3:Life\n16:Light Novel\n17:Technology\n28:Film & TV\n29:Interest",
                "Enter column partition: \n0:All(default)\n1:Game\n2:Animation(Douga)\n3:Life\n16:Light Novel\n17:Technology\n28:Film & TV\n29:Interest",
                "Enter column partition: \n0:All(default)\n1:Game\n2:Animation(Douga)\n3:Life\n16:Light Novel\n17:Technology\n28:Film & TV\n29:Interest",
                "Enter column partition: \n0:All(default)\n1:Game\n2:Animation(Douga)\n3:Life\n16:Light Novel\n17:Technology\n28:Film & TV\n29:Interest",
                "Enter column partition: \n0:All(default)\n1:Game\n2:Animation(Douga)\n3:Life\n16:Light Novel\n17:Technology\n28:Film & TV\n29:Interest",
                "Enter column partition: \n0:All(default)\n1:Game\n2:Animation(Douga)\n3:Life\n16:Light Novel\n17:Technology\n28:Film & TV\n29:Interest",
                "Enter column partition: \n0:All(default)\n1:Game\n2:Animation(Douga)\n3:Life\n16:Light Novel\n17:Technology\n28:Film & TV\n29:Interest",
                "Enter column partition: \n0:All(default)\n1:Game\n2:Animation(Douga)\n3:Life\n16:Light Novel\n17:Technology\n28:Film & TV\n29:Interest",
            ]
            dura = rt.askinteger(title=rt.window_title, prompt=duration_prompt[rt.lang])
            if dura == None or not dura in (0, 1, 2, 3, 16, 17, 28, 29):
                dura = 0
            detail_url += f"&order={order}&category_id={dura}"
            page2 = rt.request_api(detail_url, headers=rt.headers)
            soup2 = require_api_success(read_api_response(page2))
            try:
                resl = soup2["data"]["result"] or []
            except Exception:
                noresult = [
                    "无结果",
                    "No results",
                    "無結果",
                    "No results",
                    "No results",
                    "No results",
                    "No results",
                    "No results",
                    "No results",
                    "No results",
                    "No results",
                    "No results",
                    "No results",
                ]
                rt.showwarning(title=rt.window_title, message=noresult[rt.lang])
            else:
                rt.outpt()
                for i in resl:
                    title = i["title"].replace("&quot;", '"')
                    title = title.replace('<em class="keyword">', "[[[").replace(
                        "</em>", "]]]"
                    )
                    if rt.lang == 0:
                        rt.output_text.insert(
                            INSERT,
                            f"专栏标题：\t\t{title}"
                            + f'\n专栏CV号：\t\tcv{i["id"]}'
                            + f'\n专栏子分区：\t\t{i["category_name"]}'
                            + f'\n专栏投稿时间：\t\t{time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(i["pub_time"]))}'
                            + f'\n专栏文章预览：\n{i["desc"]}'
                            + f'\n阅读量：\t\t{i["view"]}'
                            + f'\n点赞量：\t\t{i["like"]}'
                            + f'\n专栏链接：\t\t{"https://www.bilibili.com/read/cv"+str(i["id"])}'
                            + f'\nUP主UID：\t\t{i["mid"]}',
                        )
                    elif rt.lang == 1:
                        rt.output_text.insert(
                            INSERT,
                            f"Column title: \t\t\t{title}"
                            + f'\nColumn CV ID:\t\t\tcv{i["id"]}'
                            + f'\nColumn sub partition:\t\t\t{i["category_name"]}'
                            + f'\nColumn submission time:\t\t\t{time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(i["pub_time"]))}'
                            + f'\nColumn preview:\n{i["desc"]}'
                            + f'\nView count:\t\t\t{i["view"]}'
                            + f'\nLike count:\t\t\t{i["like"]}'
                            + f'\nColumn link:\t\t\t{"https://www.bilibili.com/read/cv"+str(i["id"])}'
                            + f'\nUID of UP master:\t\t\t{i["mid"]}',
                        )
                    elif rt.lang == 2:
                        rt.output_text.insert(
                            INSERT,
                            f"專欄標題：\t\t{rt.to_traditional(title)}"
                            + f'\n專欄CV號：\t\tcv{i["id"]}'
                            + f'\n專欄子分區：\t\t{rt.to_traditional(i["category_name"])}'
                            + f'\n專欄投稿時間：\t\t{time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(i["pub_time"]))}'
                            + f'\n專欄文章預覽：\n{rt.to_traditional(i["desc"])}'
                            + f'\n閱讀量：\t\t{i["view"]}'
                            + f'\n點贊量：\t\t{i["like"]}'
                            + f'\n專欄連結：\t\t{"https://www.bilibili.com/read/cv"+str(i["id"])}'
                            + f'\nUP主UID：\t\t{i["mid"]}',
                        )
                    elif rt.lang == 3:
                        rt.output_text.insert(
                            INSERT,
                            f"Column title: \t\t\t{title}"
                            + f'\nColumn CV ID:\t\t\tcv{i["id"]}'
                            + f'\nColumn sub partition:\t\t\t{i["category_name"]}'
                            + f'\nColumn submission time:\t\t\t{time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(i["pub_time"]))}'
                            + f'\nColumn preview:\n{i["desc"]}'
                            + f'\nView count:\t\t\t{i["view"]}'
                            + f'\nLike count:\t\t\t{i["like"]}'
                            + f'\nColumn link:\t\t\t{"https://www.bilibili.com/read/cv"+str(i["id"])}'
                            + f'\nUID of UP master:\t\t\t{i["mid"]}',
                        )
                    elif rt.lang == 4:
                        rt.output_text.insert(
                            INSERT,
                            f"Column title: \t\t\t{title}"
                            + f'\nColumn CV ID:\t\t\tcv{i["id"]}'
                            + f'\nColumn sub partition:\t\t\t{i["category_name"]}'
                            + f'\nColumn submission time:\t\t\t{time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(i["pub_time"]))}'
                            + f'\nColumn preview:\n{i["desc"]}'
                            + f'\nView count:\t\t\t{i["view"]}'
                            + f'\nLike count:\t\t\t{i["like"]}'
                            + f'\nColumn link:\t\t\t{"https://www.bilibili.com/read/cv"+str(i["id"])}'
                            + f'\nUID of UP master:\t\t\t{i["mid"]}',
                        )
                    elif rt.lang == 5:
                        rt.output_text.insert(
                            INSERT,
                            f"Column title: \t\t\t{title}"
                            + f'\nColumn CV ID:\t\t\tcv{i["id"]}'
                            + f'\nColumn sub partition:\t\t\t{i["category_name"]}'
                            + f'\nColumn submission time:\t\t\t{time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(i["pub_time"]))}'
                            + f'\nColumn preview:\n{i["desc"]}'
                            + f'\nView count:\t\t\t{i["view"]}'
                            + f'\nLike count:\t\t\t{i["like"]}'
                            + f'\nColumn link:\t\t\t{"https://www.bilibili.com/read/cv"+str(i["id"])}'
                            + f'\nUID of UP master:\t\t\t{i["mid"]}',
                        )
                    elif rt.lang == 6:
                        rt.output_text.insert(
                            INSERT,
                            f"Column title: \t\t\t{title}"
                            + f'\nColumn CV ID:\t\t\tcv{i["id"]}'
                            + f'\nColumn sub partition:\t\t\t{i["category_name"]}'
                            + f'\nColumn submission time:\t\t\t{time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(i["pub_time"]))}'
                            + f'\nColumn preview:\n{i["desc"]}'
                            + f'\nView count:\t\t\t{i["view"]}'
                            + f'\nLike count:\t\t\t{i["like"]}'
                            + f'\nColumn link:\t\t\t{"https://www.bilibili.com/read/cv"+str(i["id"])}'
                            + f'\nUID of UP master:\t\t\t{i["mid"]}',
                        )
                    elif rt.lang == 7:
                        rt.output_text.insert(
                            INSERT,
                            f"Column title: \t\t\t{title}"
                            + f'\nColumn CV ID:\t\t\tcv{i["id"]}'
                            + f'\nColumn sub partition:\t\t\t{i["category_name"]}'
                            + f'\nColumn submission time:\t\t\t{time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(i["pub_time"]))}'
                            + f'\nColumn preview:\n{i["desc"]}'
                            + f'\nView count:\t\t\t{i["view"]}'
                            + f'\nLike count:\t\t\t{i["like"]}'
                            + f'\nColumn link:\t\t\t{"https://www.bilibili.com/read/cv"+str(i["id"])}'
                            + f'\nUID of UP master:\t\t\t{i["mid"]}',
                        )
                    elif rt.lang == 8:
                        rt.output_text.insert(
                            INSERT,
                            f"Column title: \t\t\t{title}"
                            + f'\nColumn CV ID:\t\t\tcv{i["id"]}'
                            + f'\nColumn sub partition:\t\t\t{i["category_name"]}'
                            + f'\nColumn submission time:\t\t\t{time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(i["pub_time"]))}'
                            + f'\nColumn preview:\n{i["desc"]}'
                            + f'\nView count:\t\t\t{i["view"]}'
                            + f'\nLike count:\t\t\t{i["like"]}'
                            + f'\nColumn link:\t\t\t{"https://www.bilibili.com/read/cv"+str(i["id"])}'
                            + f'\nUID of UP master:\t\t\t{i["mid"]}',
                        )
                    elif rt.lang == 9:
                        rt.output_text.insert(
                            INSERT,
                            f"Column title: \t\t\t{title}"
                            + f'\nColumn CV ID:\t\t\tcv{i["id"]}'
                            + f'\nColumn sub partition:\t\t\t{i["category_name"]}'
                            + f'\nColumn submission time:\t\t\t{time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(i["pub_time"]))}'
                            + f'\nColumn preview:\n{i["desc"]}'
                            + f'\nView count:\t\t\t{i["view"]}'
                            + f'\nLike count:\t\t\t{i["like"]}'
                            + f'\nColumn link:\t\t\t{"https://www.bilibili.com/read/cv"+str(i["id"])}'
                            + f'\nUID of UP master:\t\t\t{i["mid"]}',
                        )
                    elif rt.lang == 10:
                        rt.output_text.insert(
                            INSERT,
                            f"Column title: \t\t\t{title}"
                            + f'\nColumn CV ID:\t\t\tcv{i["id"]}'
                            + f'\nColumn sub partition:\t\t\t{i["category_name"]}'
                            + f'\nColumn submission time:\t\t\t{time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(i["pub_time"]))}'
                            + f'\nColumn preview:\n{i["desc"]}'
                            + f'\nView count:\t\t\t{i["view"]}'
                            + f'\nLike count:\t\t\t{i["like"]}'
                            + f'\nColumn link:\t\t\t{"https://www.bilibili.com/read/cv"+str(i["id"])}'
                            + f'\nUID of UP master:\t\t\t{i["mid"]}',
                        )
                    elif rt.lang == 11:
                        rt.output_text.insert(
                            INSERT,
                            f"Column title: \t\t\t{title}"
                            + f'\nColumn CV ID:\t\t\tcv{i["id"]}'
                            + f'\nColumn sub partition:\t\t\t{i["category_name"]}'
                            + f'\nColumn submission time:\t\t\t{time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(i["pub_time"]))}'
                            + f'\nColumn preview:\n{i["desc"]}'
                            + f'\nView count:\t\t\t{i["view"]}'
                            + f'\nLike count:\t\t\t{i["like"]}'
                            + f'\nColumn link:\t\t\t{"https://www.bilibili.com/read/cv"+str(i["id"])}'
                            + f'\nUID of UP master:\t\t\t{i["mid"]}',
                        )
                    elif rt.lang == 12:
                        rt.output_text.insert(
                            INSERT,
                            f"Column title: \t\t\t{title}"
                            + f'\nColumn CV ID:\t\t\tcv{i["id"]}'
                            + f'\nColumn sub partition:\t\t\t{i["category_name"]}'
                            + f'\nColumn submission time:\t\t\t{time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(i["pub_time"]))}'
                            + f'\nColumn preview:\n{i["desc"]}'
                            + f'\nView count:\t\t\t{i["view"]}'
                            + f'\nLike count:\t\t\t{i["like"]}'
                            + f'\nColumn link:\t\t\t{"https://www.bilibili.com/read/cv"+str(i["id"])}'
                            + f'\nUID of UP master:\t\t\t{i["mid"]}',
                        )
                    rt.output_text.insert(
                        INSERT, "\n————————————————————————————————————————————————\n"
                    )
                rt.output_text.configure(state=DISABLED)

    def unavailable() -> None:
        rt.showinfo(title=rt.window_title, message="此搜索类型尚未实现 / This search type has not been implemented")

    def acc() -> None:
        for t in range(1, rt.MAX_RETRIES + 1):
            try:
                page = rt.request_api(
                    "https://api.bilibili.com/x/web-interface/search/type?search_type=bili_user&keyword=114514",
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
        response_data = read_api_response(page)
        msg = api_message(response_data)
        if rt.lang != 0 and api_code(response_data) != 0:
            msg = rt.translated_api_message(api_code(response_data), msg)
        if api_code(response_data) == -412:
            nologin = [
                f"{msg}，请先登录！",
                f"{msg}. Please log in first!",
                f"{msg}，請先登入！",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
                f"{msg}. Please log in first!",
            ]
            rt.showwarning(title=rt.window_title, message=nologin[rt.lang])
        elif api_code(response_data) != 0:
            erroroccur = [
                f'出现错误：{msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'出現錯誤：{msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
                f'An error has occurred: {msg}({api_code(response_data)})',
            ]
            rt.showwarning(title=rt.window_title, message=erroroccur[rt.lang])
        else:
            search = [
                "输入你要搜索的内容...",
                "Enter the content you want to search for...",
                "輸入你要搜尋的內容...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
                "Enter the content you want to search for...",
            ]
            searkey = rt.askstring(title=rt.window_title, prompt=search[rt.lang])
            if searkey == None:
                return None
            pginput = [
                "输入搜索内容页码（一页20个，默认第一页）...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "輸入搜尋內容頁碼（一頁20個，默認為第一頁）...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
                "Enter the page number of the search content (20 results per page and default to first page)...",
            ]
            pge = rt.askinteger(title=rt.window_title, prompt=pginput[rt.lang])
            if pge == None:
                pge = 1
            detail_url = f"https://api.bilibili.com/x/web-interface/search/type?search_type=bili_user&keyword={searkey}&page={pge}"
            order_list = {0: "0", 1: "fans", 2: "level", None: "0"}
            odri = rt.askinteger(
                title=rt.window_title,
                prompt="输入排序方式：\n0:默认排序（默认）\n1:粉丝数\n2:用户等级",
            )
            try:
                order = order_list[odri]
            except Exception:
                odri = 0
                order = order_list[0]
            dura = rt.askinteger(
                title=rt.window_title,
                prompt="输入用户分类：\n0:全部（默认）\n1:up主\n2:普通用户\n3:认证用户",
            )
            if dura == None or not dura in (0, 1, 2, 3):
                dura = 0
            detail_url += f"&order={order}&user_type={dura}"
            if odri >= 1:
                odrup = rt.askinteger(
                    title=rt.window_title,
                    prompt="输入排序顺序：\n0:默认排序（默认）\n1:粉丝数\n2:用户等级",
                )
                if odrup > 2 or odrup < 0:
                    odrup = 0
                detail_url += f"&order_sort={odrup}"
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
            soup2 = require_api_success(read_api_response(page2))
            try:
                resl = soup2["data"]["result"] or []
            except Exception:
                rt.showwarning(title=rt.window_title, message="无结果")
            else:
                gdrl = [
                    {1: "男", 2: "女", 3: "保密"},
                    {1: "Male", 2: "Female", 3: "Secret"},
                    {1: "男", 2: "女", 3: "保密"},
                    {1: "Male", 2: "Female", 3: "Secret"},
                    {1: "Male", 2: "Female", 3: "Secret"},
                    {1: "Male", 2: "Female", 3: "Secret"},
                    {1: "Male", 2: "Female", 3: "Secret"},
                    {1: "Male", 2: "Female", 3: "Secret"},
                    {1: "Male", 2: "Female", 3: "Secret"},
                    {1: "Male", 2: "Female", 3: "Secret"},
                    {1: "Male", 2: "Female", 3: "Secret"},
                    {1: "Male", 2: "Female", 3: "Secret"},
                    {1: "Male", 2: "Female", 3: "Secret"},
                ]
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
                for i in resl:
                    if rt.lang == 0:
                        rt.output_text.insert(
                            INSERT,
                            f'用户昵称：\t\t{i["uname"]}'
                            + f'\n用户UID：\t\t{i["mid"]}'
                            + f'\n用户签名：\n{i["usign"]}'
                            + f'\n用户粉丝数：\t\t{i["fans"]}'
                            + f'\n用户稿件数：\t\t{i["videos"]}'
                            + f'\n等级：\t\t{i["level"]}'
                            + f'\n性别：\t\t{gdrl[rt.lang][i["gender"]]}'
                            + f'\n主页链接：\t\thttps://space.bilibili.com/{i["mid"]}'
                            + f'\n是否为up主：\t\t{"是" if i["is_upuser"] else "否"}'
                            + f'\n是否在直播：\t\t{"是" if i["is_live"] else "否"}',
                        )
                    elif rt.lang == 1:
                        rt.output_text.insert(
                            INSERT,
                            f'User Nickname:\t\t\t{i["uname"]}'
                            + f'\nUser ID:\t\t\t{i["mid"]}'
                            + f'\nUser Sign:\n{i["usign"]}'
                            + f'\nFans count:\t\t\t{i["fans"]}'
                            + f'\nVideo count:\t\t\t{i["videos"]}'
                            + f'\nLevel:\t\t\t{i["level"]}'
                            + f'\nGender:\t\t\t{gdrl[rt.lang][i["gender"]]}'
                            + f'\nSpace link:\t\t\thttps://space.bilibili.com/{i["mid"]}'
                            + f'\nUP master:\t\t\t{"Yes" if i["is_upuser"] else "No"}'
                            + f'\nLive status:\t\t\t{"Yes" if i["is_live"] else "No"}',
                        )
                    elif rt.lang == 2:
                        rt.output_text.insert(
                            INSERT,
                            f'使用者暱稱：\t\t{i["uname"]}'
                            + f'\n使用者UID：\t\t{i["mid"]}'
                            + f'\n使用者簽名：\n{rt.to_traditional(i["usign"])}'
                            + f'\n使用者粉絲數：\t\t{i["fans"]}'
                            + f'\n使用者稿件數：\t\t{i["videos"]}'
                            + f'\n等級：\t\t{i["level"]}'
                            + f'\n性別：\t\t{gdrl[rt.lang][i["gender"]]}'
                            + f'\n主頁連結：\t\thttps://space.bilibili.com/{i["mid"]}'
                            + f'\n是否為up主：\t\t{"是" if i["is_upuser"] else "否"}'
                            + f'\n是否在直播：\t\t{"是" if i["is_live"] else "否"}',
                        )
                    elif rt.lang == 3:
                        rt.output_text.insert(
                            INSERT,
                            f'User Nickname:\t\t\t{i["uname"]}'
                            + f'\nUser ID:\t\t\t{i["mid"]}'
                            + f'\nUser Sign:\n{i["usign"]}'
                            + f'\nFans count:\t\t\t{i["fans"]}'
                            + f'\nVideo count:\t\t\t{i["videos"]}'
                            + f'\nLevel:\t\t\t{i["level"]}'
                            + f'\nGender:\t\t\t{gdrl[rt.lang][i["gender"]]}'
                            + f'\nSpace link:\t\t\thttps://space.bilibili.com/{i["mid"]}'
                            + f'\nUP master:\t\t\t{"Yes" if i["is_upuser"] else "No"}'
                            + f'\nLive status:\t\t\t{"Yes" if i["is_live"] else "No"}',
                        )
                    elif rt.lang == 4:
                        rt.output_text.insert(
                            INSERT,
                            f'User Nickname:\t\t\t{i["uname"]}'
                            + f'\nUser ID:\t\t\t{i["mid"]}'
                            + f'\nUser Sign:\n{i["usign"]}'
                            + f'\nFans count:\t\t\t{i["fans"]}'
                            + f'\nVideo count:\t\t\t{i["videos"]}'
                            + f'\nLevel:\t\t\t{i["level"]}'
                            + f'\nGender:\t\t\t{gdrl[rt.lang][i["gender"]]}'
                            + f'\nSpace link:\t\t\thttps://space.bilibili.com/{i["mid"]}'
                            + f'\nUP master:\t\t\t{"Yes" if i["is_upuser"] else "No"}'
                            + f'\nLive status:\t\t\t{"Yes" if i["is_live"] else "No"}',
                        )
                    elif rt.lang == 5:
                        rt.output_text.insert(
                            INSERT,
                            f'User Nickname:\t\t\t{i["uname"]}'
                            + f'\nUser ID:\t\t\t{i["mid"]}'
                            + f'\nUser Sign:\n{i["usign"]}'
                            + f'\nFans count:\t\t\t{i["fans"]}'
                            + f'\nVideo count:\t\t\t{i["videos"]}'
                            + f'\nLevel:\t\t\t{i["level"]}'
                            + f'\nGender:\t\t\t{gdrl[rt.lang][i["gender"]]}'
                            + f'\nSpace link:\t\t\thttps://space.bilibili.com/{i["mid"]}'
                            + f'\nUP master:\t\t\t{"Yes" if i["is_upuser"] else "No"}'
                            + f'\nLive status:\t\t\t{"Yes" if i["is_live"] else "No"}',
                        )
                    elif rt.lang == 6:
                        rt.output_text.insert(
                            INSERT,
                            f'User Nickname:\t\t\t{i["uname"]}'
                            + f'\nUser ID:\t\t\t{i["mid"]}'
                            + f'\nUser Sign:\n{i["usign"]}'
                            + f'\nFans count:\t\t\t{i["fans"]}'
                            + f'\nVideo count:\t\t\t{i["videos"]}'
                            + f'\nLevel:\t\t\t{i["level"]}'
                            + f'\nGender:\t\t\t{gdrl[rt.lang][i["gender"]]}'
                            + f'\nSpace link:\t\t\thttps://space.bilibili.com/{i["mid"]}'
                            + f'\nUP master:\t\t\t{"Yes" if i["is_upuser"] else "No"}'
                            + f'\nLive status:\t\t\t{"Yes" if i["is_live"] else "No"}',
                        )
                    elif rt.lang == 7:
                        rt.output_text.insert(
                            INSERT,
                            f'User Nickname:\t\t\t{i["uname"]}'
                            + f'\nUser ID:\t\t\t{i["mid"]}'
                            + f'\nUser Sign:\n{i["usign"]}'
                            + f'\nFans count:\t\t\t{i["fans"]}'
                            + f'\nVideo count:\t\t\t{i["videos"]}'
                            + f'\nLevel:\t\t\t{i["level"]}'
                            + f'\nGender:\t\t\t{gdrl[rt.lang][i["gender"]]}'
                            + f'\nSpace link:\t\t\thttps://space.bilibili.com/{i["mid"]}'
                            + f'\nUP master:\t\t\t{"Yes" if i["is_upuser"] else "No"}'
                            + f'\nLive status:\t\t\t{"Yes" if i["is_live"] else "No"}',
                        )
                    elif rt.lang == 8:
                        rt.output_text.insert(
                            INSERT,
                            f'User Nickname:\t\t\t{i["uname"]}'
                            + f'\nUser ID:\t\t\t{i["mid"]}'
                            + f'\nUser Sign:\n{i["usign"]}'
                            + f'\nFans count:\t\t\t{i["fans"]}'
                            + f'\nVideo count:\t\t\t{i["videos"]}'
                            + f'\nLevel:\t\t\t{i["level"]}'
                            + f'\nGender:\t\t\t{gdrl[rt.lang][i["gender"]]}'
                            + f'\nSpace link:\t\t\thttps://space.bilibili.com/{i["mid"]}'
                            + f'\nUP master:\t\t\t{"Yes" if i["is_upuser"] else "No"}'
                            + f'\nLive status:\t\t\t{"Yes" if i["is_live"] else "No"}',
                        )
                    elif rt.lang == 9:
                        rt.output_text.insert(
                            INSERT,
                            f'User Nickname:\t\t\t{i["uname"]}'
                            + f'\nUser ID:\t\t\t{i["mid"]}'
                            + f'\nUser Sign:\n{i["usign"]}'
                            + f'\nFans count:\t\t\t{i["fans"]}'
                            + f'\nVideo count:\t\t\t{i["videos"]}'
                            + f'\nLevel:\t\t\t{i["level"]}'
                            + f'\nGender:\t\t\t{gdrl[rt.lang][i["gender"]]}'
                            + f'\nSpace link:\t\t\thttps://space.bilibili.com/{i["mid"]}'
                            + f'\nUP master:\t\t\t{"Yes" if i["is_upuser"] else "No"}'
                            + f'\nLive status:\t\t\t{"Yes" if i["is_live"] else "No"}',
                        )
                    elif rt.lang == 10:
                        rt.output_text.insert(
                            INSERT,
                            f'User Nickname:\t\t\t{i["uname"]}'
                            + f'\nUser ID:\t\t\t{i["mid"]}'
                            + f'\nUser Sign:\n{i["usign"]}'
                            + f'\nFans count:\t\t\t{i["fans"]}'
                            + f'\nVideo count:\t\t\t{i["videos"]}'
                            + f'\nLevel:\t\t\t{i["level"]}'
                            + f'\nGender:\t\t\t{gdrl[rt.lang][i["gender"]]}'
                            + f'\nSpace link:\t\t\thttps://space.bilibili.com/{i["mid"]}'
                            + f'\nUP master:\t\t\t{"Yes" if i["is_upuser"] else "No"}'
                            + f'\nLive status:\t\t\t{"Yes" if i["is_live"] else "No"}',
                        )
                    elif rt.lang == 11:
                        rt.output_text.insert(
                            INSERT,
                            f'User Nickname:\t\t\t{i["uname"]}'
                            + f'\nUser ID:\t\t\t{i["mid"]}'
                            + f'\nUser Sign:\n{i["usign"]}'
                            + f'\nFans count:\t\t\t{i["fans"]}'
                            + f'\nVideo count:\t\t\t{i["videos"]}'
                            + f'\nLevel:\t\t\t{i["level"]}'
                            + f'\nGender:\t\t\t{gdrl[rt.lang][i["gender"]]}'
                            + f'\nSpace link:\t\t\thttps://space.bilibili.com/{i["mid"]}'
                            + f'\nUP master:\t\t\t{"Yes" if i["is_upuser"] else "No"}'
                            + f'\nLive status:\t\t\t{"Yes" if i["is_live"] else "No"}',
                        )
                    elif rt.lang == 12:
                        rt.output_text.insert(
                            INSERT,
                            f'User Nickname:\t\t\t{i["uname"]}'
                            + f'\nUser ID:\t\t\t{i["mid"]}'
                            + f'\nUser Sign:\n{i["usign"]}'
                            + f'\nFans count:\t\t\t{i["fans"]}'
                            + f'\nVideo count:\t\t\t{i["videos"]}'
                            + f'\nLevel:\t\t\t{i["level"]}'
                            + f'\nGender:\t\t\t{gdrl[rt.lang][i["gender"]]}'
                            + f'\nSpace link:\t\t\thttps://space.bilibili.com/{i["mid"]}'
                            + f'\nUP master:\t\t\t{"Yes" if i["is_upuser"] else "No"}'
                            + f'\nLive status:\t\t\t{"Yes" if i["is_live"] else "No"}',
                        )
                    rt.output_text.insert(
                        INSERT, "\n————————————————————————————————————————————————\n"
                    )
                rt.output_text.configure(state=DISABLED)

    actions = (col, unavailable, unavailable, unavailable, unavailable, acc, unavailable)
    rt.tool_menu(rt.menu_items[rt.lang][12][0], zip(tool_labels[rt.lang], actions), side="left")


def get_ranking() -> None:  # 获取最新视频排行榜
    tool_labels = [
        (
            "总排行",
            "动画",
            "",
            "",
            "音乐",
            "舞蹈",
            "游戏",
            "知识",
            "科技",
            "运动",
            "汽车",
            "生活",
            "美食",
            "动物圈",
            "鬼畜",
            "时尚",
            "娱乐",
            "影视",
            "纪录片",
            "电影",
            "电视剧",
        ),
        (
            "Overall ranking",
            "Animation(Douga)",
            "",
            "",
            "Music",
            "Dance",
            "Game",
            "Knowledge",
            "Technology",
            "Sports",
            "Car",
            "Life",
            "Food",
            "Animal",
            "Kichiku",
            "Fashion",
            "Entertainment",
            "Film & TV",
            "Documentary",
            "Movie",
            "TV play",
        ),
        (
            "總排行",
            "動畫",
            "",
            "",
            "音樂",
            "舞蹈",
            "遊戲",
            "知識",
            "科技",
            "運動",
            "汽車",
            "生活",
            "美食",
            "動物圈",
            "鬼畜",
            "時尚",
            "娛樂",
            "影視",
            "紀錄片",
            "電影",
            "電視劇",
        ),
        (
            "総合ランキング",
            "アニメーション",
            "",
            "",
            "音楽",
            "ダンス",
            "ゲーム",
            "知識",
            "技術",
            "スポーツ",
            "自動車",
            "生活",
            "食品",
            "動物",
            "鬼畜",
            "ファッション",
            "エンタメ",
            "映画・ドラマ",
            "ドキュメンタリー",
            "映画",
            "テレビドラマ",
        ),
        (
            "Gesamtwertung",
            "Animation",
            "",
            "",
            "Musik",
            "Tanz",
            "Spiel",
            "Wissen",
            "Technologie",
            "Sport",
            "Auto",
            "Leben",
            "Essen",
            "Tiere",
            "Kichiku",
            "Mode",
            "Unterhaltung",
            "Film & TV",
            "Dokumentation",
            "Film",
            "TV-Serie",
        ),
        (
            "Classement général",
            "Animation",
            "",
            "",
            "Musique",
            "Danse",
            "Jeux",
            "Connaissance",
            "Technologie",
            "Sports",
            "Voitures",
            "Vie",
            "Nourriture",
            "Animaux",
            "Kichiku",
            "Mode",
            "Divertissement",
            "Films et séries",
            "Documentaire",
            "Films",
            "Série TV",
        ),
        (
            "Overall ranking",
            "Animation(Douga)",
            "",
            "",
            "Music",
            "Dance",
            "Game",
            "Knowledge",
            "Technology",
            "Sports",
            "Car",
            "Life",
            "Food",
            "Animal",
            "Kichiku",
            "Fashion",
            "Entertainment",
            "Film & TV",
            "Documentary",
            "Movie",
            "TV play",
        ),
        (
            "Overall ranking",
            "Animation(Douga)",
            "",
            "",
            "Music",
            "Dance",
            "Game",
            "Knowledge",
            "Technology",
            "Sports",
            "Car",
            "Life",
            "Food",
            "Animal",
            "Kichiku",
            "Fashion",
            "Entertainment",
            "Film & TV",
            "Documentary",
            "Movie",
            "TV play",
        ),
        (
            "Overall ranking",
            "Animation(Douga)",
            "",
            "",
            "Music",
            "Dance",
            "Game",
            "Knowledge",
            "Technology",
            "Sports",
            "Car",
            "Life",
            "Food",
            "Animal",
            "Kichiku",
            "Fashion",
            "Entertainment",
            "Film & TV",
            "Documentary",
            "Movie",
            "TV play",
        ),
        (
            "Overall ranking",
            "Animation(Douga)",
            "",
            "",
            "Music",
            "Dance",
            "Game",
            "Knowledge",
            "Technology",
            "Sports",
            "Car",
            "Life",
            "Food",
            "Animal",
            "Kichiku",
            "Fashion",
            "Entertainment",
            "Film & TV",
            "Documentary",
            "Movie",
            "TV play",
        ),
        (
            "Overall ranking",
            "Animation(Douga)",
            "",
            "",
            "Music",
            "Dance",
            "Game",
            "Knowledge",
            "Technology",
            "Sports",
            "Car",
            "Life",
            "Food",
            "Animal",
            "Kichiku",
            "Fashion",
            "Entertainment",
            "Film & TV",
            "Documentary",
            "Movie",
            "TV play",
        ),
        (
            "Overall ranking",
            "Animation(Douga)",
            "",
            "",
            "Music",
            "Dance",
            "Game",
            "Knowledge",
            "Technology",
            "Sports",
            "Car",
            "Life",
            "Food",
            "Animal",
            "Kichiku",
            "Fashion",
            "Entertainment",
            "Film & TV",
            "Documentary",
            "Movie",
            "TV play",
        ),
        (
            "Overall ranking",
            "Animation(Douga)",
            "",
            "",
            "Music",
            "Dance",
            "Game",
            "Knowledge",
            "Technology",
            "Sports",
            "Car",
            "Life",
            "Food",
            "Animal",
            "Kichiku",
            "Fashion",
            "Entertainment",
            "Film & TV",
            "Documentary",
            "Movie",
            "TV play",
        ),
    ]

    def overall(tid=None) -> None:
        url = "https://api.bilibili.com/x/web-interface/ranking/v2?"
        if tid != None:
            url += f"rid={tid}"
        try:
            page = read_api_response(rt.request_api(url, headers=rt.headers))
        except Exception as e:
            wl = [
                f"出现错误：{e}",
                f"An error has occurred: {e}",
                f"發生錯誤：{e}",
                f"エラーが発生しました：{e}",
                f"Ein Fehler ist aufgetreten: {e}",
                f"Une erreur est survenue: {e}",
                f"An error has occurred: {e}",
                f"An error has occurred: {e}",
                f"An error has occurred: {e}",
                f"An error has occurred: {e}",
                f"An error has occurred: {e}",
                f"An error has occurred: {e}",
                f"An error has occurred: {e}",
            ]
            rt.showwarning(title=rt.window_title, message=wl[rt.lang])
            return None
        status_code = api_code(page)
        if status_code != 0:
            msg = api_message(page) if rt.lang == 0 else rt.translated_api_message(status_code, api_message(page))
            wl = [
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
            rt.showwarning(title=rt.window_title, message=wl[rt.lang])
            return None
        data = page["data"]
        rt.outpt()
        if rt.lang == 0:
            rt.output_text.insert(
                INSERT,
                data["note"] + "\n——————————————————————————————————————————————————\n",
            )
        else:
            rt.output_text.insert(
                INSERT,
                rt.foreign.lang1["排行"][rt.lang - 1]
                + "\n——————————————————————————————————————————————————\n",
            )
        lst = data["list"]
        for i in lst:
            avid = i["aid"]
            bvid = i["bvid"]
            fp = i["videos"]
            tpn = i["tname"]
            tpid = i["tid"]
            title = i["title"]
            pbd = i["pubdate"]
            if rt.lang == 0 or rt.lang == 2 or rt.lang == 3:
                pbdate = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(pbd))
            elif rt.lang == 1:
                pbdate = time.strftime("%m-%d-%Y %H:%M:%S", time.localtime(pbd))
            elif rt.lang == 4 or rt.lang == 5:
                pbdate = time.strftime("%d-%m-%Y %H:%M:%S", time.localtime(pbd))
            desc = i["desc"]
            dura = "%02d:%02d" % divmod(i["duration"], 60)
            user_id = i["owner"]["mid"]
            uname = i["owner"]["name"]
            stat = i["stat"]
            view = stat["view"]
            danm = stat["danmaku"]
            rpl = stat["reply"]
            favo = stat["favorite"]
            coin = stat["coin"]
            shar = stat["share"]
            like = stat["like"]
            try:
                location = i["pub_location"]
            except Exception:
                no_info_msg = [
                    "无信息",
                    "No information",
                    "無信息",
                    "情報がありません",
                    "Keine Informationen",
                    "Aucune information",
                    "ไม่มีข้อมูล",
                    "정보 없음",
                    "Нет информации",
                    "Không có thông tin",
                    "Sem informação",
                    "Sin información",
                    "Tidak ada informasi",
                ]
                location = no_info_msg[rt.lang]
            surl = i["short_link_v2"]
            if rt.lang == 0:
                rt.output_text.insert(
                    INSERT,
                    f"视频标题：\t\t{title}"
                    + f"\n视频AV号：\t\tav{avid}"
                    + f"\n视频BV号：\t\t{bvid}"
                    + f"\n视频简介：\n{desc}"
                    + f"\n视频总时长：\t\t{dura}"
                    + f"\n视频分区：\t\t{tpn}（{tpid}）"
                    + f"\n发布日期：\t\t{pbdate}"
                    + f"\n视频分P总数：\t\t{fp}"
                    + f"\n播放量：\t\t{view}"
                    + f"\n点赞量：\t\t{like}"
                    + f"\n收藏量：\t\t{favo}"
                    + f"\n弹幕量：\t\t{danm}"
                    + f"\n评论量：\t\t{rpl}"
                    + f"\n投币量：\t\t{coin}"
                    + f"\n分享量：\t\t{shar}"
                    + f"\n视频发布地区：\t\t{location}"
                    + f"\n视频短链接：\t\t{surl}"
                    + f"\nUP主昵称 / UID：\t\t{uname} / {user_id}",
                )
            elif rt.lang == 1:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{title}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{bvid}"
                    + f"\nIntroduction:\n{desc}"
                    + f"\nTotal time:\t\t\t{dura}"
                    + f"\nPartition: \t\t\t{tpn} ({tpid})"
                    + f"\nAnnounce date:\t\t\t{pbdate}"
                    + f"\nVideo count:\t\t\t{fp}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nDanmaku count:\t\t\t{danm}"
                    + f"\nComment count:\t\t\t{rpl}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nShare count:\t\t\t{shar}"
                    + f"\nAnnounce location:\t\t\t{location}"
                    + f"\nVideo short link:\t\t\t{surl}"
                    + f"\nUP master's nickname / UID:\t\t\t{uname} / {user_id}",
                )
            elif rt.lang == 2:
                rt.output_text.insert(
                    INSERT,
                    f"視頻標題：\t\t{rt.to_traditional(title)}"
                    + f"\n視頻AV號：\t\tav{avid}"
                    + f"\n視頻BV號：\t\t{bvid}"
                    + f"\n視頻簡介：\n{rt.to_traditional(desc)}"
                    + f"\n視頻總時長：\t\t{dura}"
                    + f"\n視頻分區：\t\t{rt.to_traditional(tpn)}（{tpid}）"
                    + f"\n發佈日期：\t\t{pbdate}"
                    + f"\n視頻分P總數：\t\t{fp}"
                    + f"\n播放量：\t\t{view}"
                    + f"\n點贊量：\t\t{like}"
                    + f"\n收藏量：\t\t{favo}"
                    + f"\n彈幕量：\t\t{danm}"
                    + f"\n評論量：\t\t{rpl}"
                    + f"\n投幣量：\t\t{coin}"
                    + f"\n分享量：\t\t{shar}"
                    + f"\n視頻發佈地區：\t\t{rt.to_traditional(location)}"
                    + f"\n視頻短連結：\t\t{surl}"
                    + f"\nUP主暱稱 / UID：\t\t{uname} / {user_id}",
                )
            elif rt.lang == 3:
                rt.output_text.insert(
                    INSERT,
                    f"タイトル:\t\t\t{title}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{bvid}"
                    + f"\n紹介:\n{desc}"
                    + f"\n合計時間:\t\t\t{dura}"
                    + f"\nカテゴリ:\t\t\t{tpn}（{tpid}）"
                    + f"\n公開日:\t\t\t{pbdate}"
                    + f"\n動画数:\t\t\t{fp}"
                    + f"\n再生数:\t\t\t{view}"
                    + f"\nいいね数:\t\t\t{like}"
                    + f"\nお気に入り数:\t\t\t{favo}"
                    + f"\n弾幕数:\t\t\t{danm}"
                    + f"\nコメント数:\t\t\t{rpl}"
                    + f"\nコイン数:\t\t\t{coin}"
                    + f"\nシェア数:\t\t\t{shar}"
                    + f"\n投稿地域:\t\t\t{location}"
                    + f"\n動画の短縮リンク:\t\t\t{surl}"
                    + f"\nUP主ニックネーム / UID:\t\t\t{uname} / {user_id}",
                )
            elif rt.lang == 4:
                rt.output_text.insert(
                    INSERT,
                    f"Titel:\t\t\t{title}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{bvid}"
                    + f"\nEinleitung:\n{desc}"
                    + f"\nGesamtzeit:\t\t\t{dura}"
                    + f"\nPartition: \t\t\t{tpn} ({tpid})"
                    + f"\nVeröffentlichungsdatum:\t\t\t{pbdate}"
                    + f"\nAnzahl der Videos:\t\t\t{fp}"
                    + f"\nAufrufe:\t\t\t{view}"
                    + f"\nLikes:\t\t\t{like}"
                    + f"\nFavoriten:\t\t\t{favo}"
                    + f"\nDanmaku-Anzahl:\t\t\t{danm}"
                    + f"\nKommentare:\t\t\t{rpl}"
                    + f"\nMünzen:\t\t\t{coin}"
                    + f"\nShares:\t\t\t{shar}"
                    + f"\nUpload-Region:\t\t\t{location}"
                    + f"\nVideo-Kurzlink:\t\t\t{surl}"
                    + f"\nSpitzname des UP-Meisters / UID:\t\t\t{uname} / {user_id}",
                )
            elif rt.lang == 5:
                rt.output_text.insert(
                    INSERT,
                    f"Titre:\t\t\t{title}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{bvid}"
                    + f"\nPrésentation:\n{desc}"
                    + f"\nTemps total:\t\t\t{dura}"
                    + f"\nPartition : \t\t\t{tpn} ({tpid})"
                    + f"\nDate de publication:\t\t\t{pbdate}"
                    + f"\nNombre de vidéos:\t\t\t{fp}"
                    + f"\nNombre de vues:\t\t\t{view}"
                    + f"\nNombre de likes:\t\t\t{like}"
                    + f"\nNombre de favoris:\t\t\t{favo}"
                    + f"\nNombre de danmaku:\t\t\t{danm}"
                    + f"\nNombre de commentaires:\t\t\t{rpl}"
                    + f"\nNombre de pièces:\t\t\t{coin}"
                    + f"\nNombre de partages:\t\t\t{shar}"
                    + f"\nRégion de publication:\t\t\t{location}"
                    + f"\nLien court vers la vidéo:\t\t\t{surl}"
                    + f"\nSurnom de l’UP master / UID:\t\t\t{uname} / {user_id}",
                )
            elif rt.lang == 6:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{title}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{bvid}"
                    + f"\nIntroduction:\n{desc}"
                    + f"\nTotal time:\t\t\t{dura}"
                    + f"\nPartition: \t\t\t{tpn} ({tpid})"
                    + f"\nAnnounce date:\t\t\t{pbdate}"
                    + f"\nVideo count:\t\t\t{fp}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nDanmaku count:\t\t\t{danm}"
                    + f"\nComment count:\t\t\t{rpl}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nShare count:\t\t\t{shar}"
                    + f"\nAnnounce location:\t\t\t{location}"
                    + f"\nVideo short link:\t\t\t{surl}"
                    + f"\nUP master's nickname / UID:\t\t\t{uname} / {user_id}",
                )
            elif rt.lang == 7:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{title}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{bvid}"
                    + f"\nIntroduction:\n{desc}"
                    + f"\nTotal time:\t\t\t{dura}"
                    + f"\nPartition: \t\t\t{tpn} ({tpid})"
                    + f"\nAnnounce date:\t\t\t{pbdate}"
                    + f"\nVideo count:\t\t\t{fp}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nDanmaku count:\t\t\t{danm}"
                    + f"\nComment count:\t\t\t{rpl}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nShare count:\t\t\t{shar}"
                    + f"\nAnnounce location:\t\t\t{location}"
                    + f"\nVideo short link:\t\t\t{surl}"
                    + f"\nUP master's nickname / UID:\t\t\t{uname} / {user_id}",
                )
            elif rt.lang == 8:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{title}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{bvid}"
                    + f"\nIntroduction:\n{desc}"
                    + f"\nTotal time:\t\t\t{dura}"
                    + f"\nPartition: \t\t\t{tpn} ({tpid})"
                    + f"\nAnnounce date:\t\t\t{pbdate}"
                    + f"\nVideo count:\t\t\t{fp}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nDanmaku count:\t\t\t{danm}"
                    + f"\nComment count:\t\t\t{rpl}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nShare count:\t\t\t{shar}"
                    + f"\nAnnounce location:\t\t\t{location}"
                    + f"\nVideo short link:\t\t\t{surl}"
                    + f"\nUP master's nickname / UID:\t\t\t{uname} / {user_id}",
                )
            elif rt.lang == 9:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{title}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{bvid}"
                    + f"\nIntroduction:\n{desc}"
                    + f"\nTotal time:\t\t\t{dura}"
                    + f"\nPartition: \t\t\t{tpn} ({tpid})"
                    + f"\nAnnounce date:\t\t\t{pbdate}"
                    + f"\nVideo count:\t\t\t{fp}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nDanmaku count:\t\t\t{danm}"
                    + f"\nComment count:\t\t\t{rpl}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nShare count:\t\t\t{shar}"
                    + f"\nAnnounce location:\t\t\t{location}"
                    + f"\nVideo short link:\t\t\t{surl}"
                    + f"\nUP master's nickname / UID:\t\t\t{uname} / {user_id}",
                )
            elif rt.lang == 10:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{title}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{bvid}"
                    + f"\nIntroduction:\n{desc}"
                    + f"\nTotal time:\t\t\t{dura}"
                    + f"\nPartition: \t\t\t{tpn} ({tpid})"
                    + f"\nAnnounce date:\t\t\t{pbdate}"
                    + f"\nVideo count:\t\t\t{fp}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nDanmaku count:\t\t\t{danm}"
                    + f"\nComment count:\t\t\t{rpl}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nShare count:\t\t\t{shar}"
                    + f"\nAnnounce location:\t\t\t{location}"
                    + f"\nVideo short link:\t\t\t{surl}"
                    + f"\nUP master's nickname / UID:\t\t\t{uname} / {user_id}",
                )
            elif rt.lang == 11:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{title}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{bvid}"
                    + f"\nIntroduction:\n{desc}"
                    + f"\nTotal time:\t\t\t{dura}"
                    + f"\nPartition: \t\t\t{tpn} ({tpid})"
                    + f"\nAnnounce date:\t\t\t{pbdate}"
                    + f"\nVideo count:\t\t\t{fp}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nDanmaku count:\t\t\t{danm}"
                    + f"\nComment count:\t\t\t{rpl}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nShare count:\t\t\t{shar}"
                    + f"\nAnnounce location:\t\t\t{location}"
                    + f"\nVideo short link:\t\t\t{surl}"
                    + f"\nUP master's nickname / UID:\t\t\t{uname} / {user_id}",
                )
            elif rt.lang == 12:
                rt.output_text.insert(
                    INSERT,
                    f"Title:\t\t\t{title}"
                    + f"\nAVID:\t\t\tav{avid}"
                    + f"\nBVID:\t\t\t{bvid}"
                    + f"\nIntroduction:\n{desc}"
                    + f"\nTotal time:\t\t\t{dura}"
                    + f"\nPartition: \t\t\t{tpn} ({tpid})"
                    + f"\nAnnounce date:\t\t\t{pbdate}"
                    + f"\nVideo count:\t\t\t{fp}"
                    + f"\nPlay count:\t\t\t{view}"
                    + f"\nLike count:\t\t\t{like}"
                    + f"\nFavorite count:\t\t\t{favo}"
                    + f"\nDanmaku count:\t\t\t{danm}"
                    + f"\nComment count:\t\t\t{rpl}"
                    + f"\nCoin count:\t\t\t{coin}"
                    + f"\nShare count:\t\t\t{shar}"
                    + f"\nAnnounce location:\t\t\t{location}"
                    + f"\nVideo short link:\t\t\t{surl}"
                    + f"\nUP master's nickname / UID:\t\t\t{uname} / {user_id}",
                )
            rt.output_text.insert(INSERT, "\n——————————————————————————————————————————————————\n")
        rt.output_text.configure(state=DISABLED)

    douga = lambda: overall(1)
    music = lambda: overall(3)
    dance = lambda: overall(129)
    game = lambda: overall(4)
    know = lambda: overall(36)
    tech = lambda: overall(188)
    sports = lambda: overall(234)
    car = lambda: overall(223)
    life = lambda: overall(160)
    food = lambda: overall(211)
    animal = lambda: overall(217)
    kichiku = lambda: overall(119)
    fashion = lambda: overall(155)
    ent = lambda: overall(5)
    cinephile = lambda: overall(181)
    documentary = lambda: overall(177)
    movie = lambda: overall(23)
    tv = lambda: overall(11)
    callbacks = (overall, douga, music, dance, game, know, tech, sports, car, life,
                 food, animal, kichiku, fashion, ent, cinephile, documentary, movie, tv)
    labels = [label for index, label in enumerate(tool_labels[rt.lang]) if index not in (2, 3)]
    rt.tool_menu(rt.menu_items[rt.lang][17][0], zip(labels, callbacks))


def get_must_see() -> None:  # 获取入站必刷视频
    url = "https://api.bilibili.com/x/web-interface/popular/precious?"
    page = rt.request_api(url, headers=rt.headers)
    response_data = read_api_response(page)
    status_code = api_code(response_data)
    if status_code != 0:
        msg = api_message(response_data) if rt.lang == 0 else rt.translated_api_message(status_code, api_message(response_data))
        rt.showwarning(title=rt.window_title, message=f"{msg} ({status_code})")
        return None
    data = response_data["data"]
    rt.outpt()
    video_amount = data["explain"][11:-6]
    if rt.lang == 0:
        rt.output_text.insert(
            INSERT,
            data["title"]
            + "——"
            + data["explain"]
            + "\n——————————————————————————————————————————————————\n",
        )
    else:
        rt.output_text.insert(
            INSERT,
            rt.foreign.lang1["入站必刷"][rt.lang - 1] % video_amount
            + "\n——————————————————————————————————————————————————\n",
        )
    lst = data["list"]
    for i in lst:
        avid = str(i["aid"])
        bvid = i["bvid"]
        fp = str(i["videos"])
        tpn = i["tname"]
        tpid = str(i["tid"])
        title = i["title"]
        pbd = i["pubdate"]
        if rt.lang in [0, 2, 3, 7]:
            pbdate = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(pbd))
        elif rt.lang in [1, 9]:
            pbdate = time.strftime("%m-%d-%Y %H:%M:%S", time.localtime(pbd))
        elif rt.lang in [4, 5, 6, 8, 10, 11, 12]:
            pbdate = time.strftime("%d-%m-%Y %H:%M:%S", time.localtime(pbd))
        desc = i["desc"]
        dura = "%02d:%02d" % divmod(i["duration"], 60)
        user_id = str(i["owner"]["mid"])
        uname = i["owner"]["name"]
        stat = i["stat"]
        view = str(stat["view"])
        danm = str(stat["danmaku"])
        rpl = str(stat["reply"])
        favo = str(stat["favorite"])
        coin = str(stat["coin"])
        shar = str(stat["share"])
        like = str(stat["like"])
        try:
            location = i["pub_location"]
        except Exception:
            no_info_msg = [
                "无信息",
                "No information",
                "無信息",
                "No information",
                "No information",
                "No information",
                "No information",
                "No information",
                "No information",
                "No information",
                "No information",
                "No information",
                "No information",
            ]
            location = no_info_msg[rt.lang]
        surl = i["short_link_v2"]
        reas = i["achievement"]
        if rt.lang == 0:
            rt.output_text.insert(
                INSERT,
                f"视频标题：\t\t{title}"
                + f"\n视频AV号：\t\tav{avid}"
                + f"\n视频BV号：\t\t{bvid}"
                + f"\n视频简介：\n{desc}"
                + f"\n视频总时长：\t\t{dura}"
                + f"\n视频分区：\t\t{tpn}（{tpid}）"
                + f"\n发布日期：\t\t{pbdate}"
                + f"\n视频分P总数：\t\t{fp}"
                + f"\n受推荐理由：\t\t{reas}"
                + f"\n播放量：\t\t{view}"
                + f"\n点赞量：\t\t{like}"
                + f"\n收藏量：\t\t{favo}"
                + f"\n弹幕量：\t\t{danm}"
                + f"\n评论量：\t\t{rpl}"
                + f"\n投币量：\t\t{coin}"
                + f"\n分享量：\t\t{shar}"
                + f"\n视频发布地区：\t\t{location}"
                + f"\n视频短链接：\t\t{surl}"
                + f"\nUP主昵称 / UID：\t\t{uname} / {user_id}",
            )
        elif rt.lang == 1:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{title}"
                + f"\nAVID:\t\t\t\tav{avid}"
                + f"\nBVID:\t\t\t\t{bvid}"
                + f"\nIntroduction:\n{desc}"
                + f"\nTotal time:\t\t\t\t{dura}"
                + f"\nPartition: \t\t\t\t{tpn} ({tpid})"
                + f"\nAnnounce date:\t\t\t\t{pbdate}"
                + f"\nVideo count:\t\t\t\t{fp}"
                + f"\nReason to be recommended:\t\t\t\t{reas}"
                + f"\nPlay count:\t\t\t\t{view}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nDanmaku count:\t\t\t\t{danm}"
                + f"\nComment count:\t\t\t\t{rpl}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nShare count:\t\t\t\t{shar}"
                + f"\nAnnounce location:\t\t\t\t{location}"
                + f"\nVideo short link:\t\t\t\t{surl}"
                + f"\nUP master's nickname / UID:\t\t\t\t{uname} / {user_id}",
            )
        elif rt.lang == 2:
            rt.output_text.insert(
                INSERT,
                f"影片標題：\t\t{rt.to_traditional(title)}"
                + f"\n影片AV號：\t\tav{avid}"
                + f"\n影片BV號：\t\t{bvid}"
                + f"\n影片簡介：\n{rt.to_traditional(desc)}"
                + f"\n影片總時長：\t\t{dura}"
                + f"\n影片分區：\t\t{rt.to_traditional(tpn)}（{tpid}）"
                + f"\n釋出日期：\t\t{pbdate}"
                + f"\n影片分P總數：\t\t{fp}"
                + f"\n受推薦理由：\t\t{rt.to_traditional(reas)}"
                + f"\n播放量：\t\t{view}"
                + f"\n點贊量：\t\t{like}"
                + f"\n收藏量：\t\t{favo}"
                + f"\n彈幕量：\t\t{danm}"
                + f"\n評論量：\t\t{rpl}"
                + f"\n投幣量：\t\t{coin}"
                + f"\n分享量：\t\t{shar}"
                + f"\n影片釋出地區：\t\t{rt.to_traditional(location)}"
                + f"\n影片短連結：\t\t{surl}"
                + f"\nUP主暱稱 / UID：\t\t{uname} / {user_id}",
            )
        elif rt.lang == 3:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{title}"
                + f"\nAVID:\t\t\t\tav{avid}"
                + f"\nBVID:\t\t\t\t{bvid}"
                + f"\nIntroduction:\n{desc}"
                + f"\nTotal time:\t\t\t\t{dura}"
                + f"\nPartition: \t\t\t\t{tpn} ({tpid})"
                + f"\nAnnounce date:\t\t\t\t{pbdate}"
                + f"\nVideo count:\t\t\t\t{fp}"
                + f"\nReason to be recommended:\t\t\t\t{reas}"
                + f"\nPlay count:\t\t\t\t{view}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nDanmaku count:\t\t\t\t{danm}"
                + f"\nComment count:\t\t\t\t{rpl}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nShare count:\t\t\t\t{shar}"
                + f"\nAnnounce location:\t\t\t\t{location}"
                + f"\nVideo short link:\t\t\t\t{surl}"
                + f"\nUP master's nickname / UID:\t\t\t\t{uname} / {user_id}",
            )
        elif rt.lang == 4:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{title}"
                + f"\nAVID:\t\t\t\tav{avid}"
                + f"\nBVID:\t\t\t\t{bvid}"
                + f"\nIntroduction:\n{desc}"
                + f"\nTotal time:\t\t\t\t{dura}"
                + f"\nPartition: \t\t\t\t{tpn} ({tpid})"
                + f"\nAnnounce date:\t\t\t\t{pbdate}"
                + f"\nVideo count:\t\t\t\t{fp}"
                + f"\nReason to be recommended:\t\t\t\t{reas}"
                + f"\nPlay count:\t\t\t\t{view}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nDanmaku count:\t\t\t\t{danm}"
                + f"\nComment count:\t\t\t\t{rpl}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nShare count:\t\t\t\t{shar}"
                + f"\nAnnounce location:\t\t\t\t{location}"
                + f"\nVideo short link:\t\t\t\t{surl}"
                + f"\nUP master's nickname / UID:\t\t\t\t{uname} / {user_id}",
            )
        elif rt.lang == 5:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{title}"
                + f"\nAVID:\t\t\t\tav{avid}"
                + f"\nBVID:\t\t\t\t{bvid}"
                + f"\nIntroduction:\n{desc}"
                + f"\nTotal time:\t\t\t\t{dura}"
                + f"\nPartition: \t\t\t\t{tpn} ({tpid})"
                + f"\nAnnounce date:\t\t\t\t{pbdate}"
                + f"\nVideo count:\t\t\t\t{fp}"
                + f"\nReason to be recommended:\t\t\t\t{reas}"
                + f"\nPlay count:\t\t\t\t{view}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nDanmaku count:\t\t\t\t{danm}"
                + f"\nComment count:\t\t\t\t{rpl}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nShare count:\t\t\t\t{shar}"
                + f"\nAnnounce location:\t\t\t\t{location}"
                + f"\nVideo short link:\t\t\t\t{surl}"
                + f"\nUP master's nickname / UID:\t\t\t\t{uname} / {user_id}",
            )
        elif rt.lang == 6:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{title}"
                + f"\nAVID:\t\t\t\tav{avid}"
                + f"\nBVID:\t\t\t\t{bvid}"
                + f"\nIntroduction:\n{desc}"
                + f"\nTotal time:\t\t\t\t{dura}"
                + f"\nPartition: \t\t\t\t{tpn} ({tpid})"
                + f"\nAnnounce date:\t\t\t\t{pbdate}"
                + f"\nVideo count:\t\t\t\t{fp}"
                + f"\nReason to be recommended:\t\t\t\t{reas}"
                + f"\nPlay count:\t\t\t\t{view}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nDanmaku count:\t\t\t\t{danm}"
                + f"\nComment count:\t\t\t\t{rpl}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nShare count:\t\t\t\t{shar}"
                + f"\nAnnounce location:\t\t\t\t{location}"
                + f"\nVideo short link:\t\t\t\t{surl}"
                + f"\nUP master's nickname / UID:\t\t\t\t{uname} / {user_id}",
            )
        elif rt.lang == 7:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{title}"
                + f"\nAVID:\t\t\t\tav{avid}"
                + f"\nBVID:\t\t\t\t{bvid}"
                + f"\nIntroduction:\n{desc}"
                + f"\nTotal time:\t\t\t\t{dura}"
                + f"\nPartition: \t\t\t\t{tpn} ({tpid})"
                + f"\nAnnounce date:\t\t\t\t{pbdate}"
                + f"\nVideo count:\t\t\t\t{fp}"
                + f"\nReason to be recommended:\t\t\t\t{reas}"
                + f"\nPlay count:\t\t\t\t{view}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nDanmaku count:\t\t\t\t{danm}"
                + f"\nComment count:\t\t\t\t{rpl}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nShare count:\t\t\t\t{shar}"
                + f"\nAnnounce location:\t\t\t\t{location}"
                + f"\nVideo short link:\t\t\t\t{surl}"
                + f"\nUP master's nickname / UID:\t\t\t\t{uname} / {user_id}",
            )
        elif rt.lang == 8:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{title}"
                + f"\nAVID:\t\t\t\tav{avid}"
                + f"\nBVID:\t\t\t\t{bvid}"
                + f"\nIntroduction:\n{desc}"
                + f"\nTotal time:\t\t\t\t{dura}"
                + f"\nPartition: \t\t\t\t{tpn} ({tpid})"
                + f"\nAnnounce date:\t\t\t\t{pbdate}"
                + f"\nVideo count:\t\t\t\t{fp}"
                + f"\nReason to be recommended:\t\t\t\t{reas}"
                + f"\nPlay count:\t\t\t\t{view}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nDanmaku count:\t\t\t\t{danm}"
                + f"\nComment count:\t\t\t\t{rpl}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nShare count:\t\t\t\t{shar}"
                + f"\nAnnounce location:\t\t\t\t{location}"
                + f"\nVideo short link:\t\t\t\t{surl}"
                + f"\nUP master's nickname / UID:\t\t\t\t{uname} / {user_id}",
            )
        elif rt.lang == 9:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{title}"
                + f"\nAVID:\t\t\t\tav{avid}"
                + f"\nBVID:\t\t\t\t{bvid}"
                + f"\nIntroduction:\n{desc}"
                + f"\nTotal time:\t\t\t\t{dura}"
                + f"\nPartition: \t\t\t\t{tpn} ({tpid})"
                + f"\nAnnounce date:\t\t\t\t{pbdate}"
                + f"\nVideo count:\t\t\t\t{fp}"
                + f"\nReason to be recommended:\t\t\t\t{reas}"
                + f"\nPlay count:\t\t\t\t{view}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nDanmaku count:\t\t\t\t{danm}"
                + f"\nComment count:\t\t\t\t{rpl}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nShare count:\t\t\t\t{shar}"
                + f"\nAnnounce location:\t\t\t\t{location}"
                + f"\nVideo short link:\t\t\t\t{surl}"
                + f"\nUP master's nickname / UID:\t\t\t\t{uname} / {user_id}",
            )
        elif rt.lang == 10:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{title}"
                + f"\nAVID:\t\t\t\tav{avid}"
                + f"\nBVID:\t\t\t\t{bvid}"
                + f"\nIntroduction:\n{desc}"
                + f"\nTotal time:\t\t\t\t{dura}"
                + f"\nPartition: \t\t\t\t{tpn} ({tpid})"
                + f"\nAnnounce date:\t\t\t\t{pbdate}"
                + f"\nVideo count:\t\t\t\t{fp}"
                + f"\nReason to be recommended:\t\t\t\t{reas}"
                + f"\nPlay count:\t\t\t\t{view}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nDanmaku count:\t\t\t\t{danm}"
                + f"\nComment count:\t\t\t\t{rpl}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nShare count:\t\t\t\t{shar}"
                + f"\nAnnounce location:\t\t\t\t{location}"
                + f"\nVideo short link:\t\t\t\t{surl}"
                + f"\nUP master's nickname / UID:\t\t\t\t{uname} / {user_id}",
            )
        elif rt.lang == 11:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{title}"
                + f"\nAVID:\t\t\t\tav{avid}"
                + f"\nBVID:\t\t\t\t{bvid}"
                + f"\nIntroduction:\n{desc}"
                + f"\nTotal time:\t\t\t\t{dura}"
                + f"\nPartition: \t\t\t\t{tpn} ({tpid})"
                + f"\nAnnounce date:\t\t\t\t{pbdate}"
                + f"\nVideo count:\t\t\t\t{fp}"
                + f"\nReason to be recommended:\t\t\t\t{reas}"
                + f"\nPlay count:\t\t\t\t{view}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nDanmaku count:\t\t\t\t{danm}"
                + f"\nComment count:\t\t\t\t{rpl}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nShare count:\t\t\t\t{shar}"
                + f"\nAnnounce location:\t\t\t\t{location}"
                + f"\nVideo short link:\t\t\t\t{surl}"
                + f"\nUP master's nickname / UID:\t\t\t\t{uname} / {user_id}",
            )
        elif rt.lang == 12:
            rt.output_text.insert(
                INSERT,
                f"Title:\t\t\t\t{title}"
                + f"\nAVID:\t\t\t\tav{avid}"
                + f"\nBVID:\t\t\t\t{bvid}"
                + f"\nIntroduction:\n{desc}"
                + f"\nTotal time:\t\t\t\t{dura}"
                + f"\nPartition: \t\t\t\t{tpn} ({tpid})"
                + f"\nAnnounce date:\t\t\t\t{pbdate}"
                + f"\nVideo count:\t\t\t\t{fp}"
                + f"\nReason to be recommended:\t\t\t\t{reas}"
                + f"\nPlay count:\t\t\t\t{view}"
                + f"\nLike count:\t\t\t\t{like}"
                + f"\nFavorite count:\t\t\t\t{favo}"
                + f"\nDanmaku count:\t\t\t\t{danm}"
                + f"\nComment count:\t\t\t\t{rpl}"
                + f"\nCoin count:\t\t\t\t{coin}"
                + f"\nShare count:\t\t\t\t{shar}"
                + f"\nAnnounce location:\t\t\t\t{location}"
                + f"\nVideo short link:\t\t\t\t{surl}"
                + f"\nUP master's nickname / UID:\t\t\t\t{uname} / {user_id}",
            )
        rt.output_text.insert(INSERT, "\n——————————————————————————————————————————————————\n")
    rt.output_text.configure(state=DISABLED)
