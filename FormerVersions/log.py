dl0='''更新日志：（注意：彩蛋内容的更新不会在此体现）
v0.0.0
第一个版本
基本功能：查询用户昵称；查询视频名称；查询专栏名称；查询音频名称（仅第一项可用）
v0.1.0
基本完善了多数功能，支持查询用户信息
由于音频查询不能正常运行，暂时删除了此功能
v0.1.1
修复了选择功能时的bug
关于页面添加了提示
v0.2.0
修复了程序中存在的一些错误
视频、专栏、番剧支持直接输入数字
Func1和Func6合并
Func1中增加了彩蛋
v0.2.6
支持查询视频信息
已知Bug：
在查询某些番剧的视频号时，标题显示不完整（已解决）
v0.3.0
支持查询专栏信息
修复了Func3有时BV号显示错误的Bug
v0.3.1
新增查询弹幕功能
修复了视频简介出现\\n的情况
v0.3.2
简化代码
修复了输入番剧视频号标题显示不完整的Bug
v0.3.5
番剧查询分为两部分，可使用ss或md，暂不支持ep代码
v0.4.0
Func1增加了一些信息（多引用了一个API）
v0.4.4
解决了查询番剧时报错的Bug
增加了查询直播功能
已知Bug：
查询直播间100%会被拦截（返回错误码-412）（引用其他API后已解决v0.9.96）
v0.4.5
程序运行开始时检验插件是否安装到位，如果没有则出现提示
v0.5.0
修复了视频简介显示不正常的问题
v0.5.1
调整了更新日志的顺序，使最新更新置于最下方
v0.5.2
解决了命令行模式下无法看到插件检查文本的问题
v0.5.3
启动程序时显示当前日期和时间
v0.5.6
加入多语言功能，主界面和Func1添加英文
已知bug：
使用Func2必定出现AttributeError而无法使用，一直报错（未解决，已替换为其他功能v0.8.6）
v0.5.7
Func1修复英文歧义文本
Func2增加英文（然而并没有什么用）
v0.5.8
Func2和Func3将提示“不加av或BV按av号算”
Func3部分增加英文
v0.6.0
Func3完全增加英文
v0.6.2
Func4完全增加英文
Func3和Func4可显示网站，便于打开网址
v0.6.3
Func1增加用户等级
修复了Func1输入UID0后程序报错的bug
v0.6.5
插件没有安装到位时可尝试自动安装
增强兼容性
Func5增加英文
“关于此程序”界面完全增加英文
v0.6.8
更新日志增加英文（当时由于开发者自身水平而直接使用的机翻）
v0.7.0
Func1增加用户签名
修复了Func1查询某些UID时报错的Bug
暂时删除了Func2
Func6增加英文
v0.7.3
修复Func5和Func6查询某些番剧时报错的Bug
v0.7.5
Func8已完善，现在可以使用了
v0.7.6
Func7增加英文
v0.7.7
Func1；Func2；关于此程序增加繁体中文
已知Bug：未增加繁体中文的模式无法正常显示文字，将来语言完全增加后会修复，目前可以暂时使用其他语言
v0.7.9
Func3、Func4和Func8增加繁体中文
修复了用户签名出现\\n的情况
v0.8.0
Func5增加繁体中文
修复了更改语言时选择繁体中文后列表无限循环闪屏的问题
v0.8.2
Func6增加繁体中文
修复Func7请求被拦截时无限循环闪屏的问题
v0.8.3
Func1根据最近B站活动，“加了1天”文本现已增加其他语言
v0.8.4
查询用户信息不再显示大串字符
v0.8.5
由于程序准备图形化，多语言功能被暂时移除（v0.9.98 Pre5已回归）
较大程度的简化代码
已知Bug：
Func1一直出现请求被拦截而无法正常使用，而根据测试，发现其api貌似已经寄了，即使直接访问api也会提示操作频繁。未来版本可能会引用其他api以解决此问题（已解决于v0.9.91）
v0.8.6
新增查询昵称可用性（即昵称是否被占用或是否合法），作为Func2的新功能
v0.9.0
程序开始图形化，更加直观，但仍然存在诸多不足，可及时向我们反馈！
v0.9.1
程序基本完成图形化，并简化部分代码。但暂未对图形界面部分功能作出优化。
新增查询视频评论和搜索功能，但暂未开发完成
v0.9.2
程序进一步对GUI进行优化，删除了部分无用语句，并删除了关于和更新日志最后的“输入-1退出，-2返回，简便操作”
v0.9.3
程序对Func1-Func4进行了GUI优化，使得取消按键不再是个摆设（）
暂时移除了查询用户的彩蛋
v0.9.4
中间版本，开始开发GUI按钮界面，已开发Func1-Func5，并且删除了无用语句，大幅简化代码
关于和更新日志不再单独标注Func
v0.9.5
移除了Func7
大幅简化代码，缩小程序体积
Func8整合进单独的对话框，摆脱了命令窗口
v0.9.6
Func9基本开发完毕
Func7添加功能为BV转AV，方便Func9操作
已知Bug：Func9有时可能异常报错，可能与其中字符有关。后续我稍做研究并且尝试解决一下（大概已解决v0.9.8）
附加：开发者这个榆木脑袋，不知道Requests库可以直接把api源码转成字典大幅简化操作，后续程序可能会大改，并且这次大改对于源码处理的操作将会大幅简化
注：此版本为济南西城实验中学科技节特别版，严禁其他人盗用。此版本将写入防盗信息，若发现被盗可QQ联系我。
v0.9.7
评论查询功能开发完成，并且将部分功能的数据处理方式更换为新算法
v0.9.75
优化部分文案
v0.9.78
查询番剧的两个功能合并，简化操作，还在其中增加了一些信息，并且支持ep代码
v0.9.8
算法基本上全部更新
更新日志分到了一个单独文件中，名为“logabout.py”
增加了AV转BV功能
开始开发登录功能
v0.9.81
重大：登录功能开发完成，后续将能够开发更多有意思の功能
v0.9.85
增加了视频搜索功能，并且优化了登录功能的操作流程
优化了更新日志界面的展示方式，不再以信息弹窗的形式弹出，并且置入新的“log.py”中
v0.9.9
在1.0.0到来之前的最后版本！
增加了大量功能，并且开始着手开发，预期到1.0.0将全部开发完成并且测试通过
音频查询开发完成
v0.9.91
去除了所有功能的重复弹窗（这实际上是纯命令版本的遗留物）
查询用户信息成功引用了新的api并且重获生机（）
查询用户的彩蛋恢复，置入“UsersEgg.py”中
v0.9.94
查询视频下推荐视频功能开发完成（推荐每次都不一样，同视频结果不一样不必见怪）
视频查询中增加视频时长项
v0.9.96
查询直播间ID功能开发完成
v0.9.97
删除了按钮前的数字，不再以Func*命名各项功能（也是纯命令版本的遗留物）
v0.9.98
继续增加了大量功能并且开始开发
多语言功能将重新回归，并且把部分语言文本放入新的“foreign.py”中
从此版本开始将增加Pre*版本号
v0.9.98 Pre2
移除了查询小黑屋封禁公示的功能，原因是其文本中含有难以处理的html字符并且各种各样的
v0.9.98 Pre3
大部分功能的正常文本更改为文本框，方便复制。
v0.9.98 Pre4
增加了用户粉丝变化实时显示功能，新入站名人粉丝变化看得见！
微调了标题字体大小
正在开发的功能后添加了(D)标识
v0.9.98 Pre5
已开始在少量功能中测试英语、繁体中文、日语、德语、法语、越南语文本
禁用了未开发完成的功能
注：目前由于B站风控，大部分功能无法使用，甚至连登录功能也被ban了，后续版本可能有望修复（不一定，但确实在v0.9.98 Pre7解决了）。
v0.9.98 Pre6
开始在少量功能中测试泰语文本
更改语言界面第一行支持显示当前语言对应的文本
将更新日志中'Mode'修正为'Func'
v0.9.98 Pre7
将部分语言文本框中文本更改为HarmonyOS Sans系列字体（需求Pyglet插件），泰语、韩语、阿姆哈拉语、亚美尼亚语等特殊语言字体仍将沿用对应语言的Windows默认字体（例如韩语使用Malgun Gothic）
基本成功解决大部分功能请求被拦截的问题（不过代码还没修改好，大部分功能将在后续进行维护）
v0.9.98 Pre8
语言文本框中的字体可以更改。目前支持HarmonyOS Sans系列和Windows默认字体系列
v0.9.98 Pre9
新增短信验证码登录功能。
修改按钮中的英文文案
v0.9.98 Pre10
修改部分文案
移除了短信登录和账号密码登录，新增Cookies登录方式
更改了开发者的昵称（B站已同步更改）
新增了initialize.txt作为初始化文件。文件存在时进入程序将无需再设定语言。格式为：第一行“language=”后跟语言代号，第二行“font=”后跟字体代号。若格式不对则会报错，若文件不存在则仍然会显示语言选择界面
v0.9.98 Pre11
当pyglet插件缺失时仍能启动程序，但是无法更改文本框字体。
优化部分功能字符串处理方式，简化代码（支持Python 3.6及之后版本）
v0.9.98 Pre12
搜索视频结果中加入了视频发布时间和视频简介
推荐视频中增加了视频发布地区
优化更多的功能中字符串处理方式
v0.9.99
更改了界面按钮分布，空间分配更加合理
优化了搜索视频中简介的展示方式
程序正式改名为“氚氢B站工具箱”！
优化了更改语言时标题的更改方式
优化了部分功能的语言的处理方式
Pyglet若加载出错将会提示，然后程序可以正常运行，不会直接崩溃退出。
*新增了使用说明文件，可以帮助使用者对软件的使用流程更加明了。
v0.9.99 Pre1
修正部分文案
删除了Wbi.py
某些非必要组件缺失时将不会影响程序正常运行。
由于使用说明文件的加入，因此删除了部分功能的使用说明提示语之类的。
修正部分简体中文、繁体中文文本。
优化了其他语言入站必刷视频中的视频数量表达。
v0.9.99.2
修复了查询用户信息突然无法使用的bug。现在v0.9.99 Pre1查询时会直接报错，因为B站貌似在api中删除了一些信息，这也导致查询用户信息时无法再获取用户生日信息
Pre改为后一小数点后的版本
修正简体中文、繁体中文的按钮文本
更改了主题图
查询其他项目评论功能开发完成，现在包括查询专栏、音频、文字动态、图片动态（相簿）评论的功能
优化了评论查询中用户签名和评论内容的展示方式
优化了专栏查询输入cv号的逻辑，现在只支持输入纯数字，简化逻辑
在文本框中添加了滚动条，但是目前无法拖动，只能用鼠标滚轮滚动
v0.9.99.3
主程序框中部标题文字将随语言更改
进一步简化部分文本处理逻辑，大幅缩小程序体积
修正部分文本
开始开发搜索其他项目功能
按钮字体能够随语言变更
v0.9.99.4
继续简化代码
优化了查询评论的函数处理方式
UsersEgg.py成为非必需文件
点击退出按钮后出现的对话框不会再显示开发者QQ
新增登录用户操作，目前已添加查询风纪委员会资格，后续会添加更多功能
新增通过IP查询地理位置功能以及一系列小功能
requests模块未安装时会给出警告，不会直接崩溃
点击“退出程序”后，程序将会完全退出，不再会残留窗口
窗口中的滚动条现在可以拖动
为小会员系列文本添加了其他语言
支持查询程序文件和模块完整性
v0.9.99.5
更改了字体设定逻辑
'''
dl1='''Update Log:
v0.0.0
The first version
Basic functions: Inquire the nickname of a user; inquire the name of a video; inquire the name of a column; inquire the name of an audio (only the first function is accessible)
v0.1.0
Most of the functions have been basically improved, and enabled users to inquire the information of accounts.
Due to the fact that Audio inquiring cannot run properly, the function was temporarily removed.
v0.1.1
Fixed the bug of choosing functions
Added notice in the 'About the program' site
v0.2.0
Fixed some faults in the program
Enabled users to directly input numbers when inquiring videos, columns and programs
Combined Func1 with Func6
Added Easter Egg in Func1
v0.2.6
Enabled users to inquire the information of a video
Known Issues:
When inquiring the video numbers of some programmes, title could not be displayed entirely (fixed)
v0.3.0
Enabled users to inquire the information of a column
Fixed the bug that sometimes BVID was improperly showed in Func3
v0.3.1
Added the function of inquiring the danmaku of a video
Fixed the bug that '\\n' unexpectedly appeared in the introduction of a video
v0.3.2
Simplified the code
Fixed the bug that title could not be showed entirely when inputting a video number of a program
v0.3.5
Program inquiring was divided into 2 parts, which enabled users to use SSID or MDID. Nevertheless, EPID is not supported yet
v0.4.0
Adding some information in Func1 (one more API was cited)
v0.4.4
Fixed the bug that error information was returned when inquiring a programme
Added the function of inquiring live-streaming room
Known issues:
Request would be definitely banned when inquiring live-streaming room (returning the error code -412) (fixed after citing another API in v0.9.96)
v0.4.5
When the program is started, it will automatically check if the plug-in is installed properly. If not, a notice will be displayed
v0.5.0
Fixed the bug that video introduction could not be shown normally
v0.5.1
Adjusted the order of update log to put the latest update at the bottom
v0.5.2
Fixed the bug that plug-in checking text could not be seen in command line mode
v0.5.3
Date and time will be displayed when the program is start
v0.5.6
Added multi-language function. Besides, English was added in Homepage and Func1
Known issues:
AttributeError would absolutely occur when using Func2, which disabled the function (not fixed and it was replaced by another function in v0.8.6)
v0.5.7
Fixing ambigous English text in Func1
Adding English in Func2 (but it was useless)
v0.5.8
Func2 and Func3 would remind "Without AV or BV at the beginning of the ID, it will be treated as an AVID"
Partly added English in Func3
v0.6.0
Entirely added English in Func3
v0.6.2
Entirely added English in Func4
Link will be displayed in Func3 and Func4 to facilitate opening the links
v0.6.3
Added account level in Func1
Fixed the bug that the program would crash after inputting UID0 in Func1
v0.6.5
Added English in Func5
Entirely added English in "About this program" site
v0.6.8
Added English in the Update log (at that time, machine translation was directly used due to the developer\'s own skills)
v0.7.0
Added account signs in func1
Fixed the bug that error would occur when inquiring some certain UID
Temporarily removed Func2
Added English in Func6
v0.7.3
Fixed the bug that error would occur when inquiring certain programs in Func5 and Func6
v0.7.5
Func8 was entirely improved, which was able to use now
v0.7.6
Added English in Func7
v0.7.7
Added Traditional Chinese in Func1, Func2 and "About this program" site
Known Issues:
Text would not properly displayed in the functions where Traditional Chinese was not added. It would be fixed after the language is entirely added. As an alternative, you can temporarily use another language now
v0.7.9
Added Traditional Chinese in Func3, Func4, Func8
Fixed the bug that "\\n" unexpectedly appeared in the sign of an account
v0.8.0
Added Traditional Chinese in Func5
Fixed the bug that the window would infinitely flash after choosing Traditional Chinese when changing language
v0.8.2
Added Traditional Chinese in Func6
Fixed the bug that the window would infinitely flash when the request was banned in Func7
v0.8.3
According to recent activities in Bilibili, we added multi-language for "Added one day" text
v0.8.4
Substantial symbols would not be displayed when inquiring the information of an account
v0.8.5
Due to the coming graphicalize of our program, the multi-language function was temporarily deleted (has come again in v0.9.98 Pre6)
Simplified the code to a large extent
Known Issues:
Request would definitely be banned in Func1. However, according to our recent inquiry, its API has expired already. Another API will be cited in the future to fix this issue (fixed in v0.9.91)
v0.8.6
Added the function as Func2 of checking if a nickname could be used (Checking if a nickname has been occupied or is legal)
v0.9.0
Graphicalize of the program has started, which will make the program more visual. However, many bugs may be contained. You can report them to us if you find them!
v0.9.1
Graphicalize has nearly been completed, as well as simplifying some code. However, we have not improved some functions of graphicalized interface.
Added the fuction of inquiring comments of a video and searching videos, but they are unfinished now.
v0.9.2
Better optimized GUI as well as deleted some useless code. Deleted "Input -1 to exit or -2 to return" in "About this program" and "Update Lod" sites in order to simplify the operation
v0.9.3
Optimized Func1-Func4, which gave "Cancel" button a practical use
Temporarily removed Easter Eggs
v0.9.4
Middle version. Started developing the button interface, and we have finished Func1-Func5 till now. Deleted useless code and simplified the code to a great extent
Stop marking Func in "About this program" and "Update log"
v0.9.5
Removed Func7
Greatly simplified the code and reduced the size of the program
Func8 was combined with a individual dialog box, enabled which to get rid of the command line
v0.9.6
Basically developed Func9
Added Func7 as Converting BVID to AVID, which could simplify the operation in Func9
Known Issues:
Errors may occur when using Func9, which may be caused by some symbols in it. We will make attempts to solve it.(May be fixed in v0.9.8)
Additional: I was so foolish that we did not realize that Requests plug-in can directly convert api source code to dictionary to simplify the operation. This great discovery may cause an enormous change of the program, which will largely simplify the operation of code processing
Notice: This version is specifically designed for the Technology Festival of Jinan Xicheng Experimental High School, which is strictly prohibited to be misappropriated. Misappropriation-preventing information will be written into the program in this version. If you find unauthorized misappropriation, connect me through QQ as soon as possible.
v0.9.7
Comment inquiring was developed successfully. Updated some code processing methods.
v0.9.75
Optimized some text
v0.9.78
Combining two functions of programme inquiring, and supported EPID. Added some information in it.
v0.9.8
Basically improved all the algorithms
Update log was divided to an individual file named "logabout.py"
Added the function of converting AVID to BVID
Start developing logging function
v0.9.81
Major: Logging was successfully developed, enabling us to develop more interesting fuctions in the future
v0.9.85
Added the function of searching videos and optimized the process of logging
v0.9.9
The final version before v1.0.0 comes!
Added tremendous functions which was about to be developed. It is estimated that these functions will be entirely developed and pass the test in v1.0.0
Successfully developed audio inquiring
v0.9.91
Removed repeated windows in all functions(which was the leftover of pure-commandline versions)
Cited a new API in the function of Inquiring user information, enabling which to recover
Recovered the Easter Egg of Inquiring users, whice was put in "UsersEgg.py"
v0.9.94
Successfully developed the function of Getting recommendation list of a video (which will be different every time, so don't be confused when you discover so)
Added duration in video inquiring
v0.9.96
Successfully developed the function of inquiring live-streaming room ID
v0.9.97
Deleted the number at the beginning of the button and stopped naming the functions with Func*(which is alse the leftover of pure-commandline versions)
v0.9.98
Continue adding tremendous functions and proceed to develope
Multi-language will return and parts of language text is put in new "foreign.py"
Pre* version number will be added from here on
v0.9.98 Pre2
The html symbol in inquiring the account-banning announcement of Little dark house was too bothering to deal with. Hence, we removed the function.
v0.9.98 Pre3
Normal text in most functions was shifted into text box, which enabled users to copy the text
v0.9.98 Pre4
Added the function of Seeing the real-time fan amount of an account, enabling users to see the change of the new-come celebrities' fans!
Trimmered the font size of the title
Added the notice in the text of developing functions
v0.9.98 Pre5
Started testing English, Traditional Chinese, Japanese, German, French, Vietnamese text in a small amount of functions
Banned undeveloped functions
Notice: Due to Bilibili Risk-controlling system, most functions has been not available including logging. Future versions may contain the fixes(I'm not sure, but in v0.9.98 Pre7, it has successfully been fixed).
v0.9.98 Pre6
Started testing Thai in a small amount of functions
Changed the first line of language-changing site, enabling which to display text of corresponding language
Corrected "Mode" into "Func" in the Update log
v0.9.98 Pre7
Transformed the fonts of the text in some languages into "HarmonyOS Sans" Series (Pyglet is required), but for some certain language such as Thai, Korean, Amharic, Armenian, they will still use the corresponding Windows default fonts (e.g. Korean uses "Malgun Gothic")
Basically fixed the bug successfully that requests will be banned in most functions
v0.9.98 Pre8
Text fonts can be changed now. HarmonyOS Sans series and Windows default font series are supported now.
v0.9.98 Pre9
Added SMS verification code logging method
Changed English text in the buttons
v0.9.98 Pre10
Changed some text
Removed SMS login and account password login, added Cookies login method
Changed developer's nickname (Bilibili has synchronized the change)
Added initialize.txt as the initialization file. When the file exists, entering the program will no longer require setting the language. The format is: the first line "language=" followed by the language code, and the second line "font=" followed by the font code. If the format is incorrect, an error will be reported. If the file does not exist, the language selection interface will still be displayed
v0.9.98 Pre11
When the pyglet plugin is missing, the program can still be launched, but the text box font cannot be changed.
Optimized string processing for some features and simplified code (supports Python 3.6 and later versions)
v0.9.98 Pre12
The search video results include the video release time and video introduction
Added video publishing region in the recommended video
Optimized string processing in more features
v0.9.99
Changed the distribution of interface buttons, making space allocation more reasonable
Optimized the presentation of introductions in search videos
The program has been officially renamed as "TH Bilibili Toolbox"!
Optimized the way titles are changed when changing languages
Optimized the language processing of some functions
If Pyglet loads incorrectly, it will prompt and the program can run normally without crashing and exiting directly.
*Added a manual file to help users understand the software usage process more clearly.
v0.9.99 Pre1
Corrected some text
Deleted Wbi.py
When certain non essential components are missing, it will not affect the normal operation of the program.
Due to the addition of the manual file, some functions such as user manual prompts have been removed.
Revised some Simplified Chinese and Traditional Chinese texts.
Optimized the expression of video quantity in must see videos for other languages.
v0.9.99.2
Fixed a bug where querying user information suddenly became unusable. Now when querying v0.9.99 Pre1, an error message will be directly reported because Bilibili seems to have deleted some information in the API.
Due to API changes on Bilibili, it is no longer possible to retrieve user birthday information when querying user information
Changed Pre to the version after the last decimal point
Corrected button text for Simplified Chinese and Traditional Chinese
'''
dl2='''更新日誌：（注意：彩蛋內容的更新不會在此體現）
v0.0.0
第一個版本
基本功能：查詢用戶暱稱;查詢視頻名稱;查詢專欄名稱;查詢音訊名稱（僅第一項可用）
v0.1.0
基本完善了多數功能，支持查詢用戶資訊
由於音訊查詢不能正常運行，暫時刪除了此功能
v0.1.1
修復了選擇功能時的bug
關於頁面添加了提示
v0.2.0
修復了程式中存在的一些錯誤
視頻、專欄、番劇支援直接輸入數位
Func1和Func6合併
Func1中增加了彩蛋
v0.2.6
支援查詢視頻資訊
已知Bug：
在查詢某些番劇的視頻號時，標題顯示不完整（已解決）
v0.3.0
支援查詢專欄資訊
修復了Func3有時BV號顯示錯誤的Bug
v0.3.1
新增查詢彈幕功能
修復了視頻簡介出現\\n的情況
v0.3.2
簡化代碼
修復了輸入番劇視頻號標題顯示不完整的Bug
v0.3.5
番劇查詢分為兩部分，可使用ss或md，暫不支援ep代碼
v0.4.0
Func1增加了一些資訊（多引用了一個API）
v0.4.4
解決了查詢番劇時報錯的Bug
增加了查詢直播功能
已知Bug：
查詢直播間100%會被攔截（返回錯誤碼-412）（引用其他API后已解決v0.9.96）
v0.4.5
程式運行開始時檢驗外掛程式是否安裝到位，如果沒有則出現提示
v0.5.0
修復了視頻簡介顯示不正常的問題
v0.5.1
調整了更新日誌的順序，使最新更新置於最下方
v0.5.2
解決了命令行模式下無法看到外掛程式檢查文本的問題
v0.5.3
啟動程式時顯示當前日期和時間
v0.5.6
加入多語言功能，主介面和Func1添加英文
已知bug：
使用Func2必定出現AttributeError而無法使用，一直報錯（未解決，已替換為其他功能v0.8.6）
v0.5.7
Func1修復英文歧義文本
Func2增加英文（然而並沒有什麼用）
v0.5.8
Func2和Func3將提示“不加av或BV按av號算”
Func3部分增加英文
v0.6.0
Func3完全增加英文
v0.6.2
Func4完全增加英文
Func3和Func4可顯示網站，便於打開網址
v0.6.3
Func1增加用戶等級
修復了Func1輸入UID0后程式報錯的bug
v0.6.5
外掛程式沒有安裝到位時可嘗試自動安裝
增強相容性
Func5增加英文
關於此程式“介面完全增加英文
v0.6.8
更新紀錄增加英文（當時由於開發者自身水準而直接使用的機翻）
v0.7.0
Func1增加用戶簽名
修復了Func1查詢某些UID時報錯的Bug
暫時刪除了Func2
Func6增加英文
v0.7.3
修復Func5和Func6查詢某些番劇時報錯的Bug
v0.7.5
Func8已完善，現在可以使用了
v0.7.6
Func7增加英文
v0.7.7
Func1;Func2;關於此程式增加繁體中文
已知Bug：未增加繁體中文的模式無法正常顯示文字，將來語言完全增加後會修復，目前可以暫時使用其他語言
v0.7.9
Func3、Func4和Func8增加繁體中文
修復了使用者簽名出現\\n的情況
v0.8.0
Func5增加繁體中文
修復了更改語言時選擇繁體中文后清單無限循環閃屏的問題
v0.8.2
Func6增加繁體中文
修復Func7請求被攔截時無限循環閃屏的問題
v0.8.3
Func1根據最近B站活動，“加了1天”文本現已增加其他語言
v0.8.4
查詢使用者資訊不再顯示大串字元
v0.8.5
由於程式準備圖形化，多語言功能被暫時移除（v0.9.98 Pre5已回歸）
較大程度的簡化代碼
已知Bug：
Func1一直出現請求被攔截而無法正常使用，而根據測試，發現其api貌似已經寄了，即使直接訪問api也會提示操作頻繁。 未來版本可能會引用其他api以解決此問題（已解決於v0.9.91）
v0.8.6
新增查詢暱稱可用性（即昵稱是否被佔用或是否合法），作為Func2的新功能
v0.9.0
程序開始圖形化，更加直觀，但仍然存在諸多不足，可及時向我們反饋！
v0.9.1
程式基本完成圖形化，並簡化部分代碼。 但暫未對圖形介面部分功能作出優化。
新增查詢視頻評論和搜索功能，但暫未開發完成
v0.9.2
程序進一步對GUI進行優化，刪除了部分無用語句，並刪除了關於和更新日誌最後的“輸入-1退出，-2返回，簡便操作”
v0.9.3
程式對Func1-Func4進行了GUI優化，使得取消按鍵不再是個擺設（）
暫時移除了查詢使用者的彩蛋
v0.9.4
中間版本，開始開發GUI按鈕介面，已開發Func1-Func5，並且刪除了無用語句，大幅簡化代碼
關於和更新日誌不再單獨標註Func
v0.9.5
拿掉了Func7
大幅簡化代碼，縮小程式體積
Func8整合進單獨的對話框，擺脫了命令視窗
v0.9.6
Func9基本開發完畢
Func7添加功能為BV轉AV，方便Func9操作
已知Bug：Func9有時可能異常報錯，可能與其中字元有關。 後續我稍做研究並且嘗試解決一下（大概已解決v0.9.8）
附加：開發者這個榆木腦袋，不知道Requests庫可以直接把api源碼轉成字典大幅簡化操作，後續程式可能會大改，並且這次大改對於源碼處理的操作將會大幅簡化
注：此版本為濟南西城實驗中學科技節特別版，嚴禁其他人盜用。 此版本將寫入防盜資訊，若發現被盜可QQ聯繫我。
v0.9.7
評論查詢功能開發完成，並且將部分功能的數據處理方式更換為新演算法
v0.9.75
優化部分文案
v0.9.78
查詢番劇的兩個功能合併，簡化操作，還在其中增加了一些資訊，並且支援ep代碼
v0.9.8
演算法基本上全部更新
更新日誌分到了一個單獨檔中，名為“logabout.py”
增加了AV轉BV功能
開始開發登錄功能
v0.9.81
重大：登錄功能開發完成，後續將能夠開發更多有意思の功能
v0.9.85
增加了視頻搜索功能，並且優化了登錄功能的操作流程
優化了更新日誌介面的展示方式，不再以資訊彈窗的形式彈出，並且置入新的“log.py”中
v0.9.9
在1.0.0到來之前的最後版本！
增加了大量功能，並且開始著手開發，預期到1.0.0將全部開發完成並且測試通過
音訊查詢開發完成
v0.9.91
去除了所有功能的重複彈窗（這實際上是純命令版本的遺留物）
查詢使用者資訊成功引用了新的api並且重獲生機（）
查詢使用者的彩蛋恢復，置入“UsersEgg.py”中
v0.9.94
查詢視頻下推薦視頻功能開發完成（推薦每次都不一樣，同視頻結果不一樣不必見怪）
視頻查詢中增加視頻時長項
v0.9.96
查詢直播間ID功能開發完成
v0.9.97
刪除按鈕前的數位，不再以Func*命名各項功能（也是純命令版本的遺留物）
v0.9.98
繼續增加了大量功能並且開始開發
多語言功能將重新回歸，並且把部分語言文本放入新的“foreign.py”中
從此版本開始將增加Pre*版本號
v0.9.98 Pre2
移除了查詢小黑屋封禁公示的功能，原因是其文本中含有難以處理的html字元並且各種各樣的
v0.9.98 Pre3
大部分功能的正常文本更改為文本框，方便複製。
v0.9.98 Pre4
增加了用戶粉絲變化實時顯示功能，新入站名人粉絲變化看得見！
微調了標題字體大小
正在開發的功能后添加了（D）標識
v0.9.98 Pre5
已開始在少量功能中測試英語、繁體中文、日語、德語、法語、越南語文本
禁用了未開發完成的功能
注：目前由於B站風控，大部分功能無法使用，甚至連登錄功能也被ban了，後續版本可能有望修復（不一定，但確實在v0.9.98 Pre7解決了）。
v0.9.98 Pre6
開始在少量功能中測試泰語文本
更改語言介面第一行支持顯示當前語言對應的文字
將更新日誌中'Mode'修正為'Func'
v0.9.98 Pre7
將部分語言文本框中文本更改為HarmonyOS Sans系列字體（需求Pyglet外掛程式），泰語、韓語、阿姆哈拉語、亞美尼亞語等特殊語言字體仍將沿用對應語言的Windows默認字體（例如韓語使用Malgun Gothic）
基本成功解決大部分功能請求被攔截的問題
v0.9.98 Pre8
語言文字方塊中的字體可以更改。 現時支持HarmonyOS Sans系列和Windows預設字體系列
v0.9.98 Pre9
新增簡訊驗證碼登入功能。
修改按鈕中的英文文案
v0.9.98 Pre10
修改部分文案
移除了簡訊登入和帳號密碼登入，新增Cookies登入管道
更改了開發者的昵稱（B站已同步更改）
新增了initialize.txt作為初始化檔案。 檔案存在時進入程式將無需再設定語言。 格式為：第一行“language=”後跟語言代號，第二行“font=”後跟字體代號。 若格式不對則會報錯，若檔案不存在則仍然會顯示語言選擇介面
v0.9.98 Pre11
當pyglet挿件缺失時仍能啟動程式，但是無法更改文字方塊字體。
優化部分功能字串處理管道，簡化程式碼（支持Python 3.6及之後版本）
v0.9.98 Pre12
蒐索視頻結果中加入了視頻發佈時間和視頻簡介
推薦視頻中新增了視頻發佈地區
優化更多的功能中字串處理管道
v0.9.99
更改了介面按鈕分佈，空間分配更加合理
優化了蒐索視頻中簡介的展示管道
程式正式改名為“氚氫B站工具箱”！
優化了更改語言時標題的更改管道
優化了部分功能的語言的處理管道
Pyglet若加載出錯將會提示，然後程式可以正常運行，不會直接崩潰退出。
*新增了使用說明檔案，可以幫助使用者對軟件的使用流程更加明了。
v0.9.99 Pre1
修正部分文案
删除了Wbi.py
某些非必要組件缺失時將不會影響程式正常運行。
由於使用說明檔案的加入，囙此删除了部分功能的使用說明提示語之類的。
修正部分簡體中文、繁體中文文字。
優化了其他語言入站必刷視頻中的視頻數量表達。
v0.9.99.2
修復了査詢用戶資訊突然無法使用的bug。 現在v0.9.99 Pre1査詢時會直接報錯，因為B站貌似在api中删除了一些資訊。
由於B站api更改，導致査詢用戶資訊時無法再獲取用戶生日資訊
Pre改為後一小數點後的版本
修正簡體中文、繁體中文的按鈕文字
'''
dl3='''更新ログ:
v0.0.0
最初のバージョン
基本機能:ユーザーのニックネームを問い合わせます。ビデオの名前を問い合わせます。列の名前を照会します。オーディオの名前を問い合わせる (最初の関数のみアクセス可能)
v0.1.0
ほとんどの機能が基本的に改善され、ユーザーがアカウントの情報を照会できるようになりました。
音声照会が正常に実行できないため、この機能は一時的に削除されました。
v0.1.1
関数選択の不具合を修正
「プログラムについて」サイトに注意書きを追加
v0.2.0
プログラムのいくつかの障害を修正しました
動画やコラム、番組に問い合わせる際に数字を直接入力できるようにしました
Func1 と Func6 の組み合わせ
func1にイースターエッグを追加
v0.2.6
ユーザーが動画の情報を照会できるようにしました
既知の問題:
一部の番組の動画番号を照会すると、タイトルが完全に表示されない(修正済み)
v0.3.0
ユーザーが列の情報を照会できるようにしました
Func3でBVIDが正しく表示されないことがあるバグを修正しました
v0.3.1の
動画の弾幕を問い合わせる機能を追加
動画のイントロで「\\n」が予期せず表示される不具合を修正
v0.3.2
コードを簡略化
番組の動画番号入力時にタイトルが完全に表示されない不具合を修正
v0.3.5
プログラム照会は2つの部分に分かれており、ユーザーはSSIDまたはMDIDを使用できるようになりました。ただし、EPIDはまだサポートされていません
v0.4.0の
Func1にいくつかの情報を追加する(もう1つのAPIが引用されています)
v0.4.4
プログラムを問い合わせるとエラー情報が返ってくる不具合を修正しました
ライブ配信ルームへの問い合わせ機能を追加
既知の問題:
ライブストリーミングルームに問い合わせると、リクエストは間違いなく禁止されます(エラーコード-412を返します)(v0.9.96で別のAPIを引用した後に修正されました)
v0.4.5の
プログラムを起動すると、プラグインが正しくインストールされているかどうかが自動的にチェックされます。そうでない場合は、通知が表示されます
v0.5.0
動画紹介が正常に表示できない不具合を修正
v0.5.1の
更新ログの順序を調整して、最新の更新を一番下に配置しました
v0.5.2
コマンドラインモードでプラグインチェックのテキストが表示されないバグを修正しました
v0.5.3
プログラム開始時に日付と時刻が表示されます
v0.5.6
多言語機能を追加しました。また、ホームページとFunc1に英語を追加しました
既知の問題:
Func2を使用するとAttributeErrorが絶対に発生し、関数が無効になります(修正されておらず、v0.8.6で別の関数に置き換えられました)
v0.5.7
Func1 の曖昧な英語テキストの修正
Func2に英語を追加する(しかし、それは役に立たなかった)
v0.5.8
Func2 と Func3 は、「ID の先頭に AV または BV がないと、AVID として扱われます」と通知します。
Func3に英語を一部追加
v0.6.0
Func3に英語を全面的に追加
v0.6.2
Func4に英語を全面的に追加
リンクを開くのを容易にするために、リンクはFunc3とFunc4に表示されます
v0.6.3
Func1にアカウントレベルを追加
Func1にUID0を入力するとプログラムがクラッシュするバグを修正
v0.6.5
Func5に英語を追加
「このプログラムについて」のサイトに英語を全面追加
v0.6.8の
アップデートログに英語を追加(当時は開発者自身のスキルで機械翻訳が直接使用されていた)
v0.7.0
func1 にアカウント記号を追加
特定のUIDを問い合わせるとエラーが発生するバグを修正
Func2 を一時的に削除しました
Func6に英語を追加
v0.7.3
Func5 と Func6 で特定のプログラムに問い合わせるとエラーが発生するバグを修正
v0.7.5
Func8は完全に改善され、
v0.7.6
Func7に英語を追加
v0.7.7
Func1、Func2、および「このプログラムについて」サイトに繁体字中国語を追加
既知の問題:
繁体字中国語が追加されていない関数でテキストが正しく表示されない。言語が完全に追加された後に修正されます。別の方法として、一時的に別の言語を使用できます
v0.7.9
func3、func4、func8に繁体字中国語を追加
アカウントの符号に「\\n」が予期せず表示されるバグを修正しました
v0.8.0
Func5に繁体字中国語を追加
言語変更時に繁体字中国語を選択した後にウィンドウが無限に点滅するバグを修正しました
v0.8.2
Func6に繁体字中国語を追加
Func7でリクエストを禁止するとウィンドウが無限に点滅するバグを修正しました
v0.8.3
Bilibiliの最近の活動によると、「1日追加」のテキストに多言語を追加しました
v0.8.4
アカウントの情報を検索するときに実質的な記号が表示されません
v0.8.5
プログラムのグラフィック化に伴い、多言語機能は一時的に削除されました(v0.9.98 Pre6で再び登場しました)
コードを大幅に簡素化
既知の問題:
リクエストは間違いなくFunc1で禁止されます。しかし、最近の調査によると、そのAPIはすでに期限切れになっています。今後、この問題を修正するために別のAPIが引用される予定です(v0.9.91で修正済み)
v0.8.6
ニックネームが使えるかどうかをチェックする機能をFunc2として追加(ニックネームが占有されているか、正当なものかをチェックする)
v0.9.0
プログラムのグラフィカル化が開始され、プログラムがより視覚的になります。ただし、多くのバグが含まれている可能性がありますので、見つけた場合は報告してください。
v0.9.1
Graphicalizeはほぼ完成し、いくつかのコードが簡素化されました。ただし、グラフィカル化されたインターフェイスの一部機能は改善されていません。
動画のコメントを問い合わせたり、動画を検索したりする機能を追加しましたが、現在は未完成です。
v0.9.2
GUIを最適化し、不要なコードを削除しました。操作を簡略化するため、「このプログラムについて」および「LODの更新」サイトの「-1を入力して終了するか、-2を入力して戻る」を削除しました
v0.9.3
Func1-Func4を最適化し、「キャンセル」ボタンを実用化しました
イースターエッグを一時的に削除しました
v0.9.4
ミドルバージョン。ボタンインターフェースの開発に着手し、現在までにFunc1-Func5を完成させています。無駄なコードを削除し、コードを大幅に簡素化しました
「このプログラムについて」と「更新ログ」でFuncにマークを付けるのをやめます
v0.9.5
Func7 を削除しました
コードを大幅に簡素化し、プログラムのサイズを縮小しました
Func8 は個別のダイアログボックスと組み合わされ、コマンドラインを削除できるようになりました
v0.9.6
基本的にはFunc9を開発
Func9 での操作を簡略化する BVID から AVID への変換として Func7 を追加しました。
既知の問題:
Func9 を使用するとエラーが発生することがありますが、これは Func9 内のいくつかのシンボルが原因である可能性があります。私たちはそれを解決しようと試みます。(v0.9.8で修正される可能性があります)
追加:私はとても愚かだったので、RequestsプラグインがAPIソースコードを辞書に直接変換して操作を簡素化できることに気づかなかったのです。この偉大な発見は、プログラムに大きな変化をもたらす可能性があり、コード処理の操作が大幅に簡素化されます
注意:このバージョンは、誤用が固く禁じられている済南西城実験高校のテクノロジーフェスティバル用に特別に設計されています。このバージョンでは、不正流用防止情報がプログラムに書き込まれます。不正流用を見つけた場合は、できるだけ早くQQを通じて私を接続してください。
v0.9.7
コメントの問い合わせは正常に開発されました。一部のコード処理メソッドを更新しました。
v0.9.75
一部のテキストを最適化しました
v0.9.78
プログラム照会の2つの機能を組み合わせて、EPIDをサポートします。その中にいくつかの情報を追加しました。
v0.9.8
基本的にすべてのアルゴリズムを改善しました
更新ログは「logabout.py」という名前の個別のファイルに分割されました
AVIDをBVIDに変換する機能を追加
ロギング機能の開発に着手
v0.9.81
専攻:ロギングの開発に成功し、今後さらに興味深い機能を開発することができました
v0.9.85
動画検索機能を追加し、ロギング処理を最適化しました
v0.9.9
v1.0.0になる前の最終バージョンが来ます!
開発を目前に控えた凄まじい機能を追加。これらの機能は完全に開発され、v1.0.0のテストに合格すると推定されます
音声照会の開発に成功
v0.9.91
すべての関数で繰り返されるウィンドウを削除しました(これは純粋なコマンドラインバージョンの残り物でした)
ユーザー情報の照会機能で新しいAPIを引用し、回復を可能にします
探究者のイースターエッグを回収し、ホイスが「UsersEgg.py」に入れられた
v0.9.94
ビデオのレコメンデーションリストを取得する機能の開発に成功しました(毎回異なるので、発見しても混乱しないでください)
動画の問い合わせに時間を追加
v0.9.96
ライブストリーミングルームIDの照会機能の開発に成功
v0.9.97
ボタンの先頭の番号を削除し、関数に Func* という名前を付けるのをやめました (これは純粋なコマンドライン バージョンの残り物です)
v0.9.98
途方もない機能を追加し続け、開発を進める
多言語が戻り、言語テキストの一部が新しい「foreign.py」に配置されます
Pre* バージョン番号は今後追加されます
v0.9.98 プレ2
リトルダークハウスのアカウント禁止の発表を問い合わせる際のhtml記号は、対処するのが面倒すぎました。そのため、この関数を削除しました。
v0.9.98 Pre3の
ほとんどの機能で通常のテキストがテキストボックスにシフトされ、ユーザーがテキストをコピーできるようになりました
v0.9.98 Pre4の
アカウントのファン数をリアルタイムで確認できる機能を追加し、新人セレブのファンの推移を確認できるようになりました!
タイトルのフォントサイズをトリミングしました
開発中の機能本文に注意書きを追加
v0.9.98 Pre5
英語、繁体字中国語、日本語、ドイツ語、フランス語、ベトナム語のテキストを少量の機能でテスト開始
禁止されている未開発の機能
注意:Bilibiliリスク管理システムにより、ロギングを含むほとんどの機能が利用できません。将来のバージョンには修正が含まれている可能性があります(よくわかりませんが、v0.9.98 Pre7では正常に修正されました)。
v0.9.98 Pre6
タイ語のテストを一部機能で開始
言語変更サイトの1行目を変更し、対応する言語のテキストを表示できるようにしました
アップデートログの「Mode」を「Func」に修正
v0.9.98 Pre7
一部の言語のテキストのフォントを「HarmonyOS Sans」シリーズに変換しました(Pygletが必要です)が、タイ語、韓国語、アムハラ語、アルメニア語などの特定の言語では、対応するWindowsのデフォルトフォントが引き続き使用されます(たとえば、韓国語は「Malgun Gothic」を使用します)
基本的に、ほとんどの機能でリクエストが禁止されるバグを正常に修正しました
'''
dl4='''Update-Protokoll:
v0.0.0
Die erste Version
Grundfunktionen: Abfrage des Nicknames eines Benutzers; Erkundigen Sie sich nach dem Namen eines Videos; Erkundigen Sie sich nach dem Namen einer Spalte. Abfrage des Namens eines Audios (nur die erste Funktion ist zugänglich)
v0.1.0
Die meisten Funktionen wurden grundlegend verbessert und ermöglichen es den Benutzern, die Informationen von Konten abzufragen.
Aufgrund der Tatsache, dass die Audioabfrage nicht ordnungsgemäß ausgeführt werden kann, wurde die Funktion vorübergehend entfernt.
v0.1.1
Der Fehler bei der Auswahl von Funktionen wurde behoben
Hinweis auf der Website "Über das Programm" hinzugefügt
v0.2.0
Einige Fehler im Programm behoben
Benutzer können bei der Abfrage von Videos, Kolumnen und Programmen direkt Zahlen eingeben
Kombiniertes Func1 mit Func6
Easter Egg in Func1 hinzugefügt
v0.2.6
Ermöglichte es Benutzern, die Informationen eines Videos abzufragen
Bekannte Probleme:
Bei der Abfrage der Videonummern einiger Sendungen konnte der Titel nicht vollständig angezeigt werden (behoben)
v0.3.0
Benutzer können die Informationen einer Spalte abfragen
Es wurde der Fehler behoben, dass BVID manchmal in Func3 falsch angezeigt wurde
v0.3.1
Es wurde die Funktion hinzugefügt, das Danmaku eines Videos abzufragen
Es wurde der Fehler behoben, dass 'n' unerwartet in der Einleitung eines Videos auftauchte
v0.3.2
Vereinfachter Code
Es wurde der Fehler behoben, dass der Titel bei der Eingabe einer Videonummer eines Programms nicht vollständig angezeigt werden konnte
v0.3.5
Die Programmabfrage war in 2 Teile unterteilt, die es den Benutzern ermöglichten, SSID oder MDID zu verwenden. Trotzdem wird EPID noch nicht unterstützt
v0.4.0
Hinzufügen einiger Informationen in Func1 (eine weitere API wurde zitiert)
v0.4.4
Es wurde der Fehler behoben, dass bei der Abfrage eines Programms Fehlerinformationen zurückgegeben wurden
Die Funktion der Abfrage des Live-Streaming-Raums wurde hinzugefügt
Bekannte Probleme:
Anfrage würde definitiv verboten werden, wenn ein Live-Streaming-Raum angefragt wird (Rückgabe des Fehlercodes -412) (behoben nach dem Zitieren einer anderen API in v0.9.96)
v0.4.5
Wenn das Programm gestartet wird, prüft es automatisch, ob das Plug-in richtig installiert ist. Ist dies nicht der Fall, wird ein Hinweis angezeigt
v0.5.0
Es wurde der Fehler behoben, dass die Videoeinführung nicht normal angezeigt werden konnte
v0.5.1
Die Reihenfolge des Update-Protokolls wurde angepasst, um das neueste Update am Ende zu platzieren
v0.5.2
Es wurde der Fehler behoben, dass der Plug-in-Prüftext im Kommandozeilenmodus nicht angezeigt werden konnte
v0.5.3
Datum und Uhrzeit werden angezeigt, wenn das Programm gestartet wird
v0.5.6
Mehrsprachige Funktion hinzugefügt. Außerdem wurde Englisch in Homepage und Func1 hinzugefügt
Bekannte Probleme:
AttributeError trat absolut auf, wenn Func2 verwendet wurde, wodurch die Funktion deaktiviert wurde (nicht behoben und in v0.8.6 durch eine andere Funktion ersetzt wurde)
v0.5.7
Korrektur von mehrdeutigem englischem Text in Func1
Hinzufügen von Englisch in Func2 (aber es war nutzlos)
v0.5.8
Func2 und Func3 würden daran erinnern: "Ohne AV oder BV am Anfang der ID wird es als AVID behandelt"
Teilweise Englisch in Func3 hinzugefügt
v0.6.0
Vollständig hinzugefügtes Englisch in Func3
v0.6.2
Vollständig hinzugefügtes Englisch in Func4
Der Link wird in Func3 und Func4 angezeigt, um das Öffnen der Links zu erleichtern
v0.6.3
Kontoebene in Func1 hinzugefügt
Es wurde der Fehler behoben, dass das Programm nach der Eingabe von UID0 in Func1 abstürzte
v0.6.5
Englisch in Func5 hinzugefügt
Vollständig hinzugefügtes Englisch auf der Website "Über dieses Programm"
v0.6.8
Englisch im Update-Protokoll hinzugefügt (zu dieser Zeit wurde die maschinelle Übersetzung aufgrund der eigenen Fähigkeiten des Entwicklers direkt verwendet)
v0.7.0
Kontozeichen in func1 hinzugefügt
Es wurde ein Fehler behoben, der auftrat, wenn eine bestimmte UID abgefragt wurde.
Func2 vorübergehend entfernt
Englisch in Func6 hinzugefügt
v0.7.3
Es wurde ein Fehler behoben, der auftrat, wenn bestimmte Programme in Func5 und Func6 abgefragt wurden.
v0.7.5
Func8 wurde komplett verbessert, was nun in der Lage war,
v0.7.6
Englisch in Func7 hinzugefügt
v0.7.7
Traditionelles Chinesisch in Func1, Func2 und auf der Seite "Über dieses Programm" hinzugefügt
Bekannte Probleme:
Der Text wurde in den Funktionen, in denen traditionelles Chinesisch nicht hinzugefügt wurde, nicht ordnungsgemäß angezeigt. Es würde behoben werden, nachdem die Sprache vollständig hinzugefügt wurde. Alternativ können Sie jetzt vorübergehend eine andere Sprache verwenden
v0.7.9
Traditionelles Chinesisch in Func3, Func4, Func8 hinzugefügt
Es wurde ein Fehler behoben, durch den "n" unerwartet im Zeichen eines Kontos auftauchte.
v0.8.0
Traditionelles Chinesisch in Func5 hinzugefügt
Es wurde ein Fehler behoben, der dazu führte, dass das Fenster nach der Auswahl von traditionellem Chinesisch beim Sprachwechsel unendlich blinkte.
v0.8.2
Traditionelles Chinesisch in Func6 hinzugefügt
Es wurde der Fehler behoben, dass das Fenster unendlich blinkte, wenn die Anfrage in Func7 gesperrt wurde
v0.8.3
Entsprechend den jüngsten Aktivitäten in Bilibili haben wir den Text "An einem Tag hinzugefügt" mehrsprachig hinzugefügt
v0.8.4
Wesentliche Symbole würden nicht angezeigt, wenn die Informationen eines Kontos abgefragt würden
v0.8.5
Aufgrund der bevorstehenden Graphikalisierung unseres Programms wurde die Mehrsprachigkeit vorübergehend gelöscht (ist in v0.9.98 Pre6 wieder da)
Den Code weitgehend vereinfacht
Bekannte Probleme:
Die Anfrage wäre in Func1 definitiv verboten. Laut unserer jüngsten Anfrage ist die API jedoch bereits abgelaufen. Eine andere API wird in Zukunft zitiert, um dieses Problem zu beheben (behoben in v0.9.91)
v0.8.6
Die Funktion als Func2 wurde hinzugefügt, um zu überprüfen, ob ein Nickname verwendet werden kann (Überprüfen, ob ein Nickname besetzt oder legal ist)
v0.9.0
Die Grafik des Programms hat begonnen, wodurch das Programm visueller wird. Es können jedoch viele Fehler enthalten sein, die Sie uns melden können, wenn Sie sie finden!
v0.9.1
Die Graphikalisierung ist fast abgeschlossen, ebenso wie die Vereinfachung eines Teils des Codes. Wir haben jedoch einige Funktionen der grafischen Benutzeroberfläche nicht verbessert.
Es wurde die Funktion hinzugefügt, Kommentare zu einem Video abzufragen und Videos zu suchen, aber sie sind jetzt unfertig.
v0.9.2
Die Benutzeroberfläche wurde besser optimiert und unnötiger Code wurde gelöscht. "Eingabe -1 zum Beenden oder -2 zum Zurückkehren" in den Seiten "Über dieses Programm" und "Lod aktualisieren" wurde gelöscht, um die Bedienung zu vereinfachen
v0.9.3
Optimiertes Func1-Func4, wodurch der "Cancel"-Button einen praktischen Nutzen erhielt
Ostereier vorübergehend entfernt
v0.9.4
Mittlere Version. Wir haben mit der Entwicklung der Schaltflächenschnittstelle begonnen und Func1-Func5 bis jetzt fertiggestellt. Unnützen Code gelöscht und den Code stark vereinfacht
Beenden Sie die Markierung von Func in "Über dieses Programm" und "Update-Protokoll"
v0.9.5
Func7 entfernt
Der Code wurde stark vereinfacht und die Größe des Programms reduziert
Func8 wurde mit einem individuellen Dialogfeld kombiniert, das aktiviert wurde, um die Kommandozeile loszuwerden
v0.9.6
Grundlegend entwickeltes Func9
Func7 als Konvertierung von BVID in AVID hinzugefügt, was die Bedienung in Func9 vereinfachen könnte
Bekannte Probleme:
Bei der Verwendung von Func9 können Fehler auftreten, die durch einige darin enthaltene Symbole verursacht werden können. Wir werden versuchen, es zu lösen. (Kann in v0.9.8 behoben werden)
Zusätzlich: Ich war so dumm, dass wir nicht bemerkt haben, dass das Requests-Plug-in den API-Quellcode direkt in ein Wörterbuch konvertieren kann, um die Operation zu vereinfachen. Diese große Entdeckung kann zu einer enormen Änderung des Programms führen, die den Betrieb der Codeverarbeitung erheblich vereinfachen wird
Hinweis: Diese Version wurde speziell für das Technologiefestival der Jinan Xicheng Experimental High School entwickelt, deren Verwendung strengstens verboten ist. Informationen zur Verhinderung von Zweckuntreue werden in dieser Version in das Programm geschrieben. Wenn Sie eine unbefugte Veruntreuung feststellen, verbinden Sie mich so schnell wie möglich über QQ.
v0.9.7
Die Abfrage von Kommentaren wurde erfolgreich entwickelt. Einige Codeverarbeitungsmethoden wurden aktualisiert.
v0.9.75
Einigen Text optimiert
v0.9.78
Kombination von zwei Funktionen der Programmabfrage und der unterstützten EPID. Darin wurden einige Informationen hinzugefügt.
v0.9.8
Grundsätzlich wurden alle Algorithmen verbessert
Das Aktualisierungsprotokoll wurde in eine einzelne Datei mit dem Namen "logabout.py" aufgeteilt
Funktion zum Konvertieren von AVID in BVID hinzugefügt
Beginnen Sie mit der Entwicklung der Protokollierungsfunktion
v0.9.81
Major: Logging wurde erfolgreich entwickelt, so dass wir in Zukunft weitere interessante Funktionen entwickeln können
v0.9.85
Die Funktion zum Durchsuchen von Videos wurde hinzugefügt und der Protokollierungsprozess wurde optimiert
v0.9.9
Die finale Version vor v1.0.0 kommt!
Es wurden enorme Funktionen hinzugefügt, die kurz vor der Entwicklung standen. Es wird geschätzt, dass diese Funktionen vollständig entwickelt sind und den Test in v1.0.0 bestehen werden
Erfolgreich entwickelte Audio-Anfragen
v0.9.91
Wiederholte Fenster in allen Funktionen entfernt (was das Überbleibsel von reinen Kommandozeilenversionen war)
Es wurde eine neue API in der Funktion "Abfrage von Benutzerinformationen" genannt, die es ermöglicht,
Das Easter Egg der anfragenden Benutzer wurde wiederhergestellt, was in "UsersEgg.py" gesetzt wurde
v0.9.94
Erfolgreich die Funktion zum Abrufen der Empfehlungsliste eines Videos entwickelt (die jedes Mal anders sein wird, also seien Sie nicht verwirrt, wenn Sie dies entdecken)
Dauer bei Videoabfragen hinzugefügt
v0.9.96
Erfolgreiche Entwicklung der Funktion zur Abfrage der Live-Streaming-Raum-ID
v0.9.97
Die Zahl am Anfang des Buttons wurde gelöscht und die Funktionen nicht mehr mit Func* benannt (was auch das Überbleibsel von reinen Kommandozeilenversionen ist)
v0.9.98
Fügen Sie weiterhin enorme Funktionen hinzu und fahren Sie mit der Entwicklung fort
Die Mehrsprachigkeit kehrt zurück, und Teile des Sprachtextes werden in neue "foreign.py" eingefügt
Die Pre*-Versionsnummer wird ab hier hinzugefügt
v0.9.98 Pre2
Das HTML-Symbol bei der Abfrage der Ankündigung der Kontosperre von Little Dark House war zu lästig, um sich damit auseinanderzusetzen. Daher haben wir die Funktion entfernt.
v0.9.98 Pre3
Normaler Text wurde in den meisten Funktionen in das Textfeld verschoben, was es dem Benutzer ermöglichte, den Text zu kopieren
v0.9.98 Pre4
Es wurde die Funktion hinzugefügt, die Echtzeit-Fanzahl eines Kontos zu sehen, sodass Benutzer die Veränderung der Fans der neuen Prominenten sehen können!
Kürzen der Schriftgröße des Titels
Der Hinweis wurde im Text der Entwicklung von Funktionen hinzugefügt
v0.9.98 Pre5
Beginn des Testens von englischem, traditionellem Chinesisch, Japanisch, Deutsch, Französisch und Vietnamesischem Text in einer kleinen Anzahl von Funktionen
Verbotene unentwickelte Funktionen
Hinweis: Aufgrund des Bilibili Risk-Controlling-Systems waren die meisten Funktionen nicht verfügbar, einschließlich der Protokollierung. Zukünftige Versionen können die Korrekturen enthalten (Ich bin mir nicht sicher, aber in v0.9.98 Pre7 wurde es erfolgreich behoben).
v0.9.98 Pre6
Ich habe begonnen, Thai in einer kleinen Anzahl von Funktionen zu testen
Die erste Zeile der sprachändernden Website wurde geändert, sodass Text in der entsprechenden Sprache angezeigt werden kann
"Mode" in "Func" im Update-Log korrigiert
v0.9.98 Pre7
Die Schriftarten des Textes wurden in einigen Sprachen in die "HarmonyOS Sans"-Serie umgewandelt (Pyglet ist erforderlich), aber für einige bestimmte Sprachen wie Thai, Koreanisch, Amharisch, Armenisch werden immer noch die entsprechenden Windows-Standardschriftarten verwendet (z. B. Koreanisch verwendet "Malgun Gothic")
Grundsätzlich wurde der Fehler erfolgreich behoben, dass Anfragen in den meisten Funktionen verboten werden'''
dl5='''Journal de mise à jour :
v0.0.0
La première version
Fonctions de base : Demander le pseudo d’un utilisateur ; demander le nom d’une vidéo ; demander le nom d’une colonne ; demander le nom d’un audio (seule la première fonction est accessible)
v0.1.0
La plupart des fonctions ont été fondamentalement améliorées et ont permis aux utilisateurs de s’enquérir des informations sur les comptes.
En raison du fait que l’interrogation audio ne peut pas fonctionner correctement, la fonction a été temporairement supprimée.
v0.1.1
Correction du bug de choix des fonctions
Ajout d’un avis sur le site « À propos du programme »
v0.2.0
Correction de quelques défauts dans le programme
Permet aux utilisateurs de saisir directement des chiffres lorsqu’ils interrogent des vidéos, des colonnes et des programmes
Combinaison de Func1 avec Func6
Ajout d’un œuf de Pâques dans Func1
v0.2.6
Permet aux utilisateurs de demander les informations d’une vidéo
Problèmes connus :
Lors de la recherche des numéros vidéo de certains programmes, le titre ne pouvait pas être affiché entièrement (corrigé)
v0.3.0
Permet aux utilisateurs de demander les informations d’une colonne
Correction du bogue qui parfois BVID était affiché de manière incorrecte dans Func3
v0.3.1
Ajout de la fonction d’interrogation du danmaku d’une vidéo
Correction du bug qui faisait que 'n’apparaissait de manière inattendue dans l’introduction d’une vidéo
v0.3.2
Simplification du code
Correction du bug qui empêchait l’affichage complet du titre lors de la saisie d’un numéro de vidéo d’un programme
v0.3.5
La recherche de programme était divisée en 2 parties, ce qui permettait aux utilisateurs d’utiliser le SSID ou le MDID. Néanmoins, EPID n’est pas encore pris en charge
v0.4.0
Ajout d’informations dans Func1 (une API de plus a été citée)
v0.4.4
Correction du bogue qui renvoyait des informations d’erreur lors de l’interrogation d’un programme
Ajout de la fonction d’interrogation de la salle de diffusion en direct
Problèmes connus :
La requête serait définitivement interdite lors de l’interrogation d’une salle de diffusion en direct (renvoyant le code d’erreur -412) (corrigé après avoir cité une autre API dans la v0.9.96)
v0.4.5
Lorsque le programme est démarré, il vérifie automatiquement si le plug-in est correctement installé. Si ce n’est pas le cas, un avis s’affichera
v0.5.0
Correction d’un bug qui empêchait l’affichage normal de l’introduction de la vidéo.
v0.5.1
Ajustement de l’ordre du journal des mises à jour pour placer la dernière mise à jour en bas
v0.5.2
Correction du bogue qui empêchait le texte de vérification du plug-in en mode ligne de commande
v0.5.3
La date et l’heure s’afficheront au démarrage du programme
v0.5.6
Ajout d’une fonction multilingue. De plus, l’anglais a été ajouté dans Homepage et Func1
Problèmes connus :
AttributeError se produisait absolument lors de l’utilisation de Func2, ce qui désactivait la fonction (non corrigée et elle a été remplacée par une autre fonction dans la version 0.8.6)
v0.5.7
Correction d’un texte anglais ambig dans Func1
Ajout de l’anglais dans Func2 (mais ça n’a servi à rien)
v0.5.8
Func2 et Func3 rappelleraient « Sans AV ou BV au début de l’ID, il sera traité comme un AVID »
Ajout partiel de l’anglais dans Func3
v0.6.0
Entièrement ajouté à l’anglais dans Func3
v0.6.2
Anglais entièrement ajouté dans Func4
Le lien sera affiché dans Func3 et Func4 pour faciliter l’ouverture des liens
v0.6.3
Ajout d’un niveau de compte dans Func1
Correction du bogue qui faisait planter le programme après la saisie de l’UID0 dans Func1
v0.6.5
Ajout de l’anglais dans Func5
Entièrement ajouté en anglais dans le site « À propos de ce programme »
v0.6.8
Ajout de l’anglais dans le journal de mise à jour (à l’époque, la traduction automatique était directement utilisée en raison des compétences propres du développeur)
v0.7.0
Ajout des connexions de compte dans func1
Correction d’un bug qui provoquait une erreur lors de l’interrogation d’un certain UID
Suppression temporaire de Func2
Ajout de l’anglais dans Func6
v0.7.3
Correction du bogue qui provoquait une erreur lors de l’interrogation de certains programmes dans Func5 et Func6
v0.7.5
Func8 a été entièrement amélioré, ce qui permet d’utiliser maintenant
v0.7.6
Ajout de l’anglais dans Func7
v0.7.7
Ajout du chinois traditionnel dans Func1, Func2 et le site « À propos de ce programme »
Problèmes connus :
Le texte ne s’affichait pas correctement dans les fonctions où le chinois traditionnel n’était pas ajouté. Il sera corrigé une fois que la langue aura été entièrement ajoutée. Comme alternative, vous pouvez utiliser temporairement une autre langue maintenant
v0.7.9
Ajout du chinois traditionnel dans Func3, Func4, Func8
Correction du bug qui apparaissait de manière inattendue « n » dans le signe d’un compte
v0.8.0
Ajout du chinois traditionnel dans Func5
Correction d’un bug qui faisait clignoter en continu la fenêtre après avoir choisi le chinois traditionnel lors d’un changement de langue.
v0.8.2
Ajout du chinois traditionnel dans Func6
Correction du bug qui faisait clignoter à l’infini la fenêtre lorsque la requête était bannie dans Func7
v0.8.3
D’après les activités récentes de Bilibili, nous avons ajouté le texte multilingue pour le texte « Ajouté un jour »
v0.8.4
Les symboles substantiels ne s’afficheraient pas lors de la recherche des informations d’un compte
v0.8.5
En raison de la prochaine représentation graphique de notre programme, la fonction multilingue a été temporairement supprimée (elle est revenue dans la version 0.9.98 Pre6)
Simplification du code dans une large mesure
Problèmes connus :
Request serait définitivement banni dans Func1. Cependant, selon notre récente enquête, son API a déjà expiré. Une autre API sera citée à l’avenir pour résoudre ce problème (corrigé dans la v0.9.91)
v0.8.6
Ajout de la fonction Func2 pour vérifier si un pseudo peut être utilisé (Vérification si un pseudo a été occupé ou est légal)
v0.9.0
La représentation graphique du programme a commencé, ce qui rendra le programme plus visuel. Cependant, de nombreux bugs peuvent être contenus, vous pouvez nous les signaler si vous les trouvez !
v0.9.1
Graphicalize est presque terminé, ainsi que la simplification de certains codes. Cependant, nous n’avons pas amélioré certaines fonctions de l’interface graphique.
Ajout de la fonction d’interrogation des commentaires d’une vidéo et de recherche de vidéos, mais ils sont inachevés maintenant.
v0.9.2
Meilleure optimisation de l’interface graphique et suppression de certains codes inutiles. Suppression de « Entrée -1 pour quitter ou -2 pour revenir » dans les sites « A propos de ce programme » et « Mettre à jour Lod » afin de simplifier l’opération
v0.9.3
Optimisation de Func1-Func4, qui a donné au bouton « Annuler » une utilisation pratique
Œufs de Pâques temporairement supprimés
v0.9.4
Version intermédiaire. Nous avons commencé à développer l’interface des boutons, et nous avons terminé Func1-Func5 jusqu’à présent. Suppression du code inutile et simplification du code dans une large mesure
Arrêtez de marquer Func dans « À propos de ce programme » et « Mettre à jour le journal »
v0.9.5
Suppression de Func7
Simplification considérable du code et réduction de la taille du programme
Func8 a été combiné avec une boîte de dialogue individuelle, permettant de se débarrasser de la ligne de commande
v0.9.6
Fondamentalement développé Func9
Ajout de Func7 pour la conversion de BVID en AVID, ce qui pourrait simplifier l’opération dans Func9
Problèmes connus :
Des erreurs peuvent se produire lors de l’utilisation de Func9, qui peuvent être causées par certains symboles qu’il contient. Nous tenterons de le résoudre. (Peut être corrigé dans la version 0.9.8)
Supplémentaire : J’ai été tellement stupide que nous n’avons pas réalisé que le plug-in Requests peut directement convertir le code source de l’API en dictionnaire pour simplifier l’opération. Cette grande découverte peut entraîner un énorme changement du programme, ce qui simplifiera considérablement le fonctionnement du traitement du code
Remarque : Cette version est spécialement conçue pour le Festival de la technologie du lycée expérimental de Jinan Xicheng, dont il est strictement interdit de détourner. Les informations relatives à la prévention des détournements seront consignées dans le programme dans cette version. Si vous constatez un détournement non autorisé, connectez-moi via QQ dès que possible.
v0.9.7
La demande de commentaires a été développée avec succès. Mise à jour de certaines méthodes de traitement du code.
v0.9.75
Optimisation d’une partie du texte
v0.9.78
Combinaison de deux fonctions de recherche de programmes et d’EPID pris en charge. Ajout de quelques informations.
v0.9.8
En gros, j’ai amélioré tous les algorithmes
Le journal de mise à jour a été divisé en un fichier individuel nommé « logabout.py »
Ajout de la fonction de conversion d’AVID en BVID
Commencer à développer la fonction de journalisation
v0.9.81
Majeur : L’exploitation forestière a été développée avec succès, ce qui nous a permis de développer des fonctions plus intéressantes à l’avenir
v0.9.85
Ajout de la fonction de recherche de vidéos et optimisation du processus de journalisation
v0.9.9
La version finale avant la v1.0.0 arrive !
Ajout de fonctions formidables qui étaient sur le point d’être développées. On estime que ces fonctions seront entièrement développées et passeront le test en v1.0.0
Interrogation audio développée avec succès
v0.9.91
Suppression des fenêtres répétées dans toutes les fonctions (ce qui était le reste des versions en ligne de commande pure)
Citation d’une nouvelle API dans la fonction d’interrogation des informations de l’utilisateur, permettant de récupérer
Récupéré l’œuf de Pâques des utilisateurs curieux, qui a été mis en « UsersEgg.py »
v0.9.94
Développement réussi de la fonction d’obtention de la liste de recommandations d’une vidéo (qui sera différente à chaque fois, alors ne soyez pas confus lorsque vous le découvrirez)
Ajout de la durée dans l’interrogation vidéo
v0.9.96
Développement réussi de la fonction de demande d’ID de salle de diffusion en direct
v0.9.97
Suppression du numéro au début du bouton et arrêt du nommage des fonctions avec Func* (qui est également le reste des versions en ligne de commande pure)
v0.9.98
Continuez à ajouter des fonctions formidables et continuez à développer
Le multilingue reviendra et des parties du texte de la langue seront placées dans un nouveau « foreign.py »
Le numéro de version pré* sera ajouté à partir de maintenant
v0.9.98 Pré2
Le symbole html dans l’enquête sur l’annonce de l’interdiction de compte de Little dark house était trop gênant pour être traité. Par conséquent, nous avons supprimé la fonction.
v0.9.98 Pré3
Le texte normal dans la plupart des fonctions a été déplacé dans une zone de texte, ce qui a permis aux utilisateurs de copier le texte
v0.9.98 Pré4
Ajout de la fonction de voir le nombre de fans en temps réel d’un compte, permettant aux utilisateurs de voir l’évolution des fans des nouvelles célébrités !
Réduction de la taille de la police du titre
Ajout de l’avis dans le texte des fonctions en développement
v0.9.98 Pré5
Début des tests de texte en anglais, chinois traditionnel, japonais, allemand, français, vietnamien dans un petit nombre de fonctions
Fonctions non développées interdites
Remarque : En raison du système de contrôle des risques Bilibili, la plupart des fonctions n’ont pas été disponibles, y compris la journalisation. Les futures versions peuvent contenir les correctifs (Je ne suis pas sûre, mais dans la v0.9.98 Pre7, cela a été corrigé avec succès).
v0.9.98 Pré6
J’ai commencé à tester le thaï dans un petit nombre de fonctions
Modification de la première ligne du site de changement de langue, permettant d’afficher le texte de la langue correspondante
Correction de « Mode » en « Func » dans le journal de mise à jour
v0.9.98 Pré7
Transformation des polices de texte dans certaines langues en série « HarmonyOS Sans » (Pyglet est requis), mais pour certaines langues telles que le thaï, le coréen, l’amharique, l’arménien, ils utiliseront toujours les polices par défaut de Windows correspondantes (par exemple, le coréen utilise « Malgun Gothic »)
En gros, nous avons corrigé avec succès le bogue selon lequel les requêtes seront bannies dans la plupart des fonctions.'''
dl6='''บันทึกการอัปเดต:
v0.0.0
รุ่นแรก
ฟังก์ชั่นพื้นฐาน: สอบถามชื่อเล่นของผู้ใช้ สอบถามชื่อของวิดีโอ สอบถามชื่อของคอลัมน์ สอบถามชื่อของเสียง (เข้าถึงได้เฉพาะฟังก์ชันแรกเท่านั้น)
รุ่น 0.1.0
ฟังก์ชั่นส่วนใหญ่ได้รับการปรับปรุงโดยทั่วไปและช่วยให้ผู้ใช้สามารถสอบถามข้อมูลของบัญชีได้
เนื่องจากไม่สามารถเรียกใช้ Audio ได้อย่างถูกต้องฟังก์ชันจึงถูกลบออกชั่วคราว
รุ่น 0.1.1
แก้ไขข้อผิดพลาดในการเลือกฟังก์ชั่น
เพิ่มประกาศในเว็บไซต์ 'เกี่ยวกับโปรแกรม'
รุ่น 0.2.0
แก้ไขข้อผิดพลาดบางอย่างในโปรแกรม
เปิดใช้งานผู้ใช้สามารถป้อนตัวเลขได้โดยตรงเมื่อสอบถามวิดีโอคอลัมน์และโปรแกรม
รวม Func1 กับ Func6
เพิ่มไข่อีสเตอร์ใน Func1
รุ่น 0.2.6
เปิดใช้งานผู้ใช้เพื่อสอบถามข้อมูลของวิดีโอ
ปัญหาที่ทราบ:
เมื่อสอบถามหมายเลขวิดีโอของบางโปรแกรมจะไม่สามารถแสดงชื่อเรื่องได้ทั้งหมด (แก้ไขแล้ว)
รุ่น 0.3.0
เปิดใช้งานผู้ใช้เพื่อสอบถามข้อมูลของคอลัมน์
แก้ไขข้อผิดพลาดที่บางครั้ง BVID แสดงอย่างไม่เหมาะสมใน Func3
รุ่น 0.3.1
เพิ่มฟังก์ชั่นการสอบถาม danmaku ของวิดีโอ
แก้ไขข้อผิดพลาดที่ 'n' ปรากฏขึ้นโดยไม่คาดคิดในบทนําของวิดีโอ
รุ่น 0.3.2
ลดความซับซ้อนของโค้ด
แก้ไขข้อผิดพลาดที่ไม่สามารถแสดงชื่อได้ทั้งหมดเมื่อป้อนหมายเลขวิดีโอของโปรแกรม
รุ่น 0.3.5
การสอบถามโปรแกรมแบ่งออกเป็น 2 ส่วนซึ่งทําให้ผู้ใช้สามารถใช้ SSID หรือ MDID ได้ อย่างไรก็ตาม EPID ยังไม่รองรับ
v0.4.0
การเพิ่มข้อมูลบางอย่างใน Func1 (อ้างถึง API อีกหนึ่งรายการ)
รุ่น 0.4.4
แก้ไขข้อผิดพลาดที่ข้อมูลข้อผิดพลาดถูกส่งกลับเมื่อสอบถามโปรแกรม
เพิ่มฟังก์ชั่นการสอบถามห้องถ่ายทอดสด
ปัญหาที่ทราบ:
คําขอจะถูกแบนอย่างแน่นอนเมื่อสอบถามห้องสตรีมมิงแบบสด (ส่งคืนรหัสข้อผิดพลาด -412) (แก้ไขหลังจากอ้างถึง API อื่นใน v0.9.96)
รุ่น 0.4.5
เมื่อโปรแกรมเริ่มทํางานโปรแกรมจะตรวจสอบโดยอัตโนมัติว่ามีการติดตั้งปลั๊กอินอย่างถูกต้องหรือไม่ หากไม่เป็นเช่นนั้นจะมีการแจ้งเตือนปรากฏขึ้น
รุ่น 0.5.0
แก้ไขข้อผิดพลาดที่ไม่สามารถแสดงการแนะนําวิดีโอได้ตามปกติ
รุ่น 0.5.1
ปรับลําดับของบันทึกการอัปเดตเพื่อใส่การอัปเดตล่าสุดที่ด้านล่าง
รุ่น 0.5.2
แก้ไขข้อผิดพลาดที่มองไม่เห็นข้อความตรวจสอบปลั๊กอินในโหมดบรรทัดคําสั่ง
รุ่น 0.5.3
วันที่และเวลาจะปรากฏขึ้นเมื่อโปรแกรมเริ่มทํางาน
รุ่น 0.5.6
เพิ่มฟังก์ชันหลายภาษา นอกจากนี้ยังมีการเพิ่มภาษาอังกฤษในหน้าแรกและ Func1
ปัญหาที่ทราบ:
AttributeError จะเกิดขึ้นอย่างแน่นอนเมื่อใช้ Func2 ซึ่งปิดใช้งานฟังก์ชัน (ไม่ได้รับการแก้ไขและถูกแทนที่ด้วยฟังก์ชันอื่นใน v0.8.6)
รุ่น 0.5.7
แก้ไขข้อความภาษาอังกฤษที่คลุมเครือใน Func1
การเพิ่มภาษาอังกฤษใน Func2 (แต่มันก็ไร้ประโยชน์)
รุ่น 0.5.8
Func2 และ Func3 จะเตือนว่า "หากไม่มี AV หรือ BV ที่จุดเริ่มต้นของ ID จะถือว่าเป็น AVID"
เพิ่มภาษาอังกฤษบางส่วนใน Func3
รุ่น 0.6.0
เพิ่มภาษาอังกฤษทั้งหมดใน Func3
รุ่น 0.6.2
เพิ่มภาษาอังกฤษทั้งหมดใน Func4
ลิงก์จะแสดงใน Func3 และ Func4 เพื่ออํานวยความสะดวกในการเปิดลิงก์
รุ่น 0.6.3
เพิ่มระดับบัญชีใน Func1
แก้ไขข้อผิดพลาดที่โปรแกรมจะขัดข้องหลังจากป้อน UID0 ใน Func1
รุ่น 0.6.5
เพิ่มภาษาอังกฤษใน Func5
เพิ่มภาษาอังกฤษทั้งหมดในเว็บไซต์ "เกี่ยวกับโปรแกรมนี้"
รุ่น 0.6.8
เพิ่มภาษาอังกฤษในบันทึกการอัปเดต (ในเวลานั้นการแปลด้วยเครื่องถูกใช้โดยตรงเนื่องจากทักษะของนักพัฒนาเอง)
รุ่น 0.7.0
เพิ่มสัญญาณบัญชีใน func1
แก้ไขข้อผิดพลาดที่ข้อผิดพลาดจะเกิดขึ้นเมื่อสอบถาม UID บางอย่าง
ลบ Func2 ออกชั่วคราว
เพิ่มภาษาอังกฤษใน Func6
รุ่น 0.7.3
แก้ไขข้อผิดพลาดที่ข้อผิดพลาดจะเกิดขึ้นเมื่อสอบถามบางโปรแกรมใน Func5 และ Func6
รุ่น 0.7.5
Func8 ได้รับการปรับปรุงใหม่ทั้งหมดซึ่งสามารถใช้งานได้ในขณะนี้
รุ่น 0.7.6
เพิ่มภาษาอังกฤษใน Func7
รุ่น 0.7.7
เพิ่มภาษาจีนตัวเต็มใน Func1, Func2 และไซต์ "เกี่ยวกับโปรแกรมนี้"
ปัญหาที่ทราบ:
ข้อความจะไม่แสดงอย่างถูกต้องในฟังก์ชันที่ไม่ได้เพิ่มภาษาจีนดั้งเดิม มันจะได้รับการแก้ไขหลังจากเพิ่มภาษาทั้งหมด อีกทางเลือกหนึ่งคือคุณสามารถใช้ภาษาอื่นชั่วคราวได้ทันที
รุ่น 0.7.9
เพิ่มภาษาจีนดั้งเดิมใน Func3, Func4, Func8
แก้ไขข้อผิดพลาดที่ "n" ปรากฏขึ้นโดยไม่คาดคิดในเครื่องหมายของบัญชี
รุ่น 0.8.0
เพิ่มภาษาจีนตัวเต็มใน Func5
แก้ไขข้อผิดพลาดที่หน้าต่างจะกะพริบอย่างไม่มีที่สิ้นสุดหลังจากเลือกภาษาจีนตัวเต็มเมื่อเปลี่ยนภาษา
รุ่น 0.8.2
เพิ่มภาษาจีนตัวเต็มใน Func6
แก้ไขข้อผิดพลาดที่หน้าต่างจะกะพริบอย่างไม่มีที่สิ้นสุดเมื่อคําขอถูกแบนใน Func7
0.8.3
จากกิจกรรมล่าสุดใน Bilibili เราได้เพิ่มหลายภาษาสําหรับข้อความ "เพิ่มหนึ่งวัน"
รุ่น 0.8.4
สัญลักษณ์ที่สําคัญจะไม่ปรากฏขึ้นเมื่อสอบถามข้อมูลของบัญชี
รุ่น 0.8.5
เนื่องจากกราฟิกของโปรแกรมของเราฟังก์ชั่นหลายภาษาถูกลบชั่วคราว (ได้มาอีกครั้งใน v0.9.98 Pre6)
ลดความซับซ้อนของโค้ดในระดับใหญ่
ปัญหาที่ทราบ:
คําขอจะถูกแบนใน Func1 อย่างแน่นอน อย่างไรก็ตามจากการสอบถามล่าสุดของเรา API ได้หมดอายุแล้ว API อื่นจะถูกอ้างถึงในอนาคตเพื่อแก้ไขปัญหานี้ (แก้ไขใน v0.9.91)
รุ่น 0.8.6
เพิ่มฟังก์ชันเป็น Func2 เพื่อตรวจสอบว่าสามารถใช้ชื่อเล่นได้หรือไม่ (ตรวจสอบว่าชื่อเล่นถูกครอบครองหรือถูกกฎหมาย)
รุ่น 0.9.0
กราฟิกของโปรแกรมได้เริ่มต้นขึ้นซึ่งจะทําให้โปรแกรมมองเห็นได้มากขึ้น อย่างไรก็ตามอาจมีข้อบกพร่องมากมายคุณสามารถรายงานให้เราทราบได้หากคุณพบข้อบกพร่องเหล่านั้น!
รุ่น 0.9.1
กราฟิกเกือบจะเสร็จสมบูรณ์แล้วเช่นเดียวกับการลดความซับซ้อนของรหัสบางอย่าง อย่างไรก็ตามเรายังไม่ได้ปรับปรุงฟังก์ชั่นบางอย่างของอินเทอร์เฟซแบบกราฟิก
เพิ่มการสอบถามความคิดเห็นของวิดีโอและวิดีโอการค้นหา แต่ตอนนี้ยังไม่เสร็จ
รุ่น 0.9.2
GUI ที่ปรับให้เหมาะสมยิ่งขึ้นรวมทั้งลบโค้ดที่ไร้ประโยชน์บางส่วน ลบ "อินพุต -1 เพื่อออกหรือ -2 เพื่อส่งคืน" ในไซต์ "เกี่ยวกับโปรแกรมนี้" และ "อัปเดต Lod" เพื่อให้การดําเนินการง่ายขึ้น
รุ่น 0.9.3
ปรับให้เหมาะสม Func1-Func4 ซึ่งทําให้ปุ่ม "ยกเลิก" ใช้งานได้จริง
นําไข่อีสเตอร์ออกชั่วคราว
รุ่น 0.9.4
รุ่นกลาง เริ่มพัฒนาอินเทอร์เฟซปุ่มและเราได้เสร็จสิ้น Func1-Func5 จนถึงตอนนี้ ลบรหัสที่ไร้ประโยชน์และทําให้โค้ดง่ายขึ้นในระดับที่ดี
หยุดทําเครื่องหมาย Func ใน "เกี่ยวกับโปรแกรมนี้" และ "บันทึกการอัปเดต"
รุ่น 0.9.5
ลบ Func7
ลดความซับซ้อนของโค้ดและลดขนาดของโปรแกรม
Func8 ถูกรวมเข้ากับกล่องโต้ตอบแต่ละอันซึ่งเปิดใช้งานเพื่อกําจัดบรรทัดคําสั่ง
รุ่น 0.9.6
โดยทั่วไปพัฒนา Func9
เพิ่ม Func7 เป็นการแปลง BVID เป็น AVID ซึ่งอาจทําให้การทํางานใน Func9 ง่ายขึ้น
ปัญหาที่ทราบ:
ข้อผิดพลาดอาจเกิดขึ้นเมื่อใช้ Func9 ซึ่งอาจเกิดจากสัญลักษณ์บางอย่างในนั้น เราจะพยายามแก้ปัญหา (อาจได้รับการแก้ไขใน v0.9.8)
เพิ่มเติม: ฉันโง่มากจนเราไม่ทราบว่าปลั๊กอินคําขอสามารถแปลงซอร์สโค้ด API เป็นพจนานุกรมได้โดยตรงเพื่อลดความซับซ้อนของการดําเนินการ การค้นพบที่ยิ่งใหญ่นี้อาจทําให้เกิดการเปลี่ยนแปลงครั้งใหญ่ของโปรแกรมซึ่งจะทําให้การทํางานของการประมวลผลโค้ดง่ายขึ้น
หมายเหตุ: รุ่นนี้ได้รับการออกแบบมาโดยเฉพาะสําหรับเทศกาลเทคโนโลยีของ Jinan Xicheng Experimental High School ซึ่งเป็นสิ่งต้องห้ามอย่างเคร่งครัดที่จะนําไปใช้ในทางที่ผิด ข้อมูลการป้องกันการยักยอกจะถูกเขียนลงในโปรแกรมในเวอร์ชันนี้ หากคุณพบการยักยอกโดยไม่ได้รับอนุญาตให้เชื่อมต่อฉันผ่าน QQ โดยเร็วที่สุด
รุ่น 0.9.7
การสอบถามความคิดเห็นได้รับการพัฒนาเรียบร้อยแล้ว อัปเดตวิธีการประมวลผลโค้ดบางอย่าง
รุ่น 0.9.75
ปรับข้อความบางส่วนให้เหมาะสม
รุ่น 0.9.78
การรวมสองฟังก์ชั่นของการสอบถามโปรแกรมและ EPID ที่รองรับ เพิ่มข้อมูลบางอย่างในนั้น
รุ่น 0.9.8
โดยทั่วไปปรับปรุงอัลกอริทึมทั้งหมด
บันทึกการอัปเดตถูกแบ่งออกเป็นแต่ละไฟล์ที่ชื่อ "logabout.py"
เพิ่มฟังก์ชั่นการแปลง AVID เป็น BVID
เริ่มพัฒนาฟังก์ชันการบันทึก
รุ่น 0.9.81
วิชาเอก: การบันทึกได้รับการพัฒนาอย่างประสบความสําเร็จทําให้เราสามารถพัฒนา fuctions ที่น่าสนใจมากขึ้นในอนาคต
รุ่น 0.9.85
เพิ่มฟังก์ชั่นการค้นหาวิดีโอและเพิ่มประสิทธิภาพกระบวนการบันทึก
รุ่น 0.9.9
รุ่นสุดท้ายก่อน v1.0.0 มา!
เพิ่มฟังก์ชั่นมากมายซึ่งกําลังจะพัฒนา คาดว่าฟังก์ชันเหล่านี้จะได้รับการพัฒนาทั้งหมดและผ่านการทดสอบใน v1.0.0
ประสบความสําเร็จในการพัฒนาการสอบถามเสียง
รุ่น 0.9.91
ลบหน้าต่างซ้ํา ๆ ในทุกฟังก์ชั่น (ซึ่งเป็นส่วนที่เหลือของเวอร์ชันบรรทัดคําสั่งบริสุทธิ์)
อ้างถึง API ใหม่ในฟังก์ชั่นการสอบถามข้อมูลผู้ใช้ทําให้สามารถกู้คืนได้
กู้คืนไข่อีสเตอร์ของผู้ใช้สอบถาม, whice ถูกใส่ใน "UsersEgg.py"
รุ่น 0.9.94
ประสบความสําเร็จในการพัฒนาฟังก์ชั่นการรับรายการคําแนะนําของวิดีโอ (ซึ่งจะแตกต่างกันทุกครั้งดังนั้นอย่าสับสนเมื่อคุณค้นพบ)
เพิ่มระยะเวลาในการสอบถามวิดีโอ
รุ่น 0.9.96
ประสบความสําเร็จในการพัฒนาฟังก์ชั่นการสอบถาม ID ห้องสตรีมมิงแบบสด
รุ่น 0.9.97
ลบหมายเลขที่จุดเริ่มต้นของปุ่มและหยุดตั้งชื่อฟังก์ชันด้วย Func * (ซึ่งเป็นส่วนที่เหลือของเวอร์ชันบรรทัดคําสั่งบริสุทธิ์)
รุ่น 0.9.98
เพิ่มฟังก์ชั่นอันยิ่งใหญ่และดําเนินการพัฒนาต่อไป
หลายภาษาจะกลับมาและบางส่วนของข้อความภาษาจะถูกใส่ใน "foreign.py" ใหม่
หมายเลขเวอร์ชัน Pre* จะถูกเพิ่มจากที่นี่บน
v0.9.98 Pre2
สัญลักษณ์ html ในการสอบถามการประกาศแบนบัญชีของ Little dark house นั้นน่ารําคาญเกินกว่าจะรับมือได้ ดังนั้นเราจึงลบฟังก์ชั่น
v0.9.98 Pre3
ข้อความปกติในฟังก์ชันส่วนใหญ่ถูกเปลี่ยนเป็นกล่องข้อความซึ่งทําให้ผู้ใช้สามารถคัดลอกข้อความได้
v0.9.98 Pre4
เพิ่มฟังก์ชั่นการดูจํานวนแฟนแบบเรียลไทม์ของบัญชีทําให้ผู้ใช้เห็นการเปลี่ยนแปลงของแฟน ๆ ของคนดังหน้าใหม่!
ตัดทอนขนาดตัวอักษรของชื่อเรื่อง
เพิ่มประกาศในข้อความของการพัฒนาฟังก์ชั่น
v0.9.98 Pre5
เริ่มทดสอบข้อความภาษาอังกฤษ จีนตัวเต็ม ญี่ปุ่น เยอรมัน ฝรั่งเศส เวียดนาม ในฟังก์ชันจํานวนเล็กน้อย
ห้ามฟังก์ชั่นที่ยังไม่พัฒนา
หมายเหตุ: เนื่องจากระบบควบคุมความเสี่ยงของ Bilibili ฟังก์ชันส่วนใหญ่จึงไม่สามารถใช้งานได้รวมถึงการบันทึก รุ่นในอนาคตอาจมีการแก้ไข (ผมไม่แน่ใจว่า แต่ใน v0.9.98 Pre7 ก็ได้รับการแก้ไขเรียบร้อยแล้ว)
v0.9.98 Pre6
เริ่มทดสอบภาษาไทยในฟังก์ชันจํานวนเล็กน้อย
เปลี่ยนบรรทัดแรกของไซต์ที่เปลี่ยนภาษาทําให้สามารถแสดงข้อความของภาษาที่เกี่ยวข้องได้
แก้ไข "โหมด" เป็น "Func" ในบันทึกการอัปเดต
v0.9.98 Pre7
เปลี่ยนแบบอักษรของข้อความในบางภาษาเป็น "HarmonyOS Sans" Series (ต้องใช้ Pyglet) แต่สําหรับบางภาษาเช่นไทยเกาหลีอัมฮาริกอาร์เมเนียพวกเขาจะยังคงใช้แบบอักษรเริ่มต้นของ Windows ที่สอดคล้องกัน (เช่นเกาหลีใช้ "Malgun Gothic")
โดยทั่วไปแก้ไขข้อผิดพลาดได้สําเร็จว่าคําขอจะถูกแบนในฟังก์ชันส่วนใหญ่'''
dl7='''업데이트 로그:
버전 0.0.0
첫 번째 버전
기본 기능: 사용자의 닉네임을 조회합니다. 비디오 이름을 문의하십시오. 열의 이름을 조회합니다. 오디오 이름 조회(첫 번째 기능만 액세스 가능)
버전 0.1.0
대부분의 기능이 기본적으로 개선되어 사용자가 계정 정보를 조회할 수 있습니다.
오디오 조회가 제대로 실행되지 않기 때문에 기능이 일시적으로 제거되었습니다.
버전 0.1.1
기능 선택 버그 수정
'프로그램 정보' 사이트에 공지 추가
버전 0.2.0
프로그램의 일부 결함 수정
사용자가 비디오, 열 및 프로그램을 조회할 때 직접 번호를 입력할 수 있도록 했습니다.
Func1과 Func6 결합
Func1에 부활절 달걀이 추가되었습니다.
버전 0.2.6
사용자가 동영상 정보를 조회할 수 있도록 설정
알려진 문제:
일부 프로그램의 비디오 번호를 조회할 때 제목이 완전히 표시되지 않던 문제 (수정)
버전 0.3.0
사용자가 칼럼 정보를 조회할 수 있도록 설정
Func3에서 간혹 BVID가 부적절하게 표시되던 버그를 수정했습니다.
버전 0.3.1
동영상의 탄막 조회 기능 추가
동영상 도입부에 'n'이 예기치 않게 나타나는 버그를 수정했습니다.
버전 0.3.2
코드 단순화
프로그램의 영상번호 입력 시 제목이 완전히 보이지 않던 버그 수정
버전 0.3.5
프로그램 조회는 2개 파트로 나뉘어 사용자가 SSID 또는 MDID를 사용할 수 있도록 했습니다. 그럼에도 불구하고 EPID는 아직 지원되지 않습니다
버전 0.4.0
Func1에 일부 정보 추가 (API가 하나 더 인용됨)
버전 0.4.4
프로그램 조회 시 에러 정보가 반환되던 버그 수정
라이브 스트리밍 룸 조회 기능 추가
알려진 문제:
라이브 스트리밍 룸을 문의할 때 요청이 확실히 금지됨(오류 코드 -412 반환)(v0.9.96에서 다른 API를 인용한 후 수정됨)
버전 0.4.5
프로그램이 시작되면 플러그인이 제대로 설치되었는지 자동으로 확인합니다. 그렇지 않은 경우 알림이 표시됩니다
버전 0.5.0
영상 소개가 정상적으로 보이지 않던 버그 수정
버전 0.5.1
최신 업데이트가 맨 아래에 오도록 업데이트 로그의 순서를 조정했습니다.
버전 0.5.2
명령줄 모드에서 플러그인 검사 텍스트를 볼 수 없는 버그가 수정되었습니다.
버전 0.5.3
프로그램이 시작될 때 날짜와 시간이 표시됩니다.
버전 0.5.6
다국어 기능 추가. 또한 홈페이지와 Func1에 영어가 추가되었습니다.
알려진 문제:
AttributeError는 기능을 비활성화 한 Func2를 사용할 때 절대적으로 발생합니다 (수정되지 않았으며 v0.8.6에서 다른 기능으로 대체되었습니다).
버전 0.5.7
Func1에서 모호한 영어 텍스트 수정
Func2에 영어 추가 (그러나 쓸모가 없었습니다)
버전 0.5.8
Func2 및 Func3은 "ID 시작 부분에 AV 또는 BV가 없으면 AVID로 처리됩니다"라고 알려줍니다.
Func3에 부분적으로 영어 추가
버전 0.6.0
Func3에 완전히 추가된 영어
버전 0.6.2
Func4에 완전히 추가된 영어
링크를 쉽게 열 수 있도록 Func3 및 Func4에 링크가 표시됩니다.
버전 0.6.3
Func1에 계정 수준 추가
Func1에서 UID0 입력 후 크래시가 발생하는 버그 수정
버전 0.6.5
Func5에 영어 추가
"About this program" 사이트에 영어 전체 추가
버전 0.6.8
업데이트 로그에 영어 추가 (당시 개발자 자신의 실력으로 기계 번역을 직접 사용함)
버전 0.7.0
func1에 계정 로그인 추가
특정 UID를 조회할 때 오류가 발생하는 버그를 수정했습니다.
Func2를 일시적으로 제거했습니다.
Func6에 영어 추가
버전 0.7.3
Func5, Func6에서 특정 프로그램 조회 시 오류가 발생하는 버그 수정
버전 0.7.5
Func8이 완전히 개선되어 이제 사용할 수 있습니다.
버전 0.7.6
Func7에 영어 추가
버전 0.7.7
Func1, Func2 및 "About this program" 사이트에 중국어 번체 추가
알려진 문제:
중국어 번체가 추가되지 않은 함수에서 텍스트가 제대로 표시되지 않았습니다. 언어가 완전히 추가 된 후에 수정됩니다. 또는 지금 일시적으로 다른 언어를 사용할 수 있습니다
버전 0.7.9
Func3, Func4, Func8에 중국어 번체 추가
계정 표시에 "n"이 예기치 않게 나타나는 버그를 수정했습니다.
버전 0.8.0
Func5에 중국어 번체 추가
언어 변경 시 중국어 번체를 선택한 후 창이 무한히 깜박이는 버그를 수정했습니다.
버전 0.8.2
Func6에 중국어 번체 추가
Func7에서 요청이 금지되었을 때 창이 무한히 깜박이는 버그가 수정되었습니다.
버전 0.8.3
Bilibili의 최근 활동에 따르면 "1일 추가" 텍스트에 다국어를 추가했습니다
버전 0.8.4
계정 정보를 조회할 때 실질적인 기호가 표시되지 않습니다.
버전 0.8.5
우리 프로그램의 그래픽화로 인해 다국어 기능이 일시적으로 삭제되었습니다(v0.9.98 Pre6에서 다시 제공됨).
코드를 크게 단순화했습니다.
알려진 문제:
요청은 Func1에서 확실히 금지됩니다. 그러나 최근 문의에 따르면 API가 이미 만료되었습니다. 이 문제를 해결하기 위해 향후 다른 API가 인용될 예정입니다(v0.9.91에서 수정됨).
버전 0.8.6
닉네임 사용 가능 여부를 확인하는 Func2 기능 추가 (닉네임이 사용 중이거나 합법적인지 확인)
버전 0.9.0
프로그램의 그래픽화가 시작되어 프로그램이 더 시각적으로 보입니다. 그러나 많은 버그가 포함될 수 있으므로 발견하면 신고할 수 있습니다!
버전 0.9.1
그래픽화가 거의 완료되었으며 일부 코드가 단순화되었습니다. 그러나 그래픽화된 인터페이스의 일부 기능은 개선되지 않았습니다.
동영상에 대한 댓글을 조회하고 동영상을 검색하는 기능을 추가했지만 지금은 미완성입니다.
버전 0.9.2
GUI를 최적화하고 쓸모없는 코드를 삭제했습니다. 작업을 단순화하기 위해 "이 프로그램 정보" 및 "Lod 업데이트" 사이트에서 "종료하려면 -1을 입력하거나 돌아가려면 -2를 입력하십시오"를 삭제했습니다.
버전 0.9.3
"취소" 버튼을 실용화한 Func1-Func4 최적화
일시적으로 제거된 부활절 달걀
버전 0.9.4
중간 버전. 버튼 인터페이스 개발을 시작하여 지금까지 Func1-Func5를 완성했습니다. 쓸모없는 코드를 삭제하고 코드를 크게 단순화했습니다.
"이 프로그램 정보" 및 "업데이트 로그"에서 Func를 표시하지 마십시오.
버전 0.9.5
Func7을 제거했습니다.
코드를 크게 단순화하고 프로그램 크기를 줄였습니다.
Func8은 개별 대화 상자와 결합되어 명령 줄을 제거 할 수 있습니다.
버전 0.9.6
기본적으로 Func9 개발
BVID를 AVID로 변환하는 것으로 Func7을 추가하여 Func9의 작업을 단순화할 수 있습니다.
알려진 문제:
Func9를 사용할 때 일부 기호로 인해 오류가 발생할 수 있습니다. 우리는 그것을 해결하기 위해 노력할 것입니다. (v0.9.8에서 수정 될 수 있음)
추가 : 너무 어리석어서 Requests 플러그인이 API 소스 코드를 사전으로 직접 변환하여 작업을 단순화 할 수 있다는 것을 깨닫지 못했습니다. 이 위대한 발견은 프로그램의 엄청난 변화를 일으킬 수 있으며, 이는 코드 처리 작업을 크게 단순화 할 것입니다
주의: 이 버전은 오용이 엄격히 금지된 Jinan Xicheng Experimental High School의 Technology Festival을 위해 특별히 설계되었습니다. 오용 방지 정보는 이 버전의 프로그램에 기록됩니다. 무단 유용을 발견하면 가능한 한 빨리 QQ를 통해 연결해 주세요.
버전 0.9.7
의견 조회가 성공적으로 개발되었습니다. 일부 코드 처리 방법을 업데이트했습니다.
버전 0.9.75
일부 텍스트를 최적화했습니다.
v0.9.78 버전
프로그램 조회의 두 가지 기능과 EPID를 지원합니다. 여기에 몇 가지 정보를 추가했습니다.
버전 0.9.8
기본적으로 모든 알고리즘을 개선했습니다.
업데이트 로그가 "logabout.py"라는 개별 파일로 나뉘었습니다.
AVID를 BVID로 변환하는 기능 추가
로깅 기능 개발 시작
v0.9.81 버전
전공: 벌목이 성공적으로 개발되어 앞으로 더 흥미로운 기능을 개발할 수 있게 되었습니다
v0.9.85 버전
동영상 검색 기능 추가 및 로깅 프로세스 최적화
버전 0.9.9
v1.0.0 이전의 최종 버전이 나옵니다!
개발 예정인 엄청난 기능을 추가했습니다. 이러한 기능은 v1.0.0에서 완전히 개발되어 테스트를 통과할 것으로 예상됩니다
오디오 인콰이어링 개발 성공
v0.9.91 버전
모든 기능에서 반복되는 창 제거(순수 명령줄 버전의 잔재)
사용자 정보 조회 기능에서 새로운 API를 인용하여 복구할 수 있습니다.
문의 유저의 이스터 에그를 회수하여 "UsersEgg.py"에 넣었습니다.
버전 0.9.94
동영상의 추천 목록 가져오기 기능 개발 성공(매번 다를 수 있으니 발견 시 혼동하지 마세요)
비디오 조회에 지속 시간 추가
v0.9.96 버전
라이브 스트리밍 방 ID 조회 기능 개발 성공
v0.9.97 버전
버튼의 시작 부분에있는 숫자를 삭제하고 Func * (순수 명령 줄 버전의 남은 부분)로 함수 이름을 지정하는 것을 중지했습니다.
v0.9.98 버전
엄청난 기능을 계속 추가하고 개발을 진행하십시오.
다국어가 반환되고 언어 텍스트의 일부가 새로운 "foreign.py"에 배치됩니다.
이제부터 Pre* 버전 번호가 추가됩니다.
v0.9.98 2단계 이전
리틀 다크 하우스의 계정 차단 발표를 문의할 때 html 기호는 처리하기가 너무 귀찮았습니다. 따라서 함수를 제거했습니다.
v0.9.98 3 이전 버전
대부분의 함수에서 일반 텍스트는 텍스트 상자로 이동하여 사용자가 텍스트를 복사할 수 있도록 했습니다
v0.9.98 4 이전 버전
계정의 실시간 팬 수 보기 기능을 추가하여 사용자가 새로 온 연예인의 팬 변화를 볼 수 있습니다!
제목의 글꼴 크기를 트리밍했습니다.
기능 개발 텍스트에 공지 추가
v0.9.98 5 이전 버전
영어, 중국어 번체, 일본어, 독일어, 프랑스어, 베트남어 텍스트를 소량의 기능으로 테스트 시작
금지된 미개발 기능
주의: Bilibili 위험 제어 시스템으로 인해 로깅을 포함한 대부분의 기능을 사용할 수 없습니다. 향후 버전에는 수정 사항이 포함될 수 있습니다(확실하지 않지만 v0.9.98 Pre7에서 성공적으로 수정되었습니다).
v0.9.98 6 이전 버전
소량의 기능에서 태국어 테스트 시작
언어 변경 사이트의 첫 번째 줄을 변경하여 해당 언어의 텍스트를 표시할 수 있도록 했습니다.
업데이트 로그에서 "모드"를 "Func"로 수정했습니다.
v0.9.98 7 이전 버전
일부 언어의 텍스트 글꼴을 "HarmonyOS Sans" 시리즈(Pyglet 필요)로 변환했지만 태국어, 한국어, 암하라어, 아르메니아어와 같은 일부 특정 언어의 경우 해당 Windows 기본 글꼴을 계속 사용합니다(예: 한국어는 "맑은 고딕" 사용)
기본적으로 대부분의 기능에서 요청이 금지되는 버그를 성공적으로 수정했습니다.'''
dl8='''Журнал обновлений:
Версия 0.0.0
Первая версия
Основные функции: Узнать никнейм пользователя; поинтересоваться названием видео; запрашивать название столбца; запрашивать имя аудио (доступна только первая функция)
Версия 0.1.0
Большинство функций были в основном улучшены и позволили пользователям запрашивать информацию об учетных записях.
В связи с тем, что Audio inquiring не может работать должным образом, функция была временно удалена.
Версия 0.1.1
Исправлена ошибка выбора функций
Добавлено уведомление на сайте «О программе»
Версия 0.2.0
Исправлены некоторые ошибки в работе программы
Добавлена возможность прямого ввода чисел при запросе видео, колонок и программ
Комбинированный Func1 с Func6
Добавлено пасхальное яйцо в func1
Версия 0.2.6
Пользователям предоставлена возможность запрашивать информацию о видео
Известные проблемы:
При запросе номеров видео некоторых программ заголовок отображался не полностью (исправлено)
Версия 0.3.0
Пользователям предоставлена возможность запрашивать информацию о столбце
Исправлена ошибка, из-за которой иногда BVID некорректно отображался в Func3
Версия 0.3.1
Добавлена функция запроса даммаку видео
Исправлена ошибка, из-за которой 'n' неожиданно появлялось во вступлении к видео
Версия 0.3.2
Упрощенный код
Исправлена ошибка, из-за которой заголовок не мог отображаться полностью при вводе номера видео программы
Версия 0.3.5
Запрос программы был разделен на 2 части, что позволило пользователям использовать SSID или MDID. Тем не менее, EPID пока не поддерживается
Версия 0.4.0
Добавление некоторой информации в Func1 (был процитирован еще один API)
Версия 0.4.4
Исправлена ошибка, из-за которой при запросе программы возвращалась информация об ошибке
Добавлена функция запроса комнаты для прямой трансляции
Известные проблемы:
Запрос определенно блокировался при запросе комнаты прямой трансляции (возвращая код ошибки -412) (исправлено после ссылки на другой API в v0.9.96)
Версия 0.4.5
При запуске программа автоматически проверит, правильно ли установлен плагин. В противном случае отобразится уведомление
Версия 0.5.0
Исправлена ошибка, из-за которой вступление к видео не отображалось нормально
Версия 0.5.1
Изменен порядок журнала обновлений, чтобы последнее обновление помещалось внизу.
Версия 0.5.2
Исправлена ошибка, из-за которой текст проверки плагина не отображался в режиме командной строки
Версия 0.5.3
Дата и время будут отображаться при запуске программы
Версия 0.5.6
Добавлена функция мультиязычности. Кроме того, английский язык был добавлен в Homepage и Func1
Известные проблемы:
AttributeError обязательно возникала при использовании Func2, что отключало функцию (не исправлено, и она была заменена другой функцией в v0.8.6)
Версия 0.5.7
Исправление неоднозначного английского текста в Func1
Добавление английского языка в Func2 (но это было бесполезно)
Версия 0.5.8
Func2 и Func3 будут напоминать "Без AV или BV в начале идентификатора, он будет рассматриваться как AVID"
Частично добавлен английский язык в Func3
Версия 0.6.0
Полностью добавлен английский язык в Func3
Версия 0.6.2
Полностью добавлен английский язык в Func4
Ссылка будет отображаться в Func3 и Func4 для облегчения открытия ссылок
Версия 0.6.3
Добавлен уровень аккаунта в Func1
Исправлена ошибка, из-за которой программа вылетала после ввода UID0 в Func1
Версия 0.6.5
Добавлен английский язык в Func5
Полностью добавлен английский язык на сайт "Об этой программе"
Версия 0.6.8
Добавлен английский язык в журнал обновлений (в то время машинный перевод использовался напрямую из-за собственных навыков разработчика)
Версия 0.7.0
Добавлены учетные записи в func1
Исправлена ошибка, из-за которой возникала ошибка при запросе определенного UID
Временно удален Func2
Добавлен английский язык в Func6
Версия 0.7.3
Исправлена ошибка, из-за которой возникала ошибка при запросе некоторых программ в Func5 и Func6
Версия 0.7.5
Func8 был полностью улучшен, и теперь его можно использовать
Версия 0.7.6
Добавлен английский язык в Func7
Версия 0.7.7
Добавлен традиционный китайский язык в Func1, Func2 и на сайте "Об этой программе"
Известные проблемы:
Текст не отображался должным образом в функциях, где не был добавлен традиционный китайский. Это будет исправлено после того, как язык будет полностью добавлен. В качестве альтернативы вы можете временно использовать другой язык
Версия 0.7.9
Добавлен традиционный китайский язык в func3, func4, func8
Исправлена ошибка, из-за которой "n" неожиданно появлялся в знаке аккаунта
Версия 0.8.0
Добавлен традиционный китайский язык в func5
Исправлена ошибка, из-за которой окно бесконечно мигало после выбора традиционного китайского языка при смене языка.
Версия 0.8.2
Добавлен традиционный китайский язык в func6
Исправлена ошибка, из-за которой окно бесконечно мигало при бане запроса в Func7
Версия 0.8.3
В соответствии с недавними событиями в Bilibili, мы добавили мультиязычность для текста "Добавлен один день"
Версия 0.8.4
Существенные символы не будут отображаться при запросе информации об учетной записи
Версия 0.8.5
В связи с грядущей графизацией нашей программы, была временно удалена многоязычная функция (снова появилась в v0.9.98 Pre6)
Значительно упростил код
Известные проблемы:
Запрос определенно был бы забанен в Func1. Однако, согласно нашему недавнему запросу, срок действия его API уже истек. В будущем будет использован другой API для исправления этой проблемы (исправлено в версии 0.9.91)
Версия 0.8.6
Добавлена функция Func2 проверки того, может ли никнейм быть использован (Проверка, занят ли никнейм или легален)
Версия 0.9.0
Началась графизация программы, что сделает программу более наглядной. Тем не менее, многие ошибки могут содержаться, вы можете сообщить нам, если обнаружите их!
Версия 0.9.1
Graphicalize почти завершена, как и упрощение некоторого кода. Тем не менее, мы не улучшили некоторые функции графического интерфейса.
Добавлена функция запрашивающих комментариев к видео и поиска видео, но теперь они не закончены.
Версия 0.9.2
Улучшен оптимизированный графический интерфейс, а также удален некоторый бесполезный код. Удалено "Введите -1 для выхода или -2 для возврата" на сайтах "Об этой программе" и "Обновить LOD" с целью упрощения работы
Версия 0.9.3
Оптимизирован Func1-Func4, что дало кнопке "Отмена" практическое применение
Временно удалены пасхальные яйца
Версия 0.9.4
Средний вариант. Приступили к разработке кнопочного интерфейса, и на данный момент мы закончили Func1-Func5. Удалили бесполезный код и значительно упростили код
Перестаньте отмечать Func в "Об этой программе" и "Журнале обновлений"
Версия 0.9.5
Удален func7
Значительно упростили код и уменьшили размер программы
Func8 был совмещен с индивидуальным диалоговым окном, включенным для избавления от командной строки
Версия 0.9.6
В основном разрабатывал Func9
Добавлен Func7 в качестве преобразования BVID в AVID, что может упростить работу в Func9
Известные проблемы:
При использовании Func9 могут возникать ошибки, которые могут быть вызваны некоторыми символами в нем. Мы будем предпринимать попытки решить эту проблему. (Может быть исправлено в версии 0.9.8)
Дополнительно: Я был настолько глуп, что мы не поняли, что плагин Requests может напрямую преобразовывать исходный код api в словарь для упрощения операции. Это великое открытие может повлечь за собой колоссальное изменение программы, которое в значительной степени упростит работу по обработке кода
Примечание: Эта версия специально разработана для Фестиваля технологий экспериментальной средней школы Цзинань Сичэн, которую строго запрещено незаконно присваивать. В этой версии в программу будет записана информация, предотвращающая незаконное присвоение. Если вы обнаружите несанкционированное незаконное присвоение, свяжитесь со мной через QQ как можно скорее.
Версия 0.9.7
Успешно разработана система запроса комментариев. Обновлены некоторые методы обработки кода.
Версия 0.9.75
Оптимизирован текст
Версия 0.9.78
Сочетает в себе две функции: запрос программ и поддержку EPID. Добавил в него некоторую информацию.
Версия 0.9.8
В принципе, улучшены все алгоритмы
Журнал обновлений был разделен на отдельный файл с именем "logabout.py"
Добавлена функция конвертации AVID в BVID
Начать разработку функции логирования
Версия 0.9.81
Майор: Логирование было успешно разработано, что позволило нам в будущем разработать более интересные функции
Версия 0.9.85
Добавлена функция поиска видео и оптимизирован процесс логирования
Версия 0.9.9
Выходит финальная версия перед v1.0.0!
Добавлены потрясающие функции, которые вот-вот будут разработаны. Предполагается, что эти функции будут полностью разработаны и пройдут тестирование в версии 1.0.0
Успешно разработанная аудио-опросная система
Версия 0.9.91
Удалены повторяющиеся окна во всех функциях (что было остатком чисто командных версий)
Упомянул новый API в функции запроса информации о пользователе, включив который для восстановления
Найдено пасхальное яйцо Вопрошающих пользователей, которое было помещено в "UsersEgg.py"
Версия 0.9.94
Успешно разработали функцию получения списка рекомендаций видео (который каждый раз будет разным, так что не смущайтесь, когда обнаружите это)
Добавлена продолжительность видеозапроса
Версия 0.9.96
Успешно разработана функция запроса идентификатора комнаты для прямой трансляции
Версия 0.9.97
Удален номер в начале кнопки и перестали именовать функции с помощью Func* (который является остатком чисто командных версий)
Версия 0.9.98
Продолжайте добавлять потрясающие функции и приступайте к разработке
Мультиязычность вернется, и части языкового текста будут помещены в новые "foreign.py"
С этого момента будет добавлен номер версии Pre*
v0.9.98 Pre2
Символ html в запросе объявления о блокировке учетной записи Little dark house был слишком надоедлив, чтобы иметь с ним дело. Поэтому мы удалили эту функцию.
v0.9.98 Pre3
Обычный текст в большинстве функций был смещен в текстовое поле, что позволяло пользователям копировать текст
v0.9.98 Pre4
Добавлена функция просмотра количества поклонников аккаунта в режиме реального времени, позволяющая пользователям видеть смену поклонников новоиспеченных знаменитостей!
Обрезан размер шрифта заголовка
Добавлено примечание в текст разрабатываемых функций
v0.9.98 Pre5
Начал тестировать английский, традиционный китайский, японский, немецкий, французский, вьетнамский текст в небольшом количестве функций
Запрещенные неразработанные функции
Примечание: Из-за системы контроля рисков Bilibili большинство функций, включая ведение журнала, были недоступны. Будущие версии могут содержать исправления (Я не уверен, но в v0.9.98 Pre7 это было успешно исправлено).
v0.9.98 Pre6
Начал тестировать тайский язык в небольшом количестве функций
Изменена первая строка сайта со сменой языка, при включении которой отображается текст соответствующего языка
Исправлено "Mode" на "Func" в журнале обновлений
v0.9.98 Pre7
Преобразованы шрифты текста на некоторых языках в серию "HarmonyOS Sans" (требуется Pyglet), но для некоторых определенных языков, таких как тайский, корейский, амхарский, армянский, они по-прежнему будут использовать соответствующие шрифты Windows по умолчанию (например, корейский использует "Malgun Gothic")
В основном успешно исправлена ошибка, из-за которой запросы будут баниться в большинстве функций'''
dl9='''Nhật ký cập nhật:
v0.0.0
Phiên bản đầu tiên
Các chức năng cơ bản: Hỏi biệt danh của người dùng; hỏi tên của video; hỏi tên cột; Hỏi tên của âm thanh (chỉ có thể truy cập chức năng đầu tiên)
v0.1.0
Hầu hết các chức năng đã được cải thiện cơ bản và cho phép người dùng tìm hiểu thông tin của tài khoản.
Do thực tế là Audio inquiring không thể chạy đúng cách, chức năng này đã tạm thời bị xóa.
v0.1.1
Đã khắc phục lỗi (bug) về việc chọn chức năng
Đã thêm thông báo trong trang web 'Giới thiệu về chương trình'
v0.2.0
Sửa một số lỗi trong chương trình
Cho phép người dùng nhập trực tiếp số khi hỏi video, cột và chương trình
Kết hợp Func1 với Func6
Đã thêm trứng Phục sinh vào Func1
v0.2.6
Cho phép người dùng hỏi thông tin của video
Các vấn đề đã biết:
Khi hỏi số video của một số chương trình, tiêu đề không thể được hiển thị hoàn toàn (cố định)
v0.3.0
Cho phép người dùng hỏi thông tin của một cột
Đã sửa lỗi mà đôi khi BVID được hiển thị không đúng trong Func3
v0.3.1
Đã thêm chức năng hỏi danmaku của video
Đã khắc phục lỗi 'n' bất ngờ xuất hiện trong phần giới thiệu video
v0.3.2
Đơn giản hóa mã
Đã khắc phục lỗi tiêu đề không thể hiển thị hoàn toàn khi nhập số video của chương trình
v0.3.5
Yêu cầu chương trình được chia thành 2 phần, cho phép người dùng sử dụng SSID hoặc MDID. Tuy nhiên, EPID chưa được hỗ trợ
v0.4.0
Thêm một số thông tin trong Func1 (thêm một API đã được trích dẫn)
v0.4.4
Đã khắc phục lỗi (bug) về thông tin lỗi được trả về khi hỏi một chương trình
Đã thêm chức năng hỏi phòng phát trực tiếp
Các vấn đề đã biết:
Yêu cầu chắc chắn sẽ bị cấm khi yêu cầu phòng phát trực tiếp (trả về mã lỗi -412) (đã sửa sau khi trích dẫn một API khác trong v0.9.96)
v0.4.5
Khi chương trình được khởi động, nó sẽ tự động kiểm tra xem trình cắm đã được cài đặt đúng cách chưa. Nếu không, một thông báo sẽ được hiển thị
v0.5.0
Đã khắc phục lỗi (bug) về việc giới thiệu video không thể hiển thị bình thường
v0.5.1
Điều chỉnh thứ tự nhật ký cập nhật để đặt bản cập nhật mới nhất ở dưới cùng
v0.5.2
Đã khắc phục lỗi không thể nhìn thấy văn bản kiểm tra trình cắm trong chế độ dòng lệnh
v0.5.3
Ngày và giờ sẽ được hiển thị khi chương trình bắt đầu
v0.5.6
Đã thêm chức năng đa ngôn ngữ. Bên cạnh đó, tiếng Anh đã được thêm vào Homepage và Func1
Các vấn đề đã biết:
AttributeError sẽ hoàn toàn xảy ra khi sử dụng Func2, vô hiệu hóa chức năng (không cố định và nó đã được thay thế bằng một chức năng khác trong v0.8.6)
v0.5.7
Sửa văn bản tiếng Anh không rõ ràng trong Func1
Thêm tiếng Anh trong Func2 (nhưng nó vô dụng)
v0.5.8
Func2 và Func3 sẽ nhắc nhở "Nếu không có AV hoặc BV ở đầu ID, nó sẽ được coi là AVID"
Thêm một phần tiếng Anh trong Func3
v0.6.0
Hoàn toàn thêm tiếng Anh trong Func3
v0.6.2
Hoàn toàn thêm tiếng Anh trong Func4
Liên kết sẽ được hiển thị trong Func3 và Func4 để tạo điều kiện mở các liên kết
v0.6.3
Đã thêm cấp tài khoản trong Func1
Đã khắc phục lỗi chương trình sẽ gặp sự cố sau khi nhập UID0 vào Func1
v0.6.5
Đã thêm tiếng Anh trong Func5
Hoàn toàn thêm tiếng Anh trong trang web "Giới thiệu về chương trình này"
v0.6.8
Đã thêm tiếng Anh vào nhật ký Cập nhật (tại thời điểm đó, dịch máy được sử dụng trực tiếp do kỹ năng riêng của nhà phát triển)
v0.7.0
Đã thêm dấu hiệu tài khoản trong func1
Đã khắc phục lỗi lỗi xảy ra khi hỏi một số UID nhất định
Tạm thời gỡ bỏ Func2
Đã thêm tiếng Anh trong Func6
v0.7.3
Đã khắc phục lỗi lỗi xảy ra khi hỏi một số chương trình nhất định trong Func5 và Func6
v0.7.5
Func8 đã được cải thiện hoàn toàn, có thể sử dụng ngay bây giờ
v0.7.6
Đã thêm tiếng Anh trong Func7
v0.7.7
Đã thêm tiếng Trung phồn thể trong trang web Func1, Func2 và "Giới thiệu về chương trình này"
Các vấn đề đã biết:
Văn bản sẽ không được hiển thị đúng trong các chức năng mà tiếng Trung phồn thể không được thêm vào. Nó sẽ được sửa sau khi ngôn ngữ được thêm hoàn toàn. Thay vào đó, bạn có thể tạm thời sử dụng một ngôn ngữ khác ngay bây giờ
v0.7.9
Đã thêm tiếng Trung phồn thể trong Func3, Func4, Func8
Đã khắc phục lỗi (bug) về việc "n" bất ngờ xuất hiện trong dấu hiệu của tài khoản
v0.8.0
Đã thêm tiếng Trung phồn thể trong Func5
Đã khắc phục lỗi mà cửa sổ sẽ nhấp nháy vô hạn sau khi chọn Tiếng Trung phồn thể khi thay đổi ngôn ngữ
v0.8.2
Đã thêm tiếng Trung phồn thể trong Func6
Đã sửa lỗi cửa sổ sẽ nhấp nháy vô hạn khi yêu cầu bị cấm trong Func7
v0.8.3
Theo các hoạt động gần đây trong Bilibili, chúng tôi đã thêm đa ngôn ngữ cho văn bản "Đã thêm một ngày"
v0.8.4
Các biểu tượng đáng kể sẽ không được hiển thị khi hỏi thông tin của tài khoản
v0.8.5
Do đồ họa hóa sắp tới của chương trình của chúng tôi, chức năng đa ngôn ngữ đã tạm thời bị xóa (đã trở lại trong v0.9.98 Pre6)
Đơn giản hóa mã đến một mức độ lớn
Các vấn đề đã biết:
Yêu cầu chắc chắn sẽ bị cấm trong Func1. Tuy nhiên, theo yêu cầu gần đây của chúng tôi, API của nó đã hết hạn. Một API khác sẽ được trích dẫn trong tương lai để khắc phục sự cố này (đã sửa trong v0.9.91)
v0.8.6
Đã thêm chức năng như Func2 để kiểm tra xem biệt danh có thể được sử dụng hay không (Kiểm tra xem biệt danh đã bị chiếm dụng hay hợp pháp)
v0.9.0
Đồ họa hóa của chương trình đã bắt đầu, điều này sẽ làm cho chương trình trực quan hơn. Tuy nhiên, nhiều lỗi có thể được chứa, bạn có thể báo cáo cho chúng tôi nếu bạn tìm thấy chúng!
v0.9.1
Graphicalize gần như đã được hoàn thành, cũng như đơn giản hóa một số mã. Tuy nhiên, chúng tôi đã không cải thiện một số chức năng của giao diện đồ họa hóa.
Đã thêm chức năng yêu cầu nhận xét của video và tìm kiếm video, nhưng bây giờ chúng vẫn chưa hoàn thành.
v0.9.2
GUI được tối ưu hóa tốt hơn cũng như xóa một số mã vô dụng. Đã xóa "Đầu vào -1 để thoát hoặc -2 để quay lại" trong "Giới thiệu về chương trình này" và "Cập nhật Lod" các trang web để đơn giản hóa hoạt động
v0.9.3
Tối ưu hóa Func1-Func4, đã cho nút "Hủy" một cách sử dụng thực tế
Tạm thời loại bỏ trứng Phục sinh
v0.9.4
Phiên bản giữa. Bắt đầu phát triển giao diện nút, và chúng tôi đã hoàn thành Func1-Func5 cho đến bây giờ. Xóa mã vô dụng và đơn giản hóa mã đến một mức độ lớn
Ngừng đánh dấu Func trong "Giới thiệu về chương trình này" và "Cập nhật nhật ký"
v0.9.5
Đã xóa Func7
Đơn giản hóa rất nhiều mã và giảm kích thước của chương trình
Func8 được kết hợp với một hộp thoại riêng lẻ, cho phép loại bỏ dòng lệnh
v0.9.6
Cơ bản phát triển Func9
Đã thêm Func7 khi chuyển đổi BVID sang AVID, có thể đơn giản hóa hoạt động trong Func9
Các vấn đề đã biết:
Lỗi có thể xảy ra khi sử dụng Func9, có thể do một số ký hiệu trong đó gây ra. Chúng tôi sẽ nỗ lực để giải quyết nó. (Có thể được sửa trong v0.9.8)
Bổ sung: Tôi đã rất ngu ngốc mà chúng tôi không nhận ra rằng Requests plug-in có thể trực tiếp chuyển đổi mã nguồn api sang từ điển để đơn giản hóa hoạt động. Khám phá vĩ đại này có thể gây ra một sự thay đổi to lớn của chương trình, điều này sẽ đơn giản hóa phần lớn hoạt động xử lý mã
Lưu ý: Phiên bản này được thiết kế đặc biệt cho Lễ hội Công nghệ của Trường Trung học Thực nghiệm Tế Nam Tây Thành, bị nghiêm cấm chiếm đoạt. Thông tin ngăn chặn chiếm đoạt sẽ được ghi vào chương trình trong phiên bản này. Nếu bạn phát hiện ra hành vi chiếm đoạt trái phép, hãy kết nối với tôi thông qua QQ càng sớm càng tốt.
v0.9.7
Yêu cầu bình luận đã được phát triển thành công. Cập nhật một số phương pháp xử lý mã.
v0.9.75
Tối ưu hóa một số văn bản
v0.9.78
Kết hợp hai chức năng tìm hiểu chương trình và EPID được hỗ trợ. Đã thêm một số thông tin trong đó.
v0.9.8
Về cơ bản cải thiện tất cả các thuật toán
Nhật ký cập nhật được chia thành một tệp riêng lẻ có tên "logabout.py"
Đã thêm chức năng chuyển đổi AVID sang BVID
Bắt đầu phát triển chức năng ghi nhật ký
v0.9.81
Thiếu tá: Khai thác gỗ đã được phát triển thành công, cho phép chúng tôi phát triển nhiều chức năng thú vị hơn trong tương lai
v0.9.85
Đã thêm chức năng tìm kiếm video và tối ưu hóa quá trình ghi nhật ký
v0.9.9
Phiên bản cuối cùng trước khi v1.0.0 đến!
Đã thêm các chức năng to lớn sắp được phát triển. Người ta ước tính rằng các chức năng này sẽ được phát triển hoàn toàn và vượt qua bài kiểm tra trong v1.0.0
Phát triển thành công yêu cầu âm thanh
v0.9.91
Loại bỏ các cửa sổ lặp đi lặp lại trong tất cả các chức năng (đó là phần còn lại của các phiên bản dòng lệnh thuần túy)
Trích dẫn một API mới trong chức năng Truy vấn thông tin người dùng, cho phép khôi phục
Thu hồi quả trứng Phục sinh của người dùng điều tra, huýt sáo được đưa vào "UsersEgg.py"
v0.9.94
Phát triển thành công chức năng Nhận danh sách đề xuất của video (sẽ khác nhau mỗi lần, vì vậy đừng nhầm lẫn khi bạn phát hiện ra điều đó)
Đã thêm thời lượng trong yêu cầu video
v0.9.96
Phát triển thành công chức năng hỏi ID phòng phát trực tiếp
v0.9.97
Xóa số ở đầu nút và ngừng đặt tên các hàm bằng Func * (là alse còn sót lại của các phiên bản dòng lệnh thuần túy)
v0.9.98
Tiếp tục bổ sung các chức năng to lớn và tiến hành phát triển
Đa ngôn ngữ sẽ trở lại và các phần của văn bản ngôn ngữ được đưa vào "foreign.py" mới
Số phiên bản pre* sẽ được thêm vào từ đây
v0.9.98 Trước 2
Ký hiệu html trong việc hỏi thông báo cấm tài khoản của Little dark house quá bận tâm để đối phó. Do đó, chúng tôi đã loại bỏ chức năng.
v0.9.98 Pre3
Văn bản bình thường trong hầu hết các chức năng đã được chuyển vào hộp văn bản, cho phép người dùng sao chép văn bản
v0.9.98 Trước 4
Đã thêm chức năng Xem số lượng người hâm mộ theo thời gian thực của một tài khoản, cho phép người dùng xem sự thay đổi của người hâm mộ của những người nổi tiếng mới đến!
Cắt tỉa kích thước phông chữ của tiêu đề
Đã thêm thông báo trong văn bản của các chức năng đang phát triển
v0.9.98 Pre5
Bắt đầu thử nghiệm văn bản tiếng Anh, tiếng Trung phồn thể, tiếng Nhật, tiếng Đức, tiếng Pháp, tiếng Việt với một số lượng nhỏ các chức năng
Các chức năng chưa phát triển bị cấm
Lưu ý: Do hệ thống kiểm soát rủi ro của Bilibili, hầu hết các chức năng không khả dụng bao gồm cả ghi nhật ký. Các phiên bản trong tương lai có thể chứa các bản sửa lỗi (Tôi không chắc, nhưng trong v0.9.98 Pre7, nó đã được sửa thành công).
v0.9.98 Pre6
Bắt đầu thử nghiệm tiếng Thái trong một số lượng nhỏ các chức năng
Thay đổi dòng đầu tiên của trang web thay đổi ngôn ngữ, cho phép hiển thị văn bản của ngôn ngữ tương ứng
Sửa "Chế độ" thành "Func" trong nhật ký Cập nhật
v0.9.98 Pre7
Chuyển đổi phông chữ của văn bản trong một số ngôn ngữ thành Dòng "HarmonyOS Sans" (yêu cầu Pyglet), nhưng đối với một số ngôn ngữ nhất định như tiếng Thái, tiếng Hàn, tiếng Amharic, tiếng Armenia, chúng vẫn sẽ sử dụng phông chữ mặc định của Windows tương ứng (ví dụ: tiếng Hàn sử dụng "Malgun Gothic")
Về cơ bản đã sửa lỗi thành công rằng các yêu cầu sẽ bị cấm trong hầu hết các chức năng
'''
if __name__=='__main__':
    import time
    print('请运行名为“TH_Bilibili_Toolbox”的主程序，本页面将于5秒后关闭。\nPlease run the main program named "TH_Bilibili_Toolbox". This page will close in 5 seconds.')
    time.sleep(5)