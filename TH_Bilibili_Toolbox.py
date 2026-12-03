"""Launch TH Bilibili Toolbox and offer legacy entry points until 2.0.0."""

from functools import wraps
from warnings import warn

from requirements import app_runtime
from requirements.app_runtime import BilibiliError, NicknameError, SignError, THBiliTools, version
from requirements import account_tools, discovery_tools, lookup_tools, system_tools, utility_tools, video_tools


def _legacy(function, *, window=False):
    @wraps(function)
    def call(*args, **kwargs):
        warn(
            f"TH_Bilibili_Toolbox.{function.__name__} will be removed in 2.0.0; "
            f"use {function.__module__}.{function.__name__} instead.",
            FutureWarning,
            stacklevel=2,
        )
        if window:
            app_runtime.initialize()
        return function(*args, **kwargs)

    return call


query_user_info = _legacy(lookup_tools.query_user_info, window=True)
check_nickname = _legacy(lookup_tools.check_nickname, window=True)
query_audio_info = _legacy(lookup_tools.query_audio_info, window=True)
query_liveroom_info = _legacy(lookup_tools.query_liveroom_info, window=True)
query_user_liveroom = _legacy(lookup_tools.query_user_liveroom, window=True)
query_video_info = _legacy(video_tools.query_video_info, window=True)
query_column_info = _legacy(video_tools.query_column_info, window=True)
query_media_info = _legacy(video_tools.query_media_info, window=True)
query_video_comments = _legacy(video_tools.query_video_comments, window=True)
query_other_comments = _legacy(video_tools.query_other_comments, window=True)
get_recommendations = _legacy(video_tools.get_recommendations, window=True)
get_wallpaper = _legacy(discovery_tools.get_wallpaper, window=True)
search_video = _legacy(discovery_tools.search_video, window=True)
search_other = _legacy(discovery_tools.search_other, window=True)
get_ranking = _legacy(discovery_tools.get_ranking, window=True)
get_must_see = _legacy(discovery_tools.get_must_see, window=True)
view_fan_changes = _legacy(account_tools.view_fan_changes, window=True)
logged_user_info = _legacy(account_tools.logged_user_info, window=True)
logged_user_operations = _legacy(account_tools.logged_user_operations, window=True)
login_qrcode = _legacy(account_tools.login_qrcode, window=True)
login_cookies = _legacy(account_tools.login_cookies, window=True)
convert_av_to_bv = _legacy(utility_tools.convert_av_to_bv, window=True)
convert_bv_to_av = _legacy(utility_tools.convert_bv_to_av, window=True)
other_tools = _legacy(utility_tools.other_tools, window=True)
check_integrity = _legacy(system_tools.check_integrity, window=True)
about_program = _legacy(system_tools.about_program, window=True)
view_changelog = _legacy(system_tools.view_changelog, window=True)
refresh_home = _legacy(system_tools.refresh_home, window=True)
change_language = _legacy(system_tools.change_language, window=True)
change_font = _legacy(system_tools.change_font, window=True)
quit_program = _legacy(system_tools.quit_program, window=True)
configure_dpi_awareness = _legacy(app_runtime.configure_dpi_awareness)
detect_system_language = _legacy(app_runtime.detect_system_language)
get_font_family = _legacy(app_runtime.get_font_family)
request_api = _legacy(app_runtime.request_api)
translated_api_message = _legacy(app_runtime.translated_api_message)
report_callback_error = _legacy(app_runtime.report_callback_error, window=True)
outpt = _legacy(app_runtime.outpt, window=True)
write_to_file = _legacy(app_runtime.write_to_file)
outlabel = _legacy(app_runtime.outlabel, window=True)
time_convert = _legacy(app_runtime.time_convert)
req = _legacy(app_runtime.req)
outsmall = _legacy(app_runtime.outsmall, window=True)


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description="TH Bilibili Toolbox")
    parser.add_argument("--cli", "--console", action="store_true", help="Run in the terminal")
    parser.add_argument("--lang", type=int, choices=range(13), help="Console language (0: Chinese, 1: English, ...)")
    options = parser.parse_args()
    if options.cli:
        app_runtime.run_console(options.lang)
    elif options.lang is not None:
        parser.error("--lang requires --cli")
    else:
        app_runtime.run()
