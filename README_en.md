# TH Bilibili Toolbox

[English](README_en.md) · [Simplified Chinese](README_zh_cn.md) · [Traditional Chinese](README_zh_tw.md)

## Overview

TH Bilibili Toolbox is a desktop app for looking up Bilibili users, videos, live streams, and other content. It also includes account tools such as QR-code sign-in and follower change tracking. TriHydrogen started the project around 2020. Many of the API endpoints were documented by SocialSisterYi in [Bilibili API Collect](https://github.com/SocialSisterYi/bilibili-API-collect).

## Getting started

The app uses Python and Tkinter for its interface, Requests for HTTP calls, and qrcode to generate sign-in codes. On Windows, open a terminal in the extracted project folder and run:

```powershell
python -m pip install -r requirements.txt
python TH_Bilibili_Toolbox.py
```

Keep the `requirements` folder alongside `TH_Bilibili_Toolbox.py`. The first launch uses your system language and the initial font from `requirements/initialize.txt`. Use **Settings** to change and save either choice. HarmonyOS Sans and the Noto families are optional system fonts.

## Usage

Run `python TH_Bilibili_Toolbox.py --cli` to use the terminal. Add `--lang 1` for English. Select **0** to return or exit, type `:back` to cancel a prompt, and press **Ctrl+C** to stop live monitoring.

- Choose **Account → Log in (QR code)**, then scan the code in the Bilibili app and confirm.
- Select **Remember login on this device** before confirming if you want the app to restore your session at startup. On Windows, the unencrypted cookies are stored in `%LOCALAPPDATA%\TH-Bilibili-Toolbox\login.cookies`. Keep the file private. To remove it, select **Sign out and clear saved login** in the QR dialog.
- Choose **Account → Logged-in user actions → Compare follower changes** to compare follower UIDs with your previous scan. An absent UID might mean an unfollow or a manual removal. The API can return a partial list, so verify the results in Bilibili.
- See the [English user manual](Manual.docx) for details on individual tools. Screenshots in the manual may show an earlier version.

## Changelog

### 1.0.0-alpha.4

- Moved language, font, About, and Changelog into Settings. Use the language and font buttons or preview and apply an installed family under Custom font.
- Added Clear all data. It removes local login data, preferences, follower snapshots and monitoring logs after three confirmations with a five-second delay each. Add a legacy log folder if you previously launched the toolbox from another location.

### 1.0.0-alpha.3

- Restored console mode (--cli) with the shared toolbox menus and account session, terminal QR sign-in, follower monitoring, Chinese text conversion, and a working Watch Later list.

### 1.0.0-alpha.2

- Split the main script into feature modules under requirements. Legacy entry points forward calls and warn that they will be removed in 2.0.0.

### 1.0.0-alpha.1

- Added follower UID snapshots to flag possible new followers, unfollows, and manual removals for review.
- Fixed mixed-language menu labels and added a clickable GitHub project link to About.

### 1.0.0-alpha

- Redesigned the main window, removed its banner image and old maintenance notice, and fixed some localized text and language indexing.
- Announced that the nickname availability checker will be removed in 1.1.0.

### v0.14.2

- Normalized API response codes to prevent `KeyError: 'status_code'` and added warnings for timeouts, HTTP errors, and invalid responses.
- Corrected endpoints for audio, streamer information, creator ratings, and live check-ins. Switched comments to pagination and handled empty comment sections.
- Stopped fan-count polling when the window closes and exited setup when input is cancelled.

### v0.14.1

- Added in-app QR-code sign-in and optional local login persistence.
- Fixed user lookup to parse the Bilibili user card response and handle missing fields.

### v0.14.0

- Added high-DPI scaling and automatic language selection. The initialization file now sets only the initial font.
- Filled gaps in the changelog translations, fixed Spanish and Indonesian changelog selection, and corrected missing or misplaced interface text.

### v0.13.1

- This was announced as the final version, and development was paused.

### v0.13.0

- More features now support automatic OpenCC conversion to Traditional Chinese
- Fixed a bug that prevented the Simplified/Traditional Chinese converter from opening under the latest Python version, but the converter still cannot convert correctly (the output text is identical to the input text)
- Fixed a bug where the interface fell back to the default SimSun font after clicking Cancel while changing the custom font
- Added an exit confirmation dialog and a warning dialog for invalid numbers entered when changing the font

### v0.12.0

- Corrected some text
- Reformatted the code to make it more readable
- Began testing the surfacing of errors returned by the Bilibili API
- Moved most components into the "requirements" folder (initialize.txt was not moved because it is optional)
- Note:
- Because of the text cleanup, most of the multilingual text in "Logged user info" was removed and replaced with English; it will be restored later.
- The next version is expected to move directly to a 1.0.0 object-oriented program, which will not be compatible with older versions.

### v0.11.1

- Merged some function code to reduce the program size
- Added the ability to query a user's following list and fan list (login required, so it is placed under "Logged user operation")
- Fixed the error where the "Other tools" window opened in Japanese mode with no buttons
- Added electromagnetic force data to the UP master's video status query
- Note: v1.0.0 will turn the program fully object-oriented and make it more open-source

### v0.11.0

- Using the OpenCC module to convert text into Traditional Chinese, making Traditional Chinese mode coverage more comprehensive (OpenCC project address: https://github.com/BYVoid/OpenCC)
- Dropped the requirement for the pyglet module.
- Fixed the issue where the real-time fan count window could not be closed and became unresponsive when exiting the program
- Revised some Traditional Chinese text
- Further improved multilingual support for each function
- When a request fails because the network is unstable, it is now retried until it succeeds or 100 attempts have failed

### v0.10.1

- Locked the window size to prevent layout problems caused by manual resizing
- Redesigned the update log
- Optimized the text of buttons and the "About" interface
- A hint is now shown when a component is run directly
- For text in languages that have not been developed yet, English is used as a placeholder
- Note: Starting from v0.11.0, the pyglet module will be completely abandoned and a new way of changing the interface font will be adopted to reduce program complexity

### v0.10.0

- Changed the font setting logic
- Normalized version numbers to the x.y.z format

<details>
<summary>Earlier releases (v0.0.0–v0.9.99.5)</summary>

### v0.9.99.5

- Changed how fonts are configured.

### v0.9.99.4

- Simplified the code and comment handling. Made UsersEgg.py optional, removed the developer's QQ from the exit dialog, and fixed exit cleanup and scrollbar dragging. Added logged-in user actions with jury eligibility, IP geolocation, and an integrity check. Missing Requests now produces a warning. Added translations for basic membership labels.

### v0.9.99.3

- The main window title and button fonts now follow the selected language. Simplified text handling and began work on searching other types of content.

### v0.9.99.2

- Fixed a bug where querying user information suddenly became unusable. Now when querying v0.9.99 Pre1, an error message will be directly reported because Bilibili seems to have deleted some information in the API.
- Due to API changes on Bilibili, it is no longer possible to retrieve user birthday information when querying user information
- Changed Pre to the version after the last decimal point
- Corrected button text for Simplified Chinese and Traditional Chinese

### v0.9.99 Pre1

- Corrected some text
- Deleted Wbi.py
- When certain non essential components are missing, it will not affect the normal operation of the program.
- Due to the addition of the manual file, some functions such as user manual prompts have been removed.
- Revised some Simplified Chinese and Traditional Chinese texts.
- Optimized the expression of video quantity in must see videos for other languages.

### v0.9.99

- Changed the distribution of interface buttons, making space allocation more reasonable
- Optimized the presentation of introductions in search videos
- The program has been officially renamed as "TH Bilibili Toolbox"!
- Optimized the way titles are changed when changing languages
- Optimized the language processing of some functions
- If Pyglet loads incorrectly, it will prompt and the program can run normally without crashing and exiting directly.
- Added a manual file to help users understand the software usage process more clearly.

### v0.9.98 Pre12

- The search video results include the video release time and video introduction
- Added video publishing region in the recommended video
- Optimized string processing in more features

### v0.9.98 Pre11

- When the pyglet plugin is missing, the program can still be launched, but the text box font cannot be changed.
- Optimized string processing for some features and simplified code (supports Python 3.6 and later versions)

### v0.9.98 Pre10

- Changed some text
- Removed SMS login and account password login, added Cookies login method
- Changed developer's nickname (Bilibili has synchronized the change)
- Added initialize.txt as the initialization file. When the file exists, entering the program will no longer require setting the language. The format is: the first line "language=" followed by the language code, and the second line "font=" followed by the font code. If the format is incorrect, an error will be reported. If the file does not exist, the language selection interface will still be displayed

### v0.9.98 Pre9

- Added SMS verification code logging method
- Changed English text in the buttons

### v0.9.98 Pre8

- Text fonts can be changed now. HarmonyOS Sans series and Windows default font series are supported now.

### v0.9.98 Pre7

- Transformed the fonts of the text in some languages into "HarmonyOS Sans" Series (Pyglet is required), but for some certain language such as Thai, Korean, Amharic, Armenian, they will still use the corresponding Windows default fonts (e.g. Korean uses "Malgun Gothic")
- Basically fixed the bug successfully that requests will be banned in most functions

### v0.9.98 Pre6

- Started testing Thai in a small amount of functions
- Changed the first line of language-changing site, enabling which to display text of corresponding language
- Corrected "Mode" into "Func" in the Update log

### v0.9.98 Pre5

- Started testing English, Traditional Chinese, Japanese, German, French, Vietnamese text in a small amount of functions
- Banned undeveloped functions
- Notice: Due to Bilibili Risk-controlling system, most functions has been not available including logging. Future versions may contain the fixes(I'm not sure, but in v0.9.98 Pre7, it has successfully been fixed).

### v0.9.98 Pre4

- Added the function of Seeing the real-time fan amount of an account, enabling users to see the change of the new-come celebrities' fans!
- Trimmered the font size of the title
- Added the notice in the text of developing functions

### v0.9.98 Pre3

- Normal text in most functions was shifted into text box, which enabled users to copy the text

### v0.9.98 Pre2

- The html symbol in inquiring the account-banning announcement of Little dark house was too bothering to deal with. Hence, we removed the function.

### v0.9.98

- Continue adding tremendous functions and proceed to develope
- Multi-language will return and parts of language text is put in new "foreign.py"
- Pre* version number will be added from here on

### v0.9.97

- Deleted the number at the beginning of the button and stopped naming the functions with Func*(which is alse the leftover of pure-commandline versions)

### v0.9.96

- Successfully developed the function of inquiring live-streaming room ID

### v0.9.94

- Successfully developed the function of Getting recommendation list of a video (which will be different every time, so don't be confused when you discover so)
- Added duration in video inquiring

### v0.9.91

- Removed repeated windows in all functions(which was the leftover of pure-commandline versions)
- Cited a new API in the function of Inquiring user information, enabling which to recover
- Recovered the Easter Egg of Inquiring users, whice was put in "UsersEgg.py"

### v0.9.9

- The final version before v1.0.0 comes!
- Added tremendous functions which was about to be developed. It is estimated that these functions will be entirely developed and pass the test in v1.0.0
- Successfully developed audio inquiring

### v0.9.85

- Added the function of searching videos and optimized the process of logging

### v0.9.81

- Major: Logging was successfully developed, enabling us to develop more interesting fuctions in the future

### v0.9.8

- Basically improved all the algorithms
- Update log was divided to an individual file named "logabout.py"
- Added the function of converting AVID to BVID
- Start developing logging function

### v0.9.78

- Combining two functions of programme inquiring, and supported EPID. Added some information in it.
- The merged lookup used a new data-processing method.

### v0.9.75

- Optimized some text

### v0.9.7

- Comment inquiring was developed successfully. Updated some code processing methods.

### v0.9.6

- Basically developed Func9
- Added Func7 as Converting BVID to AVID, which could simplify the operation in Func9
- Known Issues:
- Errors may occur when using Func9, which may be caused by some symbols in it. We will make attempts to solve it.(May be fixed in v0.9.8)
- Additional: I was so foolish that we did not realize that Requests plug-in can directly convert api source code to dictionary to simplify the operation. This great discovery may cause an enormous change of the program, which will largely simplify the operation of code processing
- Notice: This version is specifically designed for the Technology Festival of Jinan Xicheng Experimental High School, which is strictly prohibited to be misappropriated. Misappropriation-preventing information will be written into the program in this version. If you find unauthorized misappropriation, connect me through QQ as soon as possible.

### v0.9.5

- Removed Func7
- Greatly simplified the code and reduced the size of the program
- Func8 was combined with a individual dialog box, enabled which to get rid of the command line

### v0.9.4

- Middle version. Started developing the button interface, and we have finished Func1-Func5 till now. Deleted useless code and simplified the code to a great extent
- Stop marking Func in "About this program" and "Update log"

### v0.9.3

- Optimized Func1-Func4, which gave "Cancel" button a practical use
- Temporarily removed Easter Eggs

### v0.9.2

- Better optimized GUI as well as deleted some useless code. Deleted "Input -1 to exit or -2 to return" in "About this program" and "Update Lod" sites in order to simplify the operation

### v0.9.1

- Graphicalize has nearly been completed, as well as simplifying some code. However, we have not improved some functions of graphicalized interface.
- Added the fuction of inquiring comments of a video and searching videos, but they are unfinished now.

### v0.9.0

- Graphicalize of the program has started, which will make the program more visual. However, many bugs may be contained. You can report them to us if you find them!

### v0.8.6

- Added the function as Func2 of checking if a nickname could be used (Checking if a nickname has been occupied or is legal)

### v0.8.5

- Due to the coming graphicalize of our program, the multi-language function was temporarily deleted (has come again in v0.9.98 Pre5)
- Simplified the code to a large extent
- Known Issues:
- Request would definitely be banned in Func1. However, according to our recent inquiry, its API has expired already. Another API will be cited in the future to fix this issue (fixed in v0.9.91)
- The earlier changelog also records separate multilingual and Chinese editions.

### v0.8.4

- Substantial symbols would not be displayed when inquiring the information of an account

### v0.8.3

- According to recent activities in Bilibili, we added multi-language for "Added one day" text

### v0.8.2

- Added Traditional Chinese in Func6
- Fixed the bug that the window would infinitely flash when the request was banned in Func7

### v0.8.0

- Added Traditional Chinese in Func5
- Fixed the bug that the window would infinitely flash after choosing Traditional Chinese when changing language

### v0.7.9

- Added Traditional Chinese in Func3, Func4, Func8
- Fixed the bug that "\n" unexpectedly appeared in the sign of an account

### v0.7.7

- Added Traditional Chinese in Func1, Func2 and "About this program" site
- Known Issues:
- Text would not properly displayed in the functions where Traditional Chinese was not added. It would be fixed after the language is entirely added. As an alternative, you can temporarily use another language now

### v0.7.6

- Added English in Func7

### v0.7.5

- Func8 was entirely improved, which was able to use now

### v0.7.3

- Fixed the bug that error would occur when inquiring certain programs in Func5 and Func6

### v0.7.0

- Added account signs in func1
- Fixed the bug that error would occur when inquiring some certain UID
- Temporarily removed Func2
- Added English in Func6

### v0.6.8

- Added English in the Update log (at that time, machine translation was directly used due to the developer's own skills)

### v0.6.5

- Added English in Func5
- Entirely added English in "About this program" site

### v0.6.3

- Added account level in Func1
- Fixed the bug that the program would crash after inputting UID0 in Func1

### v0.6.2

- Entirely added English in Func4
- Link will be displayed in Func3 and Func4 to facilitate opening the links

### v0.6.0

- Entirely added English in Func3

### v0.5.8

- Func2 and Func3 would remind "Without AV or BV at the beginning of the ID, it will be treated as an AVID"
- Partly added English in Func3

### v0.5.7

- Fixing ambigous English text in Func1
- Adding English in Func2 (but it was useless)

### v0.5.6

- Added multi-language function. Besides, English was added in Homepage and Func1
- Known issues:
- AttributeError would absolutely occur when using Func2, which disabled the function (not fixed and it was replaced by another function in v0.8.6)

### v0.5.3

- Date and time will be displayed when the program is start

### v0.5.2

- Fixed the bug that plug-in checking text could not be seen in command line mode

### v0.5.1

- Adjusted the order of update log to put the latest update at the bottom

### v0.5.0

- Fixed the bug that video introduction could not be shown normally

### v0.4.5

- When the program is started, it will automatically check if the plug-in is installed properly. If not, a notice will be displayed

### v0.4.4

- Fixed the bug that error information was returned when inquiring a programme
- Added the function of inquiring live-streaming room
- Known issues:
- Request would be definitely banned when inquiring live-streaming room (returning the error code -412) (fixed after citing another API in v0.9.96)

### v0.4.0

- Adding some information in Func1 (one more API was cited)

### v0.3.5

- Program inquiring was divided into 2 parts, which enabled users to use SSID or MDID. Nevertheless, EPID is not supported yet

### v0.3.2

- Simplified the code
- Fixed the bug that title could not be showed entirely when inputting a video number of a program

### v0.3.1

- Added the function of inquiring the danmaku of a video
- Fixed the bug that '\n' unexpectedly appeared in the introduction of a video

### v0.3.0

- Enabled users to inquire the information of a column
- Fixed the bug that sometimes BVID was improperly showed in Func3

### v0.2.6

- Enabled users to inquire the information of a video
- Known Issues:
- When inquiring the video numbers of some programmes, title could not be displayed entirely (fixed)

### v0.2.0

- Fixed some faults in the program
- Enabled users to directly input numbers when inquiring videos, columns and programs
- Combined Func1 with Func6
- Added Easter Egg in Func1

### v0.1.1

- Fixed the bug of choosing functions
- Added notice in the 'About the program' site

### v0.1.0

- Most of the functions have been basically improved, and enabled users to inquire the information of accounts.
- Due to the fact that Audio inquiring cannot run properly, the function was temporarily removed.

### v0.0.0

- The first version
- Basic functions: Inquire the nickname of a user; inquire the name of a video; inquire the name of a column; inquire the name of an audio (only the first function is accessible)

</details>

## Contributing and contact

TriHydrogen maintains the project. Bug reports and translation corrections are welcome. For copyright concerns, contact the developer using the details below.

- [GitHub repository](https://github.com/cq-complex/TH_Bilibili_Toolbox)
- [Bilibili profile](https://space.bilibili.com/347752309)
- QQ: 2311804153, 2380994809, 2320032556
- [Douyin profile](https://www.douyin.com/user/MS4wLjABAAAACcwTCGKTUP_gAd6_GS9rk5iKBXHON35KSuQPxEDUiy0?is_search=0&list_name=fans&nt=0)
