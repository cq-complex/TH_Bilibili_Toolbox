"""Toolbox utility tools."""

import time
from tkinter import DISABLED, INSERT

from . import app_runtime as rt
from .bili_api import api_code, api_message, read_api_response


def convert_av_to_bv() -> None:  # AV号转BV号
    if not rt.avbv_available:
        moduleloss = [
            "avbv.py插件缺失",
            "Missing plugin avbv.py",
            "avbv.py插件遺失",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
        ]
        rt.showwarning(title=rt.window_title, message=moduleloss[rt.lang])
        return None
    infor = [
        "此功能摘自github的12345-mcpython，若有侵权请联系删除。",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "這個功能為github上的12345-mcpython所提供，若有侵權請聯繫刪除。",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
    ]
    vipt = [
        ("输入B站视频AV号（不加 av）...", "AV号非法！", "BV号：\n"),
        (
            "Input Bilibili video AV ID (Don't add AV at the beginning)...",
            "Invalid AV ID!",
            "BV ID:\n",
        ),
        ("輸入B站視頻AV號（不加 av）...", "AV號非法！", "BV號：\n"),
        (
            "Input Bilibili video AV ID (Don't add AV at the beginning)...",
            "Invalid AV ID!",
            "BV ID:\n",
        ),
        (
            "Input Bilibili video AV ID (Don't add AV at the beginning)...",
            "Invalid AV ID!",
            "BV ID:\n",
        ),
        (
            "Input Bilibili video AV ID (Don't add AV at the beginning)...",
            "Invalid AV ID!",
            "BV ID:\n",
        ),
        (
            "Input Bilibili video AV ID (Don't add AV at the beginning)...",
            "Invalid AV ID!",
            "BV ID:\n",
        ),
        (
            "Input Bilibili video AV ID (Don't add AV at the beginning)...",
            "Invalid AV ID!",
            "BV ID:\n",
        ),
        (
            "Input Bilibili video AV ID (Don't add AV at the beginning)...",
            "Invalid AV ID!",
            "BV ID:\n",
        ),
        (
            "Input Bilibili video AV ID (Don't add AV at the beginning)...",
            "Invalid AV ID!",
            "BV ID:\n",
        ),
        (
            "Input Bilibili video AV ID (Don't add AV at the beginning)...",
            "Invalid AV ID!",
            "BV ID:\n",
        ),
        (
            "Input Bilibili video AV ID (Don't add AV at the beginning)...",
            "Invalid AV ID!",
            "BV ID:\n",
        ),
        (
            "Input Bilibili video AV ID (Don't add AV at the beginning)...",
            "Invalid AV ID!",
            "BV ID:\n",
        ),
    ]
    rt.showinfo(title=rt.window_title, message=infor[rt.lang])
    vid = rt.askinteger(title=rt.window_title, prompt=vipt[rt.lang][0])
    if vid == None:
        return None
    try:
        bvid = rt.av2bv(vid)
    except Exception:
        rt.showwarning(title=rt.window_title, message=vipt[rt.lang][1])
    else:
        rt.outpt(2, 25)
        rt.output_text.insert(INSERT, vipt[rt.lang][2] + str(bvid))
        rt.output_text.config(state=DISABLED)


def convert_bv_to_av() -> None:  # BV号转AV号
    if not rt.avbv_available:
        moduleloss = [
            "avbv.py插件缺失",
            "Missing plugin avbv.py",
            "avbv.py插件遺失",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
            "Missing plugin avbv.py",
        ]
        rt.showwarning(title=rt.window_title, message=moduleloss[rt.lang])
        return None
    infor = [
        "此功能摘自github的12345-mcpython，若有侵权请联系删除。",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "這個功能為github上的12345-mcpython所提供，若有侵權請聯繫刪除。",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
        "This feature is taken from 12345-mcpython on Github. If there is any infringement, please contact to remove it.",
    ]
    vipt = [
        ("输入B站视频BV号（需以 BV 开头）...", "BV号需以 BV 开头，请重新输入", "BV号非法！", "av号：\n"),
        (
            "Input Bilibili video BV ID...",
            "Please reinput",
            "Invalid BV ID!",
            "AV ID:\n",
        ),
        ("輸入B站視頻BV號（需以 BV 開頭）...", "BV號需以 BV 開頭，請重新輸入", "BV號非法！", "av號：\n"),
        (
            "Input Bilibili video BV ID...",
            "Please reinput",
            "Invalid BV ID!",
            "AV ID:\n",
        ),
        (
            "Input Bilibili video BV ID...",
            "Please reinput",
            "Invalid BV ID!",
            "AV ID:\n",
        ),
        (
            "Input Bilibili video BV ID...",
            "Please reinput",
            "Invalid BV ID!",
            "AV ID:\n",
        ),
        (
            "Input Bilibili video BV ID...",
            "Please reinput",
            "Invalid BV ID!",
            "AV ID:\n",
        ),
        (
            "Input Bilibili video BV ID...",
            "Please reinput",
            "Invalid BV ID!",
            "AV ID:\n",
        ),
        (
            "Input Bilibili video BV ID...",
            "Please reinput",
            "Invalid BV ID!",
            "AV ID:\n",
        ),
        (
            "Input Bilibili video BV ID...",
            "Please reinput",
            "Invalid BV ID!",
            "AV ID:\n",
        ),
        (
            "Input Bilibili video BV ID...",
            "Please reinput",
            "Invalid BV ID!",
            "AV ID:\n",
        ),
        (
            "Input Bilibili video BV ID...",
            "Please reinput",
            "Invalid BV ID!",
            "AV ID:\n",
        ),
        (
            "Input Bilibili video BV ID...",
            "Please reinput",
            "Invalid BV ID!",
            "AV ID:\n",
        ),
    ]
    rt.showinfo(title=rt.window_title, message=infor[rt.lang])
    vid = rt.askstring(title=rt.window_title, prompt=vipt[rt.lang][0])
    if vid == None:
        return None
    lvid2 = ["BV", "bv"]
    while vid[0:2] not in lvid2:
        rt.showwarning(title=rt.window_title, message=vipt[rt.lang][1])
        vid = rt.askstring(title=rt.window_title, prompt=vipt[rt.lang][0])
        if vid == None:
            return None
    else:
        if vid == None:
            return None
        try:
            avid = rt.bv2av(vid)
        except Exception:
            rt.showwarning(title=rt.window_title, message=vipt[rt.lang][2])
        else:
            rt.outpt(2, 25)
            rt.output_text.insert(INSERT, vipt[rt.lang][3] + str(avid))
            rt.output_text.config(state=DISABLED)


def other_tools() -> None:  # 其他工具
    tool_labels = [
        (
            "通过IP确定地理位置",
            "获取当前时间戳（离线）",
            "获取各分区当日投稿数",
            "获取热搜列表",
            "简繁转换器",
        ),
        (
            "Determine geographical location through IP",
            "Get the current timestamp (offline)",
            "Obtain the number of daily submissions from each partition",
            "Get the hot search list",
            "Simplified and Traditional Chinese Converter",
        ),
        (
            "通過IP確定地理位置",
            "取得當前時間戳（離線）",
            "獲取各分區當日投稿數",
            "獲取熱門搜尋列表",
            "簡繁中文轉換器",
        ),
        (
            "IPによる地理的位置の決定",
            "現在のタイムスタンプの取得（オフライン）",
            "パーティションごとの当日の投稿数を取得する",
            "ホット検索リストの取得",
            "簡体字・繁体字変換ツール",
        ),
        (
            "Determine geographical location through IP",
            "Get the current timestamp (offline)",
            "Obtain the number of daily submissions from each partition",
            "Get the hot search list",
            "Simplified and Traditional Chinese Converter",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Determine geographical location through IP",
            "Get the current timestamp (offline)",
            "Obtain the number of daily submissions from each partition",
            "Get the hot search list",
            "Simplified and Traditional Chinese Converter",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Determine geographical location through IP",
            "Get the current timestamp (offline)",
            "Obtain the number of daily submissions from each partition",
            "Get the hot search list",
            "Simplified and Traditional Chinese Converter",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Determine geographical location through IP",
            "Get the current timestamp (offline)",
            "Obtain the number of daily submissions from each partition",
            "Get the hot search list",
            "Simplified and Traditional Chinese Converter",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Determine geographical location through IP",
            "Get the current timestamp (offline)",
            "Obtain the number of daily submissions from each partition",
            "Get the hot search list",
            "Simplified and Traditional Chinese Converter",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Determine geographical location through IP",
            "Get the current timestamp (offline)",
            "Obtain the number of daily submissions from each partition",
            "Get the hot search list",
            "Simplified and Traditional Chinese Converter",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Determine geographical location through IP",
            "Get the current timestamp (offline)",
            "Obtain the number of daily submissions from each partition",
            "Get the hot search list",
            "Simplified and Traditional Chinese Converter",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Determine geographical location through IP",
            "Get the current timestamp (offline)",
            "Obtain the number of daily submissions from each partition",
            "Get the hot search list",
            "Simplified and Traditional Chinese Converter",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
        (
            "Determine geographical location through IP",
            "Get the current timestamp (offline)",
            "Obtain the number of daily submissions from each partition",
            "Get the hot search list",
            "Simplified and Traditional Chinese Converter",
            "Get the follow list of a user",
            "Get the fans list of a user",
        ),
    ]

    def locate() -> None:
        page = rt.request_api(
            "https://api.bilibili.com/x/web-interface/zone?", headers=rt.headers
        )
        response_data = read_api_response(page)
        status_code = api_code(response_data)
        if status_code != 0:
            msg = api_message(response_data) if rt.lang == 0 else rt.translated_api_message(status_code, api_message(response_data))
            warning_msg = [
                f"出现错误：{msg}({status_code})",
                f"An error has occurred: {msg}({status_code})",
                f"出現錯誤：{msg}({status_code})",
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
        try:
            province = data["province"]
        except Exception:
            province = no_info_msg[rt.lang]
        try:
            city = data["city"]
        except Exception:
            city = no_info_msg[rt.lang]
        rt.outsmall()
        if rt.lang == 0:
            rt.output_text.insert(
                INSERT,
                f'公网IP地址：\t\t{data["addr"]}'
                + f'\n国家/地区名：\t\t{data["country"]}'
                + f"\n省/州：\t\t{province}"
                + f"\n城市：\t\t{city}"
                + f'\n运营商名：\t\t{data["isp"]}'
                + f'\n纬度：\t\t{data["latitude"]}'
                + f'\n经度：\t\t{data["longitude"]}'
                + f'\n国家/地区代码：\t\t{data["country_code"]}',
            )
        elif rt.lang == 2:
            rt.output_text.insert(
                INSERT,
                f'公網IP地址：\t\t{data["addr"]}'
                + f'\n國家/地區名：\t\t{rt.to_traditional(data["country"])}'
                + f"\n省/州：\t\t{rt.to_traditional(province)}"
                + f"\n城市：\t\t{rt.to_traditional(city)}"
                + f'\n運營商名：\t\t{rt.to_traditional(data["isp"])}'
                + f'\n緯度：\t\t{data["latitude"]}'
                + f'\n經度：\t\t{data["longitude"]}'
                + f'\n國家/地區程式碼：\t\t{data["country_code"]}',
            )
        rt.output_text.configure(state=DISABLED)

    def timestamp() -> None:
        ts = time.time()
        rt.outpt(2, 25)
        rt.output_text.insert(INSERT, f"{ts}")
        rt.output_text.configure(state=DISABLED)

    def statis() -> None:
        page = rt.request_api(
            "https://api.bilibili.com/x/web-interface/online?", headers=rt.headers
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
        data = response_data["data"]["region_count"]
        rt.outpt()
        if rt.lang == 0:
            rt.output_text.insert(
                INSERT,
                f'动画：\t\t{data["1"]}'
                + f'\n番剧：\t\t{data["13"]}'
                + f'\n国创：\t\t{data["167"]}'
                + f'\n音乐：\t\t{data["3"]}'
                + f'\n舞蹈：\t\t{data["129"]}'
                + f'\n游戏：\t\t{data["4"]}'
                + f'\n单机游戏：\t\t{data["17"]}'
                + f'\n知识：\t\t{data["36"]}'
                + f'\n数码：\t\t{data["188"]}'
                + f'\n生活：\t\t{data["160"]}'
                + f'\n搞笑：\t\t{data["138"]}'
                + f'\n美食圈：\t\t{data["76"]}'
                + f'\n动物圈：\t\t{data["75"]}'
                + f'\n鬼畜：\t\t{data["119"]}'
                + f'\n时尚：\t\t{data["155"]}'
                + f'\n资讯：\t\t{data["202"]}'
                + f'\n娱乐：\t\t{data["5"]}'
                + f'\n影视：\t\t{data["181"]}'
                + f'\n纪录片：\t\t{data["177"]}'
                + f'\n电影：\t\t{data["23"]}'
                + f'\n电视剧：\t\t{data["11"]}',
            )
        elif rt.lang == 1:
            rt.output_text.insert(
                INSERT,
                f'Animation(Douga):\t\t\t{data["1"]}'
                + f'\nBangumi(Anime):\t\t\t{data["13"]}'
                + f'\nChinese animation (Guochuang):\t\t\t{data["167"]}'
                + f'\nMusic:\t\t\t{data["3"]}'
                + f'\nDance:\t\t\t{data["129"]}'
                + f'\nGame:\t\t\t{data["4"]}'
                + f'\nStand-alone game:\t\t\t{data["17"]}'
                + f'\nKnowledge:\t\t\t{data["36"]}'
                + f'\nDigital:\t\t\t{data["188"]}'
                + f'\nLife:\t\t\t{data["160"]}'
                + f'\nFunny:\t\t\t{data["138"]}'
                + f'\nFood:\t\t\t{data["76"]}'
                + f'\nAnimal:\t\t\t{data["75"]}'
                + f'\nKichiku:\t\t\t{data["119"]}'
                + f'\nFashion:\t\t\t{data["155"]}'
                + f'\nInformation:\t\t\t{data["202"]}'
                + f'\nEntertainment:\t\t\t{data["5"]}'
                + f'\nFilm & TV:\t\t\t{data["181"]}'
                + f'\nDocumentary:\t\t\t{data["177"]}'
                + f'\nMovie:\t\t\t{data["23"]}'
                + f'\nTV play:\t\t\t{data["11"]}',
            )
        elif rt.lang == 2:
            rt.output_text.insert(
                INSERT,
                f'動畫：\t\t{data["1"]}'
                + f'\n番劇：\t\t{data["13"]}'
                + f'\n國創：\t\t{data["167"]}'
                + f'\n音樂：\t\t{data["3"]}'
                + f'\n舞蹈：\t\t{data["129"]}'
                + f'\n遊戲：\t\t{data["4"]}'
                + f'\n單機遊戲：\t\t{data["17"]}'
                + f'\n知識：\t\t{data["36"]}'
                + f'\n數位：\t\t{data["188"]}'
                + f'\n生活：\t\t{data["160"]}'
                + f'\n搞笑：\t\t{data["138"]}'
                + f'\n美食圈：\t\t{data["76"]}'
                + f'\n動物圈：\t\t{data["75"]}'
                + f'\n鬼畜：\t\t{data["119"]}'
                + f'\n時尚：\t\t{data["155"]}'
                + f'\n資訊：\t\t{data["202"]}'
                + f'\n娛樂：\t\t{data["5"]}'
                + f'\n影視：\t\t{data["181"]}'
                + f'\n紀錄片：\t\t{data["177"]}'
                + f'\n電影：\t\t{data["23"]}'
                + f'\n電視劇：\t\t{data["11"]}',
            )
        elif rt.lang == 3:
            rt.output_text.insert(
                INSERT,
                f'Animation(Douga):\t\t\t{data["1"]}'
                + f'\nBangumi(Anime):\t\t\t{data["13"]}'
                + f'\nChinese animation (Guochuang):\t\t\t{data["167"]}'
                + f'\nMusic:\t\t\t{data["3"]}'
                + f'\nDance:\t\t\t{data["129"]}'
                + f'\nGame:\t\t\t{data["4"]}'
                + f'\nStand-alone game:\t\t\t{data["17"]}'
                + f'\nKnowledge:\t\t\t{data["36"]}'
                + f'\nDigital:\t\t\t{data["188"]}'
                + f'\nLife:\t\t\t{data["160"]}'
                + f'\nFunny:\t\t\t{data["138"]}'
                + f'\nFood:\t\t\t{data["76"]}'
                + f'\nAnimal:\t\t\t{data["75"]}'
                + f'\nKichiku:\t\t\t{data["119"]}'
                + f'\nFashion:\t\t\t{data["155"]}'
                + f'\nInformation:\t\t\t{data["202"]}'
                + f'\nEntertainment:\t\t\t{data["5"]}'
                + f'\nFilm & TV:\t\t\t{data["181"]}'
                + f'\nDocumentary:\t\t\t{data["177"]}'
                + f'\nMovie:\t\t\t{data["23"]}'
                + f'\nTV play:\t\t\t{data["11"]}',
            )
        elif rt.lang == 4:
            rt.output_text.insert(
                INSERT,
                f'Animation(Douga):\t\t\t{data["1"]}'
                + f'\nBangumi(Anime):\t\t\t{data["13"]}'
                + f'\nChinese animation (Guochuang):\t\t\t{data["167"]}'
                + f'\nMusic:\t\t\t{data["3"]}'
                + f'\nDance:\t\t\t{data["129"]}'
                + f'\nGame:\t\t\t{data["4"]}'
                + f'\nStand-alone game:\t\t\t{data["17"]}'
                + f'\nKnowledge:\t\t\t{data["36"]}'
                + f'\nDigital:\t\t\t{data["188"]}'
                + f'\nLife:\t\t\t{data["160"]}'
                + f'\nFunny:\t\t\t{data["138"]}'
                + f'\nFood:\t\t\t{data["76"]}'
                + f'\nAnimal:\t\t\t{data["75"]}'
                + f'\nKichiku:\t\t\t{data["119"]}'
                + f'\nFashion:\t\t\t{data["155"]}'
                + f'\nInformation:\t\t\t{data["202"]}'
                + f'\nEntertainment:\t\t\t{data["5"]}'
                + f'\nFilm & TV:\t\t\t{data["181"]}'
                + f'\nDocumentary:\t\t\t{data["177"]}'
                + f'\nMovie:\t\t\t{data["23"]}'
                + f'\nTV play:\t\t\t{data["11"]}',
            )
        elif rt.lang == 5:
            rt.output_text.insert(
                INSERT,
                f'Animation(Douga):\t\t\t{data["1"]}'
                + f'\nBangumi(Anime):\t\t\t{data["13"]}'
                + f'\nChinese animation (Guochuang):\t\t\t{data["167"]}'
                + f'\nMusic:\t\t\t{data["3"]}'
                + f'\nDance:\t\t\t{data["129"]}'
                + f'\nGame:\t\t\t{data["4"]}'
                + f'\nStand-alone game:\t\t\t{data["17"]}'
                + f'\nKnowledge:\t\t\t{data["36"]}'
                + f'\nDigital:\t\t\t{data["188"]}'
                + f'\nLife:\t\t\t{data["160"]}'
                + f'\nFunny:\t\t\t{data["138"]}'
                + f'\nFood:\t\t\t{data["76"]}'
                + f'\nAnimal:\t\t\t{data["75"]}'
                + f'\nKichiku:\t\t\t{data["119"]}'
                + f'\nFashion:\t\t\t{data["155"]}'
                + f'\nInformation:\t\t\t{data["202"]}'
                + f'\nEntertainment:\t\t\t{data["5"]}'
                + f'\nFilm & TV:\t\t\t{data["181"]}'
                + f'\nDocumentary:\t\t\t{data["177"]}'
                + f'\nMovie:\t\t\t{data["23"]}'
                + f'\nTV play:\t\t\t{data["11"]}',
            )
        elif rt.lang == 6:
            rt.output_text.insert(
                INSERT,
                f'Animation(Douga):\t\t\t{data["1"]}'
                + f'\nBangumi(Anime):\t\t\t{data["13"]}'
                + f'\nChinese animation (Guochuang):\t\t\t{data["167"]}'
                + f'\nMusic:\t\t\t{data["3"]}'
                + f'\nDance:\t\t\t{data["129"]}'
                + f'\nGame:\t\t\t{data["4"]}'
                + f'\nStand-alone game:\t\t\t{data["17"]}'
                + f'\nKnowledge:\t\t\t{data["36"]}'
                + f'\nDigital:\t\t\t{data["188"]}'
                + f'\nLife:\t\t\t{data["160"]}'
                + f'\nFunny:\t\t\t{data["138"]}'
                + f'\nFood:\t\t\t{data["76"]}'
                + f'\nAnimal:\t\t\t{data["75"]}'
                + f'\nKichiku:\t\t\t{data["119"]}'
                + f'\nFashion:\t\t\t{data["155"]}'
                + f'\nInformation:\t\t\t{data["202"]}'
                + f'\nEntertainment:\t\t\t{data["5"]}'
                + f'\nFilm & TV:\t\t\t{data["181"]}'
                + f'\nDocumentary:\t\t\t{data["177"]}'
                + f'\nMovie:\t\t\t{data["23"]}'
                + f'\nTV play:\t\t\t{data["11"]}',
            )
        elif rt.lang == 7:
            rt.output_text.insert(
                INSERT,
                f'Animation(Douga):\t\t\t{data["1"]}'
                + f'\nBangumi(Anime):\t\t\t{data["13"]}'
                + f'\nChinese animation (Guochuang):\t\t\t{data["167"]}'
                + f'\nMusic:\t\t\t{data["3"]}'
                + f'\nDance:\t\t\t{data["129"]}'
                + f'\nGame:\t\t\t{data["4"]}'
                + f'\nStand-alone game:\t\t\t{data["17"]}'
                + f'\nKnowledge:\t\t\t{data["36"]}'
                + f'\nDigital:\t\t\t{data["188"]}'
                + f'\nLife:\t\t\t{data["160"]}'
                + f'\nFunny:\t\t\t{data["138"]}'
                + f'\nFood:\t\t\t{data["76"]}'
                + f'\nAnimal:\t\t\t{data["75"]}'
                + f'\nKichiku:\t\t\t{data["119"]}'
                + f'\nFashion:\t\t\t{data["155"]}'
                + f'\nInformation:\t\t\t{data["202"]}'
                + f'\nEntertainment:\t\t\t{data["5"]}'
                + f'\nFilm & TV:\t\t\t{data["181"]}'
                + f'\nDocumentary:\t\t\t{data["177"]}'
                + f'\nMovie:\t\t\t{data["23"]}'
                + f'\nTV play:\t\t\t{data["11"]}',
            )
        elif rt.lang == 8:
            rt.output_text.insert(
                INSERT,
                f'Animation(Douga):\t\t\t{data["1"]}'
                + f'\nBangumi(Anime):\t\t\t{data["13"]}'
                + f'\nChinese animation (Guochuang):\t\t\t{data["167"]}'
                + f'\nMusic:\t\t\t{data["3"]}'
                + f'\nDance:\t\t\t{data["129"]}'
                + f'\nGame:\t\t\t{data["4"]}'
                + f'\nStand-alone game:\t\t\t{data["17"]}'
                + f'\nKnowledge:\t\t\t{data["36"]}'
                + f'\nDigital:\t\t\t{data["188"]}'
                + f'\nLife:\t\t\t{data["160"]}'
                + f'\nFunny:\t\t\t{data["138"]}'
                + f'\nFood:\t\t\t{data["76"]}'
                + f'\nAnimal:\t\t\t{data["75"]}'
                + f'\nKichiku:\t\t\t{data["119"]}'
                + f'\nFashion:\t\t\t{data["155"]}'
                + f'\nInformation:\t\t\t{data["202"]}'
                + f'\nEntertainment:\t\t\t{data["5"]}'
                + f'\nFilm & TV:\t\t\t{data["181"]}'
                + f'\nDocumentary:\t\t\t{data["177"]}'
                + f'\nMovie:\t\t\t{data["23"]}'
                + f'\nTV play:\t\t\t{data["11"]}',
            )
        elif rt.lang == 9:
            rt.output_text.insert(
                INSERT,
                f'Animation(Douga):\t\t\t{data["1"]}'
                + f'\nBangumi(Anime):\t\t\t{data["13"]}'
                + f'\nChinese animation (Guochuang):\t\t\t{data["167"]}'
                + f'\nMusic:\t\t\t{data["3"]}'
                + f'\nDance:\t\t\t{data["129"]}'
                + f'\nGame:\t\t\t{data["4"]}'
                + f'\nStand-alone game:\t\t\t{data["17"]}'
                + f'\nKnowledge:\t\t\t{data["36"]}'
                + f'\nDigital:\t\t\t{data["188"]}'
                + f'\nLife:\t\t\t{data["160"]}'
                + f'\nFunny:\t\t\t{data["138"]}'
                + f'\nFood:\t\t\t{data["76"]}'
                + f'\nAnimal:\t\t\t{data["75"]}'
                + f'\nKichiku:\t\t\t{data["119"]}'
                + f'\nFashion:\t\t\t{data["155"]}'
                + f'\nInformation:\t\t\t{data["202"]}'
                + f'\nEntertainment:\t\t\t{data["5"]}'
                + f'\nFilm & TV:\t\t\t{data["181"]}'
                + f'\nDocumentary:\t\t\t{data["177"]}'
                + f'\nMovie:\t\t\t{data["23"]}'
                + f'\nTV play:\t\t\t{data["11"]}',
            )
        elif rt.lang == 10:
            rt.output_text.insert(
                INSERT,
                f'Animation(Douga):\t\t\t{data["1"]}'
                + f'\nBangumi(Anime):\t\t\t{data["13"]}'
                + f'\nChinese animation (Guochuang):\t\t\t{data["167"]}'
                + f'\nMusic:\t\t\t{data["3"]}'
                + f'\nDance:\t\t\t{data["129"]}'
                + f'\nGame:\t\t\t{data["4"]}'
                + f'\nStand-alone game:\t\t\t{data["17"]}'
                + f'\nKnowledge:\t\t\t{data["36"]}'
                + f'\nDigital:\t\t\t{data["188"]}'
                + f'\nLife:\t\t\t{data["160"]}'
                + f'\nFunny:\t\t\t{data["138"]}'
                + f'\nFood:\t\t\t{data["76"]}'
                + f'\nAnimal:\t\t\t{data["75"]}'
                + f'\nKichiku:\t\t\t{data["119"]}'
                + f'\nFashion:\t\t\t{data["155"]}'
                + f'\nInformation:\t\t\t{data["202"]}'
                + f'\nEntertainment:\t\t\t{data["5"]}'
                + f'\nFilm & TV:\t\t\t{data["181"]}'
                + f'\nDocumentary:\t\t\t{data["177"]}'
                + f'\nMovie:\t\t\t{data["23"]}'
                + f'\nTV play:\t\t\t{data["11"]}',
            )
        elif rt.lang == 11:
            rt.output_text.insert(
                INSERT,
                f'Animation(Douga):\t\t\t{data["1"]}'
                + f'\nBangumi(Anime):\t\t\t{data["13"]}'
                + f'\nChinese animation (Guochuang):\t\t\t{data["167"]}'
                + f'\nMusic:\t\t\t{data["3"]}'
                + f'\nDance:\t\t\t{data["129"]}'
                + f'\nGame:\t\t\t{data["4"]}'
                + f'\nStand-alone game:\t\t\t{data["17"]}'
                + f'\nKnowledge:\t\t\t{data["36"]}'
                + f'\nDigital:\t\t\t{data["188"]}'
                + f'\nLife:\t\t\t{data["160"]}'
                + f'\nFunny:\t\t\t{data["138"]}'
                + f'\nFood:\t\t\t{data["76"]}'
                + f'\nAnimal:\t\t\t{data["75"]}'
                + f'\nKichiku:\t\t\t{data["119"]}'
                + f'\nFashion:\t\t\t{data["155"]}'
                + f'\nInformation:\t\t\t{data["202"]}'
                + f'\nEntertainment:\t\t\t{data["5"]}'
                + f'\nFilm & TV:\t\t\t{data["181"]}'
                + f'\nDocumentary:\t\t\t{data["177"]}'
                + f'\nMovie:\t\t\t{data["23"]}'
                + f'\nTV play:\t\t\t{data["11"]}',
            )
        elif rt.lang == 12:
            rt.output_text.insert(
                INSERT,
                f'Animation(Douga):\t\t\t{data["1"]}'
                + f'\nBangumi(Anime):\t\t\t{data["13"]}'
                + f'\nChinese animation (Guochuang):\t\t\t{data["167"]}'
                + f'\nMusic:\t\t\t{data["3"]}'
                + f'\nDance:\t\t\t{data["129"]}'
                + f'\nGame:\t\t\t{data["4"]}'
                + f'\nStand-alone game:\t\t\t{data["17"]}'
                + f'\nKnowledge:\t\t\t{data["36"]}'
                + f'\nDigital:\t\t\t{data["188"]}'
                + f'\nLife:\t\t\t{data["160"]}'
                + f'\nFunny:\t\t\t{data["138"]}'
                + f'\nFood:\t\t\t{data["76"]}'
                + f'\nAnimal:\t\t\t{data["75"]}'
                + f'\nKichiku:\t\t\t{data["119"]}'
                + f'\nFashion:\t\t\t{data["155"]}'
                + f'\nInformation:\t\t\t{data["202"]}'
                + f'\nEntertainment:\t\t\t{data["5"]}'
                + f'\nFilm & TV:\t\t\t{data["181"]}'
                + f'\nDocumentary:\t\t\t{data["177"]}'
                + f'\nMovie:\t\t\t{data["23"]}'
                + f'\nTV play:\t\t\t{data["11"]}',
            )
        rt.output_text.configure(state=DISABLED)

    def hot() -> None:
        for t in range(1, rt.MAX_RETRIES + 1):
            try:
                page = rt.request_api(
                    "https://s.search.bilibili.com/main/hotword?", headers=rt.headers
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
        data = response_data["list"]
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
        for i in data:
            rank = i["pos"]
            kw = i["keyword"]
            if rt.lang == 0:
                rt.output_text.insert(INSERT, f"第{rank}名：\t\t{kw}\n")
            elif rt.lang == 2:
                rt.output_text.insert(INSERT, f"第{rank}名：\t\t{rt.to_traditional(kw)}\n")
            else:
                rt.output_text.insert(INSERT, f"Rank {rank}: \t\t{kw}\n")
        rt.output_text.configure(state=DISABLED)

    def converter() -> None:
        converter_labels = [
            (
                "香港繁体→简体",
                "简体→香港繁体",
                "简体→繁体",
                "简体→台湾繁体",
                "简体→台湾繁体（含短语）",
                "繁体→香港繁体",
                "繁体→简体",
                "繁体→台湾繁体",
                "台湾繁体→简体",
                "台湾繁体→简体（含短语）",
            ),
            (
                "Traditional (Hong Kong) → Simplified",
                "Simplified → Traditional (Hong Kong)",
                "Simplified → Traditional",
                "Simplified → Traditional (Taiwan)",
                "Simplified → Traditional (Taiwan, Phrase)",
                "Traditional → Traditional (Hong Kong)",
                "Traditional → Simplified",
                "Traditional → Traditional (Taiwan)",
                "Traditional (Taiwan) → Simplified",
                "Traditional (Taiwan, Phrase) → Simplified",
            ),
            (
                "香港繁體→簡體",
                "簡體→香港繁體",
                "簡體→繁體",
                "簡體→臺灣繁體",
                "簡體→臺灣繁體（含短語）",
                "繁體→香港繁體",
                "繁體→簡體",
                "繁體→臺灣繁體",
                "臺灣繁體→簡體",
                "臺灣繁體→簡體（含短語）",
            ),
            (
                "Traditional (Hong Kong) → Simplified",
                "Simplified → Traditional (Hong Kong)",
                "Simplified → Traditional",
                "Simplified → Traditional (Taiwan)",
                "Simplified → Traditional (Taiwan, Phrase)",
                "Traditional → Traditional (Hong Kong)",
                "Traditional → Simplified",
                "Traditional → Traditional (Taiwan)",
                "Traditional (Taiwan) → Simplified",
                "Traditional (Taiwan, Phrase) → Simplified",
            ),
            (
                "Traditional (Hong Kong) → Simplified",
                "Simplified → Traditional (Hong Kong)",
                "Simplified → Traditional",
                "Simplified → Traditional (Taiwan)",
                "Simplified → Traditional (Taiwan, Phrase)",
                "Traditional → Traditional (Hong Kong)",
                "Traditional → Simplified",
                "Traditional → Traditional (Taiwan)",
                "Traditional (Taiwan) → Simplified",
                "Traditional (Taiwan, Phrase) → Simplified",
            ),
            (
                "Traditional (Hong Kong) → Simplified",
                "Simplified → Traditional (Hong Kong)",
                "Simplified → Traditional",
                "Simplified → Traditional (Taiwan)",
                "Simplified → Traditional (Taiwan, Phrase)",
                "Traditional → Traditional (Hong Kong)",
                "Traditional → Simplified",
                "Traditional → Traditional (Taiwan)",
                "Traditional (Taiwan) → Simplified",
                "Traditional (Taiwan, Phrase) → Simplified",
            ),
            (
                "Traditional (Hong Kong) → Simplified",
                "Simplified → Traditional (Hong Kong)",
                "Simplified → Traditional",
                "Simplified → Traditional (Taiwan)",
                "Simplified → Traditional (Taiwan, Phrase)",
                "Traditional → Traditional (Hong Kong)",
                "Traditional → Simplified",
                "Traditional → Traditional (Taiwan)",
                "Traditional (Taiwan) → Simplified",
                "Traditional (Taiwan, Phrase) → Simplified",
            ),
            (
                "Traditional (Hong Kong) → Simplified",
                "Simplified → Traditional (Hong Kong)",
                "Simplified → Traditional",
                "Simplified → Traditional (Taiwan)",
                "Simplified → Traditional (Taiwan, Phrase)",
                "Traditional → Traditional (Hong Kong)",
                "Traditional → Simplified",
                "Traditional → Traditional (Taiwan)",
                "Traditional (Taiwan) → Simplified",
                "Traditional (Taiwan, Phrase) → Simplified",
            ),
            (
                "Traditional (Hong Kong) → Simplified",
                "Simplified → Traditional (Hong Kong)",
                "Simplified → Traditional",
                "Simplified → Traditional (Taiwan)",
                "Simplified → Traditional (Taiwan, Phrase)",
                "Traditional → Traditional (Hong Kong)",
                "Traditional → Simplified",
                "Traditional → Traditional (Taiwan)",
                "Traditional (Taiwan) → Simplified",
                "Traditional (Taiwan, Phrase) → Simplified",
            ),
            (
                "Traditional (Hong Kong) → Simplified",
                "Simplified → Traditional (Hong Kong)",
                "Simplified → Traditional",
                "Simplified → Traditional (Taiwan)",
                "Simplified → Traditional (Taiwan, Phrase)",
                "Traditional → Traditional (Hong Kong)",
                "Traditional → Simplified",
                "Traditional → Traditional (Taiwan)",
                "Traditional (Taiwan) → Simplified",
                "Traditional (Taiwan, Phrase) → Simplified",
            ),
            (
                "Traditional (Hong Kong) → Simplified",
                "Simplified → Traditional (Hong Kong)",
                "Simplified → Traditional",
                "Simplified → Traditional (Taiwan)",
                "Simplified → Traditional (Taiwan, Phrase)",
                "Traditional → Traditional (Hong Kong)",
                "Traditional → Simplified",
                "Traditional → Traditional (Taiwan)",
                "Traditional (Taiwan) → Simplified",
                "Traditional (Taiwan, Phrase) → Simplified",
            ),
            (
                "Traditional (Hong Kong) → Simplified",
                "Simplified → Traditional (Hong Kong)",
                "Simplified → Traditional",
                "Simplified → Traditional (Taiwan)",
                "Simplified → Traditional (Taiwan, Phrase)",
                "Traditional → Traditional (Hong Kong)",
                "Traditional → Simplified",
                "Traditional → Traditional (Taiwan)",
                "Traditional (Taiwan) → Simplified",
                "Traditional (Taiwan, Phrase) → Simplified",
            ),
            (
                "Traditional (Hong Kong) → Simplified",
                "Simplified → Traditional (Hong Kong)",
                "Simplified → Traditional",
                "Simplified → Traditional (Taiwan)",
                "Simplified → Traditional (Taiwan, Phrase)",
                "Traditional → Traditional (Hong Kong)",
                "Traditional → Simplified",
                "Traditional → Traditional (Taiwan)",
                "Traditional (Taiwan) → Simplified",
                "Traditional (Taiwan, Phrase) → Simplified",
            ),
        ]
        if not rt.opencc_available:
            rt.showwarning(title=rt.window_title, message="缺少 OpenCC / OpenCC is unavailable")
            return
        if rt.console is not None:
            from functools import partial

            def convert(conversion_type):
                print("输入文本，单独一行输入 . 结束，输入 :back 取消。 / Enter text, then . on its own line (or :back to cancel).")
                lines = []
                while True:
                    line = input()
                    if line == ":back":
                        return
                    if line == ".":
                        break
                    lines.append(line)
                print(rt.trans.convert_text("\n".join(lines), conversion_type))

            actions = (partial(convert, code) for code in rt.trans.CONVERSION_TYPES)
            rt.tool_menu(tool_labels[rt.lang][4], zip(converter_labels[rt.lang], actions))
            return

        rt.trans.main(rt.loading_window)
        rt.trans.input_text.config(font=rt.default_font)
        rt.trans.output_text.config(font=rt.default_font)
        for button, label in zip(rt.trans.trans_buttons, converter_labels[rt.lang]):
            button.config(text=label, font=rt.default_font)
        rt.trans.window.title(rt.window_title)
        rt.trans.window.iconbitmap(rt.icon_file)

    rt.tool_menu(rt.menu_items[rt.lang]["locate"][0], zip(tool_labels[rt.lang], (locate, timestamp, statis, hot, converter)))
