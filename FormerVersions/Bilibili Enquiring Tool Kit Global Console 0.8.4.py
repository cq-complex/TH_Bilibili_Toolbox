import os
import datetime
excerr=0
try:
    from pip._internal import main
except Exception:
    excerr=1
#i=os.system("cls")
mp1='1:查询用户信息\n2:紧急公告\n3:查询视频信息（AV号和BV号互转选我）\n\
4:查询专栏信息\n5:查询番剧信息(ss)\n6:查询番剧信息(md)\n7:查询用户直播间\n\
8:获取APP首页壁纸\n9:关于此程序\n10:更新日志\n11:更改语言\n0:退出'
mp2='1:Inquiring users\' info\n2:Emergency Announcement\n\
3:Inquiring videos\' info (Choose me if you need to conversion AV ID to BV ID)\n\
4:Inquiring columns\'(passages\') info\n5:Inquiring programs\' info (ss)\n\
6:Inquiring programs\' info (md)\n7:Inquiring users\' live streaming room\n\
8:Getting APP home wallpapers\n9:About this program\n10:Update log\n\
11:Change language\n0:Exit'
mp3='1:查詢用戶信息\n2:\n3:查詢視頻信息（AV號和BV號互轉選我）\n\
4:查詢專欄信息\n5:查詢番劇信息(ss)\n6:查詢番劇信息(md)\n7:查詢用戶直播間\n\
8:獲取APP首頁壁紙\n9:關於此程序\n10:更新日志\n11:更改語言\n0:退出'
print('语言列表：')
print('1.简体中文')
print('2.English')
print('3.繁體中文')
lang=input('请输入语言代码（默认为1.中文）')
if lang=='':
    lang='1'
while lang!='1' and lang!='2' and lang!='3':
    #i=os.system("cls")
    print('输入无效，请重新输入')
    print('语言列表：')
    print('1.简体中文')
    print('2.English')
    print('3.繁體中文')
    lang=input('请输入语言代码（默认为1.中文）')
lang=int(lang)
uid='-2' # 防止程序无法进入
while uid=='-2' or vid=='-2' or bid=='-2' or cid=='-2' or back=='-2' or mid=='-2':
    uid=''
    vid=''
    bid=''
    cid=''
    mid=''
    back='' # 重置数据以防止出现无限循环
    #i=os.system("cls") # 清空屏幕（仅限命令行模式）
    try:
        import requests
    except Exception:
        if lang==1:
            print('警告：未安装requests插件！即将尝试安装！')
        elif lang==2:
            print('Warning: The plugin \"requests\" isn\'t installed! About to try to install!')
        elif lang==3:
            print('警告：未安裝requests插件！即將嘗試安裝！')
        if excerr==0:
            main.main(['install', 'requests'])
        else:
            os.system('pip install requests')
    try:
        from bs4 import BeautifulSoup
    except Exception:
        if lang==1:
            print('警告：未安装BeautifulSoup4插件！即将尝试安装！')
        elif lang==2:
            print('Warning: The plugin \"BeautifulSoup4\" isn\'t installed! About to try to install!')
        elif lang==3:
            print('警告：未安裝BeautifulSoup4插件！即將嘗試安裝！')
        if excerr==0:
            main.main(['install', 'BeautifulSoup4'])
        else:
            os.system('pip install Beautifulsoup4')
    if lang==1:
        dt=datetime.datetime.now()
        print('B站查询实用工具 by Chen Qian version 0.8.4 测试版')
        print(dt.strftime('当前日期：%Y年%m月%d日 时间：%H:%M:%S 星期：%A'))
        print(mp1)
        mode=input('输入模式序号->')
    elif lang==2:
        dt=datetime.datetime.now()
        print('Bilibili inquiring useful tool by 隔壁老王ag version 0.8.3 Insider')
        print(dt.strftime('Date：%m-%d-%Y Time：%H:%M:%S Week：%A'))
        print(mp2)
        mode=input('Input mode value->')
    elif lang==3:
        dt=datetime.datetime.now()
        print('B站查詢實用工具 by 隔壁老王ag version 0.8.3 測試版')
        print(dt.strftime('當前日期：%Y年%m月%d日 時間：%H:%M:%S 星期：%A'))
        print(mp3)
        mode=input('輸入模式序號->')
    while mode!='0' and mode!='1' and mode!='2' and mode!='3' and mode!='4' \
           and mode!='5' and mode!='6' and mode!='7' and mode!='8' \
           and mode!='9' and mode!='114514' and mode!='1919810' \
           and mode!='1919' and mode!='1145141919810' \
           and mode!='10' and mode!='11': # 输入不符合条件的数据
        #i=os.system("cls")
        if lang==1:
            dt=datetime.datetime.now()
            print('数据无效，请重新输入')
            print(dt.strftime('当前日期：%Y年%m月%d日 时间：%H:%M:%S 星期：%A'))
            print(mp1)
            mode=input('输入模式序号->')
        elif lang==2:
            dt=datetime.datetime.now()
            print('Invalid value, please input again')
            print(dt.strftime('Date：%m-%d-%Y Time：%H:%M:%S Week：%A'))
            print(mp2)
            mode=input('Input mode value->')
        elif lang==3:
            dt=datetime.datetime.now()
            print('數據無效，請重新輸入')
            print(dt.strftime('當前日期：%Y年%m月%d日 時間：%H:%M:%S 星期：%A'))
            print(mp3)
            mode=input('輸入模式序號->')
    mode=int(mode)
    if mode!=0:
        if mode==1: #查询用户信息
            import requests # 添加requests模块（需要用pip安装）
            #i=os.system("cls")
            if lang==1:
                uid=input('输入B站UID，输-1退出，输-2返回->')
            elif lang==2:
                uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
            elif lang==3:
                uid=input('輸入B站UID，輸-1退出，輸-2返回->')
            while uid!='-1' and uid!='-2':
                #i=os.system("cls") # 开始运算
                from bs4 import BeautifulSoup # 添加BS4模块（需要下载安装）
                url='https://space.bilibili.com/'+uid
                try:
                    page=requests.get(url)
                except ValueError:
                    if lang==1:
                        print('您或许打开VPN了')
                        uid=input('输入B站UID，输-1退出，输-2返回->')
                        continue
                    elif lang==2:
                        print('The VPN might be turned on')
                        uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
                        continue
                    elif lang==3:
                        print('您或許打開VPN了')
                        uid=input('輸入B站UID，輸-1退出，輸-2返回->')
                        continue
                soup=BeautifulSoup(page.content,'html.parser')
                title=soup.title.text # 以前用于获取空间标题以获取用户名称，目前用于验证用户状态
                url3='http://api.bilibili.com/x/space/acc/info?mid='+uid
                page3=requests.get(url3)
                soup3=BeautifulSoup(page3.content,'html.parser')
                soup3=str(soup3)
                if title[0:3]=='出错啦' and uid!='2181444':
                    if lang==1:
                        print('<用户不存在或已注销，或是输入了非法的UID>\n')
                        uid=input('输入B站UID，输-1退出，输-2返回->')
                    elif lang==2:
                        print('<The user isn\'t existing or is logged out, or the UID is invalid>\n')
                        uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
                    elif lang==3:
                        print('<用戶不存在或已注銷，或是輸入了非法的UID>\n')
                        uid=input('輸入B站UID，輸-1退出，輸-2返回->')
                elif soup3=='{"code":-404,"message":"啥都木有","ttl":1}':
                    if lang==1:
                        print('<用户不存在或已注销，或是输入了非法的UID>\n')
                        uid=input('输入B站UID，输-1退出，输-2返回->')
                    elif lang==2:
                        print('<The user isn\'t existing or is logged out, or the UID is invalid>\n')
                        uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
                    elif lang==3:
                        print('<用戶不存在或已注銷，或是輸入了非法的UID>\n')
                        uid=input('輸入B站UID，輸-1退出，輸-2返回->')
                elif uid=='':
                    if lang==1:
                        print('<禁止为空，请重新输入>')
                        uid=input('输入B站UID，输-1退出，输-2返回->')
                    elif lang==2:
                        print('<Prohibited to be empty, please input again>')
                        uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
                    elif lang==3:
                        print('<禁止爲空，請重新輸入>')
                        uid=input('輸入B站UID，輸-1退出，輸-2返回->')
                elif str(soup3)=='{"code":-400,"message":"请求错误","ttl":1,"data":null}':
                    if lang==1:
                        print('<请求错误>\n')
                        uid=input('输入B站UID，输-1退出，输-2返回->')
                    elif lang==2:
                        print('<Request error>\n')
                        uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
                    elif lang==3:
                        print('<請求錯誤>\n')
                        uid=input('輸入B站UID，輸-1退出，輸-2返回->')
                elif str(soup3)=='{"code":-412,"message":"请求被拦截","ttl":1,"data":null}':
                    if lang==1:
                        print('<请求被拦截>，奶奶的，这也拦？\n')
                        uid=input('输入B站UID，输-1退出，输-2返回->')
                    elif lang==2:
                        print('<Request is banned>, Fxxk\n')
                        uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
                    elif lang==3:
                        print('<請求錯誤>\n')
                        uid=input('輸入B站UID，輸-1退出，輸-2返回->')
                else:
                    url3='http://api.bilibili.com/x/space/acc/info?mid='+uid
                    page3=requests.get(url3)
                    soup3=BeautifulSoup(page3.content,'html.parser')
                    soup3=str(soup3)
                    nm=soup3[soup3.index('"name":'):soup3.index('","sex"')][8:]
                    sx=soup3[soup3.index('"sex":'):soup3.index('","face"')][7:]
                    ban=soup3[soup3.index('"silence":'):soup3.index(',"coins"')][10:]
                    lv=soup3[soup3.index('"level":'):soup3.index(',"jointime"')][8:]
                    sign=soup3[soup3.index('"sign":'):soup3.index('","rank"')][8:]
                    sign=sign.replace('\\n','\n')
                    if ban=='0':
                        if lang==1:
                            ban='正常'
                        elif lang==2:
                            ban='Normal'
                        elif lang==3:
                            ban='正常'
                    elif ban=='1':
                        if lang==1:
                            ban='被封禁'
                        elif lang==2:
                            ban='Banned'
                        elif lang==3:
                            ban='被封禁'
                    vipsit=soup3[soup3.index('"text":'):soup3.index('","label_theme"')][8:]
                    if vipsit=='':
                        if lang==1:
                            vipsit='<未开通大会员或已过期>'
                        elif lang==2:
                            vipsit='<The big member isn\'t opened or is out of date>'
                        elif lang==3:
                            vipsit='<未開通大會員或已過期>'
                    offic=soup3[soup3.index('"role":'):soup3.index(',"title"')][7:]
                    offic=int(offic)
                    if offic==0:
                        if lang==1:
                            offic='<未认证>'
                        elif lang==2:
                            offic='<Uncertificated>'
                        elif lang==3:
                            offic='<未認證>'
                    elif 1<=offic<=2:
                        if lang==1:
                            offic='个人认证'
                        elif lang==2:
                            offic='Personal certification'
                        elif lang==3:
                            offic='個人認證'
                    elif 3<=offic<=6:
                        if lang==1:
                            offic='机构认证'
                        elif lang==2:
                            offic='Institutional certification'
                        elif lang==3:
                            offic='機構認證'
                    if lang==1:
                        print('用户名：'+nm) # 输出数据
                        print('UID：'+uid)
                    elif lang==2:
                        print('Username: '+nm) # 输出数据
                        print('UID: '+uid)
                    elif lang==3:
                        print('用戶名：'+nm) # 输出数据
                        print('UID：'+uid)
                    if lang==2:
                        if vipsit=='大会员':
                            vipsit='Big member'
                        elif vipsit=='年度大会员':
                            vipsit='Annual big member'
                        elif vipsit=='十年大会员':
                            vipsit='Ten years big member'
                        elif vipsit=='百年大会员':
                            vipsit='Centennial big member'
                        elif vipsit=='大会员 加了1天':
                            vipsit='Big member, added 1 day'
                        elif vipsit=='年度大会员 加了1天':
                            vipsit='Annual big member, added 1 day'
                        elif vipsit=='十年大会员 加了1天':
                            vipsit='Ten years big member, added 1 day'
                        elif vipsit=='百年大会员 加了1天':
                            vipsit='Centennial big member, added 1 day'
                        if sx=='男':
                            sx='Male'
                        elif sx=='女':
                            sx='Female'
                        elif sx=='保密':
                            sx='Keep secret'
                    if lang==3:
                        if vipsit=='大会员':
                            vipsit='大會員'
                        elif vipsit=='年度大会员':
                            vipsit='年度大會員'
                        elif vipsit=='十年大会员':
                            vipsit='十年大會員'
                        elif vipsit=='百年大会员':
                            vipsit='百年大會員'
                        if vipsit=='大会员 加了1天':
                            vipsit='大會員 加了1天'
                        elif vipsit=='年度大会员 加了1天':
                            vipsit='年度大會員 加了1天'
                        elif vipsit=='十年大会员 加了1天':
                            vipsit='十年大會員 加了1天'
                        elif vipsit=='百年大会员 加了1天':
                            vipsit='百年大會員 加了1天'
                        if sx=='男':
                            sx='男'
                        elif sx=='女':
                            sx='女'
                        elif sx=='保密':
                            sx='保密'
                    url2='https://api.bilibili.com/x/relation/stat?vmid='+uid
                    page2=requests.get(url2)
                    soup2=BeautifulSoup(page2.content,'html.parser')
                    soup2=str(soup2)
                    fans=soup2[soup2.index('"follower":'):soup2.index('}}')][11:] # 在API中获取信息
                    follow=soup2[soup2.index('"following":'):soup2.index(',"whisper"')][12:]
                    if lang==1:
                        print('性别：'+sx)
                        print('大会员状态：'+vipsit)
                        print('认证状态：'+offic)
                        print('账号状态：'+ban)
                        print('粉丝数：'+fans)
                        print('关注数：'+follow)
                        print('签名：\n'+sign)
                        print('等级：'+lv)
                        print('B站空间：'+url)
                    elif lang==2:
                        print('Gender: '+sx)
                        print('Big member situation: '+vipsit)
                        print('Certification situation: '+offic)
                        print('Account situation: '+ban)
                        print('Fan amount: '+fans)
                        print('Follow amount: '+follow)
                        print('Sign: \n'+sign)
                        print('Level: '+lv)
                        print('Bilibili space: '+url)
                    elif lang==3:
                        print('性別：'+sx)
                        print('大會員狀態：'+vipsit)
                        print('認證狀態：'+offic)
                        print('賬號狀態：'+ban)
                        print('粉絲數：'+fans)
                        print('關注數：'+follow)
                        print('簽名：\n'+sign)
                        print('等級：'+lv)
                        print('B站空間：'+url)
                    # 彩蛋部分
                    if uid=='347752309': # 隔壁老王ag
                        if lang==1:
                            print('支持一下程序作者呗：'+url)
                        elif lang==2:
                            print('Support the programmer: '+url)
                        elif lang==3:
                            print('支持一下程序作者唄：'+url)
                    elif uid=='42561463': # 浑元Rysn
                        if lang==1:
                            print('老中东悍匪了（')
                        elif lang==2:
                            print('Middle East Gangster(')
                        elif lang==3:
                            print('老中東悍匪了（')
                    elif uid=='777536': # LexBurner
                        if lang==1:
                            print('祝蕾皇粉丝早日冲'+str(int(fans[0:1])-1)+'00万嗷')
                        elif lang==2:
                            print('Hope Lex\'s fans amount drops below '+str(int(fans[0:1])-1)+' million earlier!')
                        elif lang==3:
                            print('祝蕾皇粉絲早日冲'+str(int(fans[0:1])-1)+'00萬嗷')
                    elif uid=='517327498': # 罗翔说刑法
                        if lang==1:
                            print('张三：危')
                        elif lang==2:
                            print('Zhang San is in danger!')
                        elif lang==3:
                            print('張三：危')
                    elif uid=='423310471': # 神山飞羽真-XrossSaber
                        if lang==1:
                            print('程序作者最痛恨的黑心UP主（确信）')
                            print('如果关注了此人，建议取消关注并拉黑')
                            print('没有关注也建议拉黑，毕竟这位素质不高')
                            print('2020年1-6月，作者一直在被此人在qq空间骂并且B站被恶意拉黑')
                            print('各位可以看一下“关于”页面中的第一个qq的空间')
                            print('向下翻，可以看到有大量回复的便是曾经的战场')
                            print('如果不幸遭骂，截图保存证据，向法律机关提供证据')
                            if int(fans)>=100: # 验证这**的粉丝数，并根据粉丝数决定输出内容
                                print('(话说这个B粉丝怎么破100的)')
                            elif int(fans)>=50:
                                print('啥B粉丝居然破50了')
                            elif int(fans)>0:
                                print('这B居然有粉丝？')
                        elif lang==2:
                            print('The black-hearted UP master that the programmer hates very much (Convinced)')
                            print('You\'d better cancel follow him and add him to blacklist')
                            print('If you are not following him, you still need to add him to blacklist because he is low quality')
                            print('In Jan. 2020 to Jun. 2020, programmer was cursed by him and was added to his bilibili blacklist maliciously')
                            print('Everyone can view the QQ number\'s Qzone that in the first of \"About this program\" site')
                            print('Flip down and you\'ll find some dynamics that has lots of replies, they\'re the insulted dynamics')
                            print('If you are cursed unluckily, screeshot to save the evidence and give it to the legal institution')
                            if int(fans)>=100: # 验证这**的粉丝数，并根据粉丝数决定输出内容
                                print('(How does the stupid\'s fan amount increase to more than 100)')
                            elif int(fans)>=50:
                                print('It\'s unbelievable that the stupid\'s fan amount has increased to more than 50')
                            elif int(fans)>0:
                                print('Why does this stupid have fans?')
                        elif lang==3:
                            print('程序作者最痛恨的黑心UP主（確信）')
                            print('如果關注了此人，建議取消關注並拉黑')
                            print('沒有關注也建議拉黑，畢竟這人素質不高')
                            print('2020年1-6月，作者一直在被此人在qq空間罵并且B站被惡意拉黑')
                            print('各位可以看一下“關於”頁面中的第一個qq的空間')
                            print('向下繙，可以看到有大量回復的便是曾經的戰場')
                            print('如果不幸遭罵，截圖保存證據，並向法律機關提供')
                            if int(fans)>=100: # 验证这**的粉丝数，并根据粉丝数决定输出内容
                                print('(話説這個B粉絲怎麽破100的)')
                            elif int(fans)>=50:
                                print('啥B粉絲居然破50了')
                            elif int(fans)>0:
                                print('這B居然有粉絲？')
                    elif uid=='114514' or uid=='1919810': # 田所こうじ;菲丽克丝酱
                        if lang==1:
                            print('B 站 靓 号 （迫真）')
                        elif lang==2:
                            print('Smelly UID in bilibili')
                        elif lang==3:
                            print('B 站 靓 號 （迫真）')
                    elif uid=='114513' or uid=='114515' or uid=='1919' or uid=='810':
                        # 熊猫墨竹;水果宾治;葉梵音;Grigor
                        if uid==1:
                            print(uid+'(察觉)')
                        elif lang==2:
                            print(uid+'(ん?)')
                        elif lang==3:
                            print(uid+'(察覺)')
                    elif uid=='208259' or uid=='2' or uid=='1': # 陈睿;碧诗;bishi
                        if uid==1:
                            print('封 号 斗 罗')
                        elif lang==2:
                            print('Account banning Douluo')
                        elif lang==3:
                            print('封 號 斗 羅')
                    elif uid=='110902178': # Hinata老王
                        if uid==1:
                            print('作者的伙伴（迫真')
                        elif lang==2:
                            print('Programmer\'s partner (')
                        elif lang==3:
                            print('作者的夥伴（迫真')
                    elif uid=='326499679': # 哔哩哔哩漫画
                        if uid==1:
                            print('B站粉丝之王（确信）')
                        elif lang==2:
                            print('The fans king in bilibili (Convinced)')
                        elif lang==3:
                            print('B站粉絲之王（確信）')
                    elif uid=='6823116': # 壁纸娘
                        if uid==1:
                            print('获取B站官方壁纸：https://space.bilibili.com/6823116/dynamic')
                        elif lang==2:
                            print('Get the official wallpapers of bilibili: https://space.bilibili.com/6823116/dynamic')
                        elif lang==3:
                            print('獲取B站官方壁紙：https://space.bilibili.com/6823116/dynamic')
                    if lang==1:
                        uid=input('输入B站UID，输-1退出，输-2返回->')
                    elif lang==2:
                        uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
                    elif lang==3:
                        uid=input('輸入B站UID，輸-1退出，輸-2返回->')
        elif mode==2:
            #i=os.system("cls")
            if lang==1:
                print('此模式已无法使用，已经删除，在未来的版本中会改为其他功能。回车返回')
            elif lang==2:
                print('This mode isn\'t able to use, so we deleted it, in the future, we\'ll turn it into another feature. Press enter to return')
            elif lang==3:
                print('此模式已無法使用，已經刪除，在未來的版本中會改爲其他功能，回車返回')
            input()
            back='-2'
        elif mode==3:
            import requests
            #i=os.system("cls")
            if lang==1:
                vid=input('输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2返回->')
            elif lang==2:
                vid=input('Input bilibili video AV ID or BV ID (if you don\'t add av or BV at first, we\'ll regard it as an AV ID), input -1 to exit and -2 to return->')
            elif lang==3:
                vid=input('輸入B站視頻av號或BV號（不加av或BV按av號算），輸-1退出，輸-2返回->')
            while vid[0:2]!='av' and vid[0:2]!='BV' and vid[0:2]!='bv' and vid[0:1]!='0' and vid[0:1]!='1' \
                  and vid[0:1]!='2' and vid[0:1]!='3' and vid[0:1]!='4' and vid[0:1]!='5' and vid[0:1]!='6' \
                  and vid[0:1]!='7' and vid[0:1]!='8' and vid[0:1]!='9' and vid!='-1' and vid!='-2':
                #i=os.system("cls")
                if lang==1:
                    print('请重新输入')
                    vid=input('输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2返回->')
                elif lang==2:
                    print('Please input again')
                    vid=input('Input bilibili video AV ID or BV ID (if you don\'t add av or BV at first, we\'ll regard it as an AV ID), input -1 to exit and -2 to return->')
                elif lang==3:
                    print('請重新輸入')
                    vid=input('輸入B站視頻av號或BV號（不加av或BV按av號算），輸-1退出，輸-2返回->')
            else:
                while vid!='-1' and vid!='-2':
                    #i=os.system("cls")
                    if vid[0:2]=='av' or vid[0:2]=='BV' or vid[0:2]=='bv':
                        url='https://www.bilibili.com/video/'+vid
                    elif vid[0:1]=='0' or vid[0:1]=='1' or vid[0:1]=='2' or vid[0:1]=='3' or vid[0:1]=='4' \
                         or vid[0:1]=='5' or vid[0:1]=='6' or vid[0:1]=='7' or vid[0:1]=='8' or vid[0:1]=='9':
                        url='https://www.bilibili.com/video/av'+vid
                    from bs4 import BeautifulSoup
                    page=requests.get(url)
                    soup=BeautifulSoup(page.content,'html.parser')
                    title=soup.title.text
                    if title[0:3]=='出错啦' or title[0:7]=='视频去哪了呢？':
                        #i=os.system("cls")
                        if lang==1:
                            print('<视频不存在或视频号非法，BV号必须加BV>')
                            vid=input('输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2返回->')
                        elif lang==2:
                            print('<The video isn\'t existing or the video ID is illegal, you must insert \"BV\" before the BV ID>')
                            vid=input('Input bilibili video AV ID or BV ID (if you don\'t add av or BV at first, we\'ll regard it as an AV ID), input -1 to exit and -2 to return->')
                        elif lang==3:
                            print('<視頻不存在或視頻號非法，BV號必須加BV>')
                            vid=input('輸入B站視頻av號或BV號（不加av或BV按av號算），輸-1退出，輸-2返回->')
                        while vid[0:2]!='av' and vid[0:2]!='BV' and vid[0:2]!='bv' and vid[0:1]!='0' and vid[0:1]!='1' \
                              and vid[0:1]!='2' and vid[0:1]!='3' and vid[0:1]!='4' and vid[0:1]!='5' and vid[0:1]!='6' \
                              and vid[0:1]!='7' and vid[0:1]!='8' and vid[0:1]!='9' and vid!='-1' and vid!='-2':
                            if lang==1:
                                vid=input('请重新输入->')
                            elif lang==2:
                                vid=input('Please input again->')
                            elif lang==3:
                                vid=input('請重新輸入->')
                    else:
                        #i=os.system("cls")
                        if vid[0:2]=='av':
                            avid=vid[2:]
                            url2='https://api.bilibili.com/x/web-interface/view?cid=114514&aid='+avid
                            page2=requests.get(url2)
                            soup2=BeautifulSoup(page2.content,'html.parser')
                            soup2=str(soup2)
                            vid=soup2[soup2.index('"bvid":'):soup2.index(',"aid"')][7:]
                        elif vid[0:1]=='0' or vid[0:1]=='1' or vid[0:1]=='2' or vid[0:1]=='3' or vid[0:1]=='4' \
                             or vid[0:1]=='5' or vid[0:1]=='6' or vid[0:1]=='7' or vid[0:1]=='8' or vid[0:1]=='9':
                            avid=vid
                            url2='https://api.bilibili.com/x/web-interface/view?cid=114514&aid='+vid
                            page2=requests.get(url2)
                            soup2=BeautifulSoup(page2.content,'html.parser')
                            soup2=str(soup2)
                            vid=soup2[soup2.index('"bvid":'):soup2.index(',"aid"')][7:]
                        elif vid[0:2]=='BV' or vid[0:2]=='bv':
                            url3='https://api.bilibili.com/x/web-interface/view?cid=114514&bvid='+vid
                            vid='"'+vid+'"'
                            page3=requests.get(url3)
                            soup3=BeautifulSoup(page3.content,'html.parser')
                            soup3=str(soup3)
                            avid=soup3[soup3.index('"aid":'):soup3.index(',"videos"')][6:]
                            url2='https://api.bilibili.com/x/web-interface/view?cid=114514&aid='+avid
                            page2=requests.get(url2)
                            soup2=BeautifulSoup(page2.content,'html.parser')
                            soup2=str(soup2)
                        try:
                            evaluate=soup2[soup2.index('"desc":'):soup2.index('","desc_v2"')][8:]
                        except Exception:
                            evaluate=soup2[soup2.index('"desc":'):soup2.index('","type"')][8:]
                        tit=soup2[soup2.index('"title":'):soup2.index('","pubdate"')][9:]
                        if lang==1:
                            print('标题：'+tit)
                            print('av号：av'+avid)
                            print('BV号：'+vid[1:13])
                            print('简介：')
                            print(evaluate.replace('\\n','\n'))
                            print('播放量：'+soup2[soup2.index('"view":'):soup2.index(',"danmaku"')][7:])
                            print('弹幕数量：'+soup2[soup2.index('"danmaku":'):soup2.index(',"reply"')][10:])
                            print('评论数量：'+soup2[soup2.index('"reply":'):soup2.index(',"favorite"')][8:])
                            print('点赞数量：'+soup2[soup2.index('"like":'):soup2.index(',"dislike"')][7:])
                            print('收藏数量：'+soup2[soup2.index('"favorite":'):soup2.index(',"coin"')][11:])
                            print('投币数量：'+soup2[soup2.index('"coin":'):soup2.index(',"share"')][7:])
                            print('UP主名称：'+soup2[soup2.index('"name":'):soup2.index('","face"')][8:])
                            print('UP主UID：'+soup2[soup2.index('"mid":'):soup2.index(',"name"')][6:])
                            print('视频链接：https://www.bilibili.com/video/av'+avid)
                            print('UP主空间：https://space.bilibili.com/'+soup2[soup2.index('"mid":'):soup2.index(',"name"')][6:])
                            vid=input('输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2返回->')
                        elif lang==2:
                            print('Title: '+tit)
                            print('AV ID: av'+avid)
                            print('BV ID: '+vid[1:13])
                            print('Introduction: ')
                            print(evaluate.replace('\\n','\n'))
                            print('Play amount: '+soup2[soup2.index('"view":'):soup2.index(',"danmaku"')][7:])
                            print('Danmaku amount: '+soup2[soup2.index('"danmaku":'):soup2.index(',"reply"')][10:])
                            print('Replies amount: '+soup2[soup2.index('"reply":'):soup2.index(',"favorite"')][8:])
                            print('Likes amount: '+soup2[soup2.index('"like":'):soup2.index(',"dislike"')][7:])
                            print('Favorite amount: '+soup2[soup2.index('"favorite":'):soup2.index(',"coin"')][11:])
                            print('Coin amount: '+soup2[soup2.index('"coin":'):soup2.index(',"share"')][7:])
                            print('UP master\'s name: '+soup2[soup2.index('"name":'):soup2.index('","face"')][8:])
                            print('UP master\'s UID: '+soup2[soup2.index('"mid":'):soup2.index(',"name"')][6:])
                            print('Video link: https://www.bilibili.com/video/av'+avid)
                            print('UP master\'s bilibili space: https://space.bilibili.com/'+soup2[soup2.index('"mid":'):soup2.index(',"name"')][6:])
                            vid=input('Input bilibili video AV ID or BV ID (if you don\'t add AV or BV at first, we\'ll regard it as an AV ID), input -1 to exit and -2 to return->')
                        elif lang==3:
                            print('標題：'+tit)
                            print('av號：av'+avid)
                            print('BV號：'+vid[1:13])
                            print('簡介：')
                            print(evaluate.replace('\\n','\n'))
                            print('播放量：'+soup2[soup2.index('"view":'):soup2.index(',"danmaku"')][7:])
                            print('彈幕數量：'+soup2[soup2.index('"danmaku":'):soup2.index(',"reply"')][10:])
                            print('評論數量：'+soup2[soup2.index('"reply":'):soup2.index(',"favorite"')][8:])
                            print('點贊數量：'+soup2[soup2.index('"like":'):soup2.index(',"dislike"')][7:])
                            print('收藏數量：'+soup2[soup2.index('"favorite":'):soup2.index(',"coin"')][11:])
                            print('投幣數量：'+soup2[soup2.index('"coin":'):soup2.index(',"share"')][7:])
                            print('UP主名稱：'+soup2[soup2.index('"name":'):soup2.index('","face"')][8:])
                            print('UP主UID：'+soup2[soup2.index('"mid":'):soup2.index(',"name"')][6:])
                            print('視頻鏈接：https://www.bilibili.com/video/av'+avid)
                            print('UP主空間：https://space.bilibili.com/'+soup2[soup2.index('"mid":'):soup2.index(',"name"')][6:])
                            vid=input('輸入B站視頻av號或BV號（不加av或BV按av號算），輸-1退出，輸-2返回->')
                        while vid[0:2]!='av' and vid[0:2]!='BV' and vid[0:2]!='bv' and vid[0:1]!='0' and vid[0:1]!='1' \
                              and vid[0:1]!='2' and vid[0:1]!='3' and vid[0:1]!='4' and vid[0:1]!='5' and vid[0:1]!='6' \
                              and vid[0:1]!='7' and vid[0:1]!='8' and vid[0:1]!='9' and vid!='-1' and vid!='-2':
                            if lang==1:
                                vid=input('请重新输入->')
                            elif lang==2:
                                vid=input('Please input again->')
                            elif lang==3:
                                vid=input('請重新輸入->')
                else:
                    pass
        elif mode==4:
            import requests
            #i=os.system("cls")
            if lang==1:
                cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
            elif lang==2:
                cid=input('Input bilibili column CV ID, input -1 to exit and -2 to return->')
            elif lang==3:
                cid=input('輸入B站專欄cv號，輸-1退出，輸-2返回->')
            while cid[0:2]!='cv' and cid[0:2]!='CV' and cid!='-1' and cid[0:1]!='0' and cid[0:1]!='1' \
                  and cid[0:1]!='2' and cid[0:1]!='3' and cid[0:1]!='4' and cid[0:1]!='5' and cid[0:1]!='6' \
                  and cid[0:1]!='7' and cid[0:1]!='8' and cid[0:1]!='9' and cid!='error' and cid!='-2':
                #i=os.system("cls")
                if lang==1:
                    print('请重新输入')
                    cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
                elif lang==2:
                    print('Please input again')
                    cid=input('Input bilibili column CV ID, input -1 to exit and -2 to return->')
                elif lang==3:
                    print('請重新輸入')
                    cid=input('輸入B站專欄cv號，輸-1退出，輸-2返回->')
            else:
                while cid!='-1' and cid!='-2':
                    #i=os.system("cls")
                    if cid[0:2]=='cv' or cid[0:2]=='CV' or cid=='error':
                        url='https://www.bilibili.com/read/'+cid
                    elif cid[0:1]=='0' or cid[0:1]=='1' or cid[0:1]=='2' or cid[0:1]=='3' or cid[0:1]=='4' \
                         or cid[0:1]=='5' or cid[0:1]=='6' or cid[0:1]=='7' or cid[0:1]=='8' or cid[0:1]=='9':
                        url='https://www.bilibili.com/read/cv'+cid
                    from bs4 import BeautifulSoup
                    page=requests.get(url)
                    soup=BeautifulSoup(page.content,'html.parser')
                    title=soup.title.text
                    if title=='什么都没找到' and cid=='error':
                        #i=os.system("cls")
                        if lang==1:
                            print('<没十年脑血栓想不出这么输>')
                            cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
                        elif lang==2:
                            print('<It\'s hard to come up with this idea without a cerebral thrombosis for 10 years>')
                            cid=input('Input bilibili column CV ID, input -1 to exit and -2 to return->')
                        elif lang==3:
                            print('<沒十年腦血栓想不出這麽輸>')
                            cid=input('輸入B站專欄cv號，輸-1退出，輸-2返回->')
                        while cid[0:2]!='cv' and cid[0:2]!='CV' and cid!='-1' and cid[0:1]!='0' and cid[0:1]!='1' \
                            and cid[0:1]!='2' and cid[0:1]!='3' and cid[0:1]!='4' and cid[0:1]!='5' and cid[0:1]!='6' \
                            and cid[0:1]!='7' and cid[0:1]!='8' and cid[0:1]!='9' and cid!='error' and cid!='-2':
                            #i=os.system("cls")
                            if lang==1:
                                print('请重新输入')
                                cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
                            elif lang==2:
                                print('Please input again')
                                cid=input('Input bilibili column CV ID, input -1 to exit and -2 to return->')
                            elif lang==3:
                                print('請重新輸入')
                                cid=input('輸入B站專欄cv號，輸-1退出，輸-2返回->')
                    elif title[0:len(title)-7]=='出错啦' or title=='什么都没找到':
                        #i=os.system("cls")
                        if lang==1:
                            print('<专栏不存在或输入了非法的cv号>')
                            cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
                        elif lang==2:
                            print('<The column isn\'t existing or the inputed CV ID is illegal>')
                            cid=input('Input bilibili column CV ID, input -1 to exit and -2 to return->')
                        elif lang==3:
                            print('<專欄不存在或輸入了非法的cv號>')
                            cid=input('輸入B站專欄cv號，輸-1退出，輸-2返回->')
                        while cid[0:2]!='cv' and cid[0:2]!='CV' and cid!='-1' and cid[0:1]!='0' and cid[0:1]!='1' \
                            and cid[0:1]!='2' and cid[0:1]!='3' and cid[0:1]!='4' and cid[0:1]!='5' and cid[0:1]!='6' \
                            and cid[0:1]!='7' and cid[0:1]!='8' and cid[0:1]!='9' and cid!='error' and cid!='-2':
                            #i=os.system("cls")
                            if lang==1:
                                print('请重新输入')
                                cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
                            elif lang==2:
                                print('Please input again')
                                cid=input('Input bilibili column CV ID, input -1 to exit and -2 to return->')
                            elif lang==3:
                                print('請重新輸入')
                                cid=input('輸入B站專欄cv號，輸-1退出，輸-2返回->')
                    else:
                        #i=os.system("cls")
                        if cid[0:2]=='cv' or cid[0:2]=='CV':
                            cid=cid[2:]
                        elif cid[0:1]=='0' or cid[0:1]=='1' or cid[0:1]=='2' or cid[0:1]=='3' or cid[0:1]=='4' \
                             or cid[0:1]=='5' or cid[0:1]=='6' or cid[0:1]=='7' or cid[0:1]=='8' or cid[0:1]=='9':
                            cid=cid
                        url2='https://api.bilibili.com/x/article/viewinfo?id='+cid
                        page2=requests.get(url2)
                        soup2=BeautifulSoup(page2.content,'html.parser')
                        soup2=str(soup2)[93:]
                        tit=soup2[soup2.index('"title":'):soup2.index('","banner_url"')][9:]
                        view=soup2[soup2.index('"view":'):soup2.index(',"favorite"')][7:]
                        favo=soup2[soup2.index('"favorite":'):soup2.index(',"like"')][11:]
                        like=soup2[soup2.index('"like":'):soup2.index(',"dislike"')][7:]
                        authid=soup2[soup2.index('"mid":'):soup2.index(',"author_name"')][6:]
                        auth=soup2[soup2.index('"author_name":'):soup2.index('","is_author"')][15:]
                        reply=soup2[soup2.index('"reply":'):soup2.index(',"share"')][8:]
                        coin=soup2[soup2.index('"coin":'):soup2.index(',"dynamic"')][7:]
                        if lang==1:
                            print('标题：'+tit)
                            print('CV号：cv'+cid)
                            print('阅读量：'+view)
                            print('评论数量:'+reply)
                            print('点赞数量：'+like)
                            print('投币数量：'+coin)
                            print('收藏数量：'+favo)
                            print('UP主名称：'+auth)
                            print('UP主UID：'+authid)
                            print('专栏网站：https://www.bilibili.com/read/cv'+cid)
                            print('UP主空间：https://space.bilibili.com/'+authid)
                            cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
                        elif lang==2:
                            print('Title: '+tit)
                            print('CV ID: cv'+cid)
                            print('Read amount: '+view)
                            print('Replies amount: :'+reply)
                            print('Likes amount: '+like)
                            print('Coin amount: '+coin)
                            print('Favorite amount: '+favo)
                            print('UP master\'s name: '+auth)
                            print('UP master\'s UID：'+authid)
                            print('Column link: https://www.bilibili.com/read/cv'+cid)
                            print('UP master\'s bilibili space: https://space.bilibili.com/'+authid)
                            cid=input('Input bilibili column CV ID, input -1 to exit and -2 to return->')
                        elif lang==3:
                            print('標題：'+tit)
                            print('CV號：cv'+cid)
                            print('閲讀量：'+view)
                            print('評論數量:'+reply)
                            print('點贊數量：'+like)
                            print('投幣數量：'+coin)
                            print('收藏數量：'+favo)
                            print('UP主名稱：'+auth)
                            print('UP主UID：'+authid)
                            print('專欄網站：https://www.bilibili.com/read/cv'+cid)
                            print('UP主空間：https://space.bilibili.com/'+authid)
                            cid=input('輸入B站專欄cv號，輸-1退出，輸-2返回->')
                        while cid[0:2]!='cv' and cid[0:2]!='CV' and cid!='-1' and cid[0:1]!='0' and cid[0:1]!='1' \
                            and cid[0:1]!='2' and cid[0:1]!='3' and cid[0:1]!='4' and cid[0:1]!='5' and cid[0:1]!='6' \
                            and cid[0:1]!='7' and cid[0:1]!='8' and cid[0:1]!='9' and cid!='error' and cid!='-2':
                            #i=os.system("cls")
                            if lang==1:
                                print('请重新输入')
                                cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
                            elif lang==2:
                                print('Please input again')
                                cid=input('Input bilibili column CV ID, input -1 to exit and -2 to return->')
                            elif lang==3:
                                print('請重新輸入')
                                cid=input('輸入B站專欄cv號，輸-1退出，輸-2返回->')
                else:
                    print()
        elif mode==5:
            import requests
            #i=os.system("cls")
            if lang==1:
                bid=input('输入B站番剧ss代码，输-1退出，输-2返回->')
            elif lang==2:
                bid=input('Input bilibili program SS ID, input -1 to exit and -2 to return->')
            elif lang==3:
                bid=input('輸入B站番劇ss代碼，輸-1退出，輸-2返回->')
            while bid[0:2]!='ss' and bid[0:1]!='0' and bid[0:1]!='1' \
                  and bid[0:1]!='2' and bid[0:1]!='3' and bid[0:1]!='4' and \
                  bid[0:1]!='5' and bid[0:1]!='6' \
                  and bid[0:1]!='7' and bid[0:1]!='8' and bid[0:1]!='9' and \
                  bid!='-1' and bid!='-2':
                #i=os.system("cls")
                if lang==1:
                    print('请重新输入')
                    bid=input('输入B站番剧ss代码，输-1退出，输-2返回->')
                elif lang==2:
                    print('Please input again')
                    bid=input('Input bilibili program SS ID, input -1 to exit and -2 to return->')
                elif lang==3:
                    print('請重新輸入')
                    bid=input('輸入B站番劇ss代碼，輸-1退出，輸-2返回->')
            else:
                while bid!='-1' and bid!='-2':
                    #i=os.system("cls")
                    if bid[0:2]=='ss':
                        url='https://www.bilibili.com/bangumi/play/'+bid
                    elif bid[0:1]=='0' or bid[0:1]=='1' \
                        or bid[0:1]=='2' or bid[0:1]=='3' or bid[0:1]=='4' \
                        or bid[0:1]=='5' or bid[0:1]=='6' \
                        or bid[0:1]=='7' or bid[0:1]=='8' or bid[0:1]=='9':
                        url='https://www.bilibili.com/bangumi/play/ss'+bid
                    from bs4 import BeautifulSoup
                    page=requests.get(url)
                    soup=BeautifulSoup(page.content,'html.parser')
                    title=soup.title.text
                    if title[0:3]=='出错啦':
                        if lang==1:
                            print('<番剧不存在或下架>')
                            bid=input('输入B站番剧ss代码，输-1退出，输-2返回->')
                        elif lang==2:
                            print('<The program isn\'t existing or is off shelf>')
                            bid=input('Input bilibili program SS ID, input -1 to exit and -2 to return->')
                        elif lang==3:
                            print('<番劇不存在或下架>')
                            bid=input('輸入B站番劇ss代碼，輸-1退出，輸-2返回->')
                        while bid[0:2]!='ss' and bid[0:1]!='0' and bid[0:1]!='1' \
                            and bid[0:1]!='2' and bid[0:1]!='3' and bid[0:1]!='4' and bid[0:1]!='5' and bid[0:1]!='6' \
                            and bid[0:1]!='7' and bid[0:1]!='8' and bid[0:1]!='9' and bid!='-1' and bid!='-2':
                            #i=os.system("cls")
                            if lang==1:
                                print('请重新输入')
                                bid=input('输入B站番剧ss代码，输-1退出，输-2返回->')
                            elif lang==2:
                                print('Please input again')
                                bid=input('Input bilibili program SS ID, input -1 to exit and -2 to return->')
                            elif lang==3:
                                print('請重新輸入')
                                bid=input('輸入B站番劇ss代碼，輸-1退出，輸-2返回->')
                    else:
                        if bid[0:2]=='ss':
                            bid=bid[2:]
                        else:
                            bid=bid
                        url2='http://api.bilibili.com/pgc/view/web/season?season_id='+bid
                        page2=requests.get(url2)
                        soup2=BeautifulSoup(page2.content,'html.parser')
                        soup2=str(soup2)
                        try:
                            eva=soup2[soup2.index('"evaluate":'):soup2.index('","freya":')][12:]
                        except Exception:
                            eva=soup2[soup2.index('"evaluate":'):soup2.index('","jp_title":')][12:]
                        eva=eva.replace('\\n','\n')
                        shortit=soup2[soup2.index('"series":'):]
                        tit=shortit[shortit.index('"title":'):shortit.index('","total"')][9:]
                        view=shortit[shortit.index('"views":'):shortit.index('},"status"')][8:]
                        fav=shortit[shortit.index('"favorites":'):shortit.index(',"likes"')][12:]
                        coin=shortit[shortit.index('"coins":'):shortit.index(',"danmakus"')][8:]
                        dmk=shortit[shortit.index('"danmakus":'):shortit.index(',"favorite"')][11:]
                        mid=soup2[soup2.index('"media_id":'):soup2.index(',"mode":')][11:]
                        try:
                            sc=soup2[soup2.index('"score":'):soup2.index('},"record"')][8:]
                        except ValueError:
                            if lang==1:
                                sc='<暂无评分>'
                            elif lang==2:
                                sc='<No score>'
                            elif lang==3:
                                sc='<暫無評分>'
                        tot=shortit[shortit.index('"total":'):shortit.index(',"type"')][8:]
                        if tot=='-1':
                            if lang==1:
                                tot='<未完结>'
                            elif lang==2:
                                tot='<Not ended>'
                            elif lang==3:
                                tot='<未完結>'
                        if len(view)>20:
                            view=view[:view.index('}}],"series"')]
                        if lang==1:
                            print('标题：'+tit)
                            print('ss号：'+bid)
                            print('md号：'+mid)
                            print('简介：\n'+eva)
                            print('评分：'+sc)
                            print('总集数：'+tot)
                            print('播放量：'+view)
                            print('弹幕数量：'+dmk)
                            print('追番数量：'+fav)
                            print('投币数量：'+coin)
                            bid=input('输入B站番剧ss代码，输-1退出，输-2返回->')
                        elif lang==2:
                            print('Title: '+tit)
                            print('SS ID: '+bid)
                            print('MD ID: '+mid)
                            print('Introduction: \n'+eva)
                            print('Score: '+sc)
                            print('Episode amount: '+tot)
                            print('Play amount: '+view)
                            print('Danmaku amount: '+dmk)
                            print('Attention amount: '+fav)
                            print('Coin amount: '+coin)
                            bid=input('Input bilibili program SS ID, input -1 to exit and -2 to return->')
                        elif lang==3:
                            print('標題：'+tit)
                            print('ss號：'+bid)
                            print('md號：'+mid)
                            print('簡介：\n'+eva)
                            print('評分：'+sc)
                            print('縂集數：'+tot)
                            print('播放量：'+view)
                            print('彈幕數量：'+dmk)
                            print('追番數量：'+fav)
                            print('投幣數量：'+coin)
                            bid=input('輸入B站番劇ss代碼，輸-1退出，輸-2返回->')
                        while bid[0:2]!='ss' and bid[0:1]!='0' and bid[0:1]!='1' \
                            and bid[0:1]!='2' and bid[0:1]!='3' and bid[0:1]!='4' and bid[0:1]!='5' and bid[0:1]!='6' \
                            and bid[0:1]!='7' and bid[0:1]!='8' and bid[0:1]!='9' and bid!='-1' and bid!='-2':
                            #i=os.system("cls")
                            if lang==1:
                                print('请重新输入')
                                bid=input('输入B站番剧ss代码，输-1退出，输-2返回->')
                            elif lang==2:
                                print('Please input again')
                                bid=input('Input bilibili program SS ID, input -1 to exit and -2 to return->')
                            elif lang==3:
                                print('請重新輸入')
                                bid=input('輸入B站番劇ss代碼，輸-1退出，輸-2返回->')
        elif mode==6:
            import requests
            #i=os.system("cls")
            if lang==1:
                mid=input('输入B站番剧md代码，输-1退出，输-2返回->')
            elif lang==2:
                mid=input('Input bilibili program MD ID, input -1 to exit and -2 to return->')
            elif lang==3:
                mid=input('輸入B站番劇md代碼，輸-1退出，輸-2返回->')
            while mid[0:2]!='md' and mid[0:1]!='0' and mid[0:1]!='1' \
                  and mid[0:1]!='2' and mid[0:1]!='3' and mid[0:1]!='4' \
                  and mid[0:1]!='5' and mid[0:1]!='6' and mid[0:2]!='MD'\
                  and mid[0:1]!='7' and mid[0:1]!='8' and mid[0:1]!='9' \
                  and mid!='-1' and mid!='-2' and mid[0:2]!='Md' and mid[0:2]!='mD':
                #i=os.system("cls")
                if lang==1:
                    print('请重新输入')
                    mid=input('输入B站番剧md代码，输-1退出，输-2返回->')
                elif lang==2:
                    print('Please input again')
                    mid=input('Input bilibili program MD ID, input -1 to exit and -2 to return->')
                elif lang==3:
                    print('請重新輸入')
                    mid=input('輸入B站番劇md代碼，輸-1退出，輸-2返回->')
            else:
                while mid!='-1' and mid!='-2':
                    #i=os.system("cls")
                    if mid[0:2]=='md' or mid[0:2]=='mD' or \
                       mid[0:2]=='Md' or mid[0:2]=='MD':
                        url='https://www.bilibili.com/bangumi/media/'+mid
                    elif mid[0:1]=='0' or mid[0:1]=='1' \
                        or mid[0:1]=='2' or mid[0:1]=='3' or mid[0:1]=='4' \
                        or mid[0:1]=='5' or mid[0:1]=='6' \
                        or mid[0:1]=='7' or mid[0:1]=='8' or mid[0:1]=='9':
                        url='https://www.bilibili.com/bangumi/media/md'+mid
                    from bs4 import BeautifulSoup
                    page=requests.get(url)
                    soup=BeautifulSoup(page.content,'html.parser')
                    title=soup.title.text
                    if title[0:3]=='出错啦':
                        if lang==1:
                            print('<番剧不存在或下架>')
                            mid=input('输入B站番剧md代码，输-1退出，输-2返回->')
                        elif lang==2:
                            print('<The program isn\'t existing or is off shelf>')
                            mid=input('Input bilibili program MD ID, input -1 to exit and -2 to return->')
                        elif lang==3:
                            print('<番劇不存在或下架>')
                            mid=input('輸入B站番劇md代碼，輸-1退出，輸-2返回->')
                        while mid[0:2]!='md' and mid[0:1]!='0' and mid[0:1]!='1' \
                          and mid[0:1]!='2' and mid[0:1]!='3' and mid[0:1]!='4' \
                          and mid[0:1]!='5' and mid[0:1]!='6' and mid[0:2]!='MD'\
                          and mid[0:1]!='7' and mid[0:1]!='8' and mid[0:1]!='9' \
                          and mid!='-1' and mid!='-2' and mid[0:2]!='Md' and mid[0:2]!='mD':
                            #i=os.system("cls")
                            if lang==1:
                                print('请重新输入')
                                mid=input('输入B站番剧md代码，输-1退出，输-2返回->')
                            elif lang==2:
                                print('Please input again')
                                mid=input('Input bilibili program MD ID, input -1 to exit and -2 to return->')
                            elif lang==3:
                                print('請重新輸入')
                                mid=input('輸入B站番劇md代碼，輸-1退出，輸-2返回->')
                    else:
                        if mid[0:2]=='md' or mid[0:2]=='mD' or mid[0:2]=='Md' or mid[0:2]=='MD':
                            mid=mid[2:]
                        else:
                            mid=mid
                        url2='http://api.bilibili.com/pgc/review/user?media_id='+mid
                        page2=requests.get(url2)
                        soup2=BeautifulSoup(page2.content,'html.parser')
                        soup2=str(soup2) # 通过API反查番剧ss代码
                        bid=soup2[soup2.index('"season_id":'):soup2.index(',"share_url"')][12:]
                        url3='http://api.bilibili.com/pgc/view/web/season?season_id='+bid
                        page3=requests.get(url3)
                        soup3=BeautifulSoup(page3.content,'html.parser')
                        soup3=str(soup3)
                        try:
                            eva=soup3[soup3.index('"evaluate":'):soup3.index('","freya":')][12:]
                        except Exception:
                            eva=soup3[soup3.index('"evaluate":'):soup3.index('","jp_title":')][12:]
                        eva=eva.replace('\\n','\n')
                        shortit=soup3[-500:]
                        tit=shortit[shortit.index('"title":'):shortit.index('","total"')][9:]
                        view=shortit[shortit.index('"views":'):shortit.index('},"status"')][8:]
                        fav=shortit[shortit.index('"favorites":'):shortit.index(',"likes"')][12:]
                        coin=shortit[shortit.index('"coins":'):shortit.index(',"danmakus"')][8:]
                        dmk=shortit[shortit.index('"danmakus":'):shortit.index(',"favorite"')][12:]
                        tot=shortit[shortit.index('"total":'):shortit.index(',"type"')][8:]
                        try:
                            sc=soup3[soup3.index('"score":'):soup3.index('},"record"')][8:]
                        except ValueError:
                            sc='<暂无评分>'
                        if len(view)>20:
                            view=view[:view.index('}}],"series"')]
                        if lang==1:
                            print('标题：'+tit)
                            print('ss号：'+bid)
                            print('md号：'+mid)
                            print('简介：\n'+eva)
                            print('评分：'+sc)
                            print('总集数：'+tot)
                            print('播放量：'+view)
                            print('弹幕数量：'+dmk)
                            print('追番数量：'+fav)
                            print('投币数量：'+coin)
                            mid=input('输入B站番剧md代码，输-1退出，输-2返回->')
                        elif lang==2:
                            print('Title: '+tit)
                            print('SS ID: '+bid)
                            print('MD ID: '+mid)
                            print('Introduction: \n'+eva)
                            print('Score: '+sc)
                            print('Episode amount: '+tot)
                            print('Play amount: '+view)
                            print('Danmaku amount: '+dmk)
                            print('Attention amount: '+fav)
                            print('Coin amount: '+coin)
                            mid=input('Input bilibili program MD ID, input -1 to exit and -2 to return->')
                        elif lang==3:
                            print('標題：'+tit)
                            print('ss號：'+bid)
                            print('md號：'+mid)
                            print('簡介：\n'+eva)
                            print('評分：'+sc)
                            print('縂集數：'+tot)
                            print('播放量：'+view)
                            print('彈幕數量：'+dmk)
                            print('追番數量：'+fav)
                            print('投幣數量：'+coin)
                            mid=input('輸入B站番劇md代碼，輸-1退出，輸-2返回->')
                        while mid[0:2]!='md' and mid[0:1]!='0' and mid[0:1]!='1' \
                          and mid[0:1]!='2' and mid[0:1]!='3' and mid[0:1]!='4' \
                          and mid[0:1]!='5' and mid[0:1]!='6' and mid[0:2]!='MD'\
                          and mid[0:1]!='7' and mid[0:1]!='8' and mid[0:1]!='9' \
                          and mid!='-1' and mid!='-2' and mid[0:2]!='Md' and mid[0:2]!='mD':
                            #i=os.system("cls")
                            if lang==1:
                                print('请重新输入')
                                mid=input('输入B站番剧md代码，输-1退出，输-2返回->')
                            elif lang==2:
                                print('Please input again')
                                mid=input('Input bilibili program MD ID, input -1 to exit and -2 to return->')
                            elif lang==3:
                                print('請重新輸入')
                                mid=input('輸入B站番劇md代碼，輸-1退出，輸-2返回->')
        elif mode==7:
            import requests
            #i=os.system("cls")
            if lang==1:
                uid=input('输入B站UID，输-1退出，输-2返回->')
            elif lang==2:
                uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
            while uid!='-1' and uid!='-2':
                #i=os.system("cls")
                url='https://api.live.bilibili.com/room/v1/Room/getRoomInfoOld?mid='+uid
                from bs4 import BeautifulSoup
                page=requests.get(url)
                soup=BeautifulSoup(page.content,'html.parser')
                soup=str(soup)
                code=soup[soup.index('"code":'):soup.index(',"message"')][7:]
                if uid=='':
                    if lang==1:
                        print('<禁止为空，请重新输入>')
                        uid=input('输入B站UID，输-1退出，输-2返回->')
                    elif lang==2:
                        print('<Prohibited to be empty, please input again>')
                        uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
                elif code!='0':
                    if code=='-412':
                        if lang==1:
                            print('<请求被拦截，此情况经常会出现，目前暂无解决方案>')
                            uid=input('输入B站UID，输-1退出，输-2返回->')
                        elif lang==2:
                            print('<Request was intercepted, this situation always occurs, there is currently no solution>')
                            uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
                    else:
                        if lang==1:
                            print('<请求错误，可能是因为用户不存在或已注销，或是输入了非法的uid>')
                            uid=input('输入B站UID，输-1退出，输-2返回->')
                        elif lang==2:
                            print('<Request error, It might because the user does not exist or has been logged out, or you entered an illegal UID>')
                            uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
                else:
                    room=soup[soup.index('"roomStatus":'):soup.index(',"roundStatus"')][13:]
                    rnd=soup[soup.index('"roundStatus":'):soup.index(',"liveStatus"')][14:]
                    live=soup[soup.index('"liveStatus":'):soup.index(',"url"')][13:]
                    if room=='0':
                        if lang==1:
                            room='否'
                        elif lang==2:
                            room='No'
                    elif room=='1':
                        if lang==1:
                            room='是'
                        elif lang==2:
                            room='Yes'
                    if rnd=='0' and live=='0':
                        if lang==1:
                            lvs='未直播'
                        elif lang==2:
                            lvs='Not live'
                    elif rnd=='1':
                        if lang==1:
                            lvs='正在轮播'
                        elif lang==2:
                            lvs='Carouseling'
                    elif live=='1':
                        if lang==1:
                            lvs='正在直播'
                        elif lang==2:
                            lvs='Live streaming'
                    tit=soup[soup.index('"title":'):soup.index('","cover"')][9:]
                    url2='https://api.bilibili.com/x/space/acc/info?mid='+uid
                    page2=requests.get(url2)
                    soup2=BeautifulSoup(page2.content,'html.parser')
                    soup2=str(soup2)
                    nm=soup2[soup2.index('"name":'):soup2.index('","sex"')][8:]
                    if lang==1:
                        print('播主名：'+nm) # 输出数据
                        print('UID：'+uid)
                    elif lang==2:
                        print('Live streamer\'s name: '+nm) # 输出数据
                        print('UID: '+uid)
                    url2='https://api.bilibili.com/x/relation/stat?vmid='+uid
                    page2=requests.get(url2)
                    soup2=BeautifulSoup(page2.content,'html.parser')
                    soup2=str(soup2)
                    fans=soup2[soup2.index('"follower":'):soup2.index('}}')][11:] # 在API中获取信息
                    follow=soup2[soup2.index('"following":'):soup2.index(',"whisper"')][12:]
                    if lang==1:
                        print('粉丝数：'+fans)
                        print('关注数：'+follow)
                        print('是否拥有直播间：'+room)
                        print('直播状态：'+lvs)
                        print('直播间标题：'+tit)
                    elif lang==2:
                        print('Fan amount: '+fans)
                        print('Follow amount: '+follow)
                        print('Live streaming room\'s situation: '+room)
                        print('Live streaming situation: '+lvs)
                        print('Live streaming room\'s title: '+tit)
        elif mode==8:
            i=os.system('cls')
            if lang==1:
                print('格式：\nID, 图片网址')
                input('回车开始')
            elif lang==2:
                print('Format: \nID, Picture Link')
                input('Press enter to start')
            elif lang==3:
                print('格式：\nID, 圖片網址')
                input('按回車開始')
            url='http://app.bilibili.com/x/v2/splash/brand/list?appkey=1d8b6e7d45233436&ts=0&sign=78a89e153cd6231a4a4d55013aa063ce'
            page=requests.get(url)
            soup=BeautifulSoup(page.content,'html.parser')
            soup=str(soup)
            while True:
                try:
                    ids=soup[soup.index('"id":'):soup.index(',"thumb"')][5:]
                    thumb=soup[soup.index('"thumb":"'):soup.index('","logo_url"')][9:]
                    soup=soup[soup.index('"logo_url"'):][5:]
                    print(ids+',',thumb)
                except Exception:
                    if lang==1:
                        print('操作完成')
                    elif lang==2:
                        print('Operation complete')
                    elif lang==3:
                        print('操作已完成')
                    break
            if lang==1:
                back=input('输入-1退出，-2返回->')
                while back!='-1' and back!='-2':
                    back=input('请重新输入->')
            elif lang==2:
                back=input('Input -1 to exit and -2 to return->')
                while back!='-1' and back!='-2':
                    back=input('Please input again->')
            elif lang==3:
                back=input('輸入-1退出，-2返回->')
                while back!='-1' and back!='-2':
                    back=input('請重新輸入->')
        elif mode==9:
            #i=os.system("cls")
            if lang==1:
                print('程序制作：隔壁老王ag')
                print('作者空间：https://space.bilibili.com/347752309')
                print('作者QQ：2311804153，2380994809，2260344549，2792168562，2320032556')
                print('作者粉丝群：240742269')
                print('坚决抵制“神山飞羽真-XrossSaber”！')
                print('请在B站拉黑此用户并举报：https://space.bilibili.com/423310471')
                print('程序版本：0.8.3')
                print('更新时间：2021年7月15日')
                print('如果程序无法正常运行，请用pip指令下载安装requests插件和bs4插件')
                print('注意：VPN开启时运行该程序可能会报错！')
                print('当前代码总行数：1452')
                print('程序大小：91394字节')
                back=input('输入-1退出，-2返回->')
                while back!='-1' and back!='-2':
                    back=input('请重新输入->')
            if lang==2:
                print('Programmer: 隔壁老王ag')
                print('Programmer\'s bilibili space: https://space.bilibili.com/347752309')
                print('Programmer\'s QQ: 2311804153, 2380994809, 2260344549, 2792168562, 2320032556')
                print('Programmer\'s QQ fans group: 240742269')
                print('Resolutely resist "神山飞羽真-XrossSaber"! ')
                print('Please add this user to the blacklist and report: https://space.bilibili.com/423310471')
                print('Program version: 0.8.3')
                print('Update date: Jul. 15th, 2021')
                print('If the program can\'t run normally, please use pip command to download and install requests plugin and bs4 plugin')
                print('Attention: Running this program when VPN is turned on may report error!')
                print('Current total number of lines of code: 1452')
                print('Program size: 91394 Bytes')
                back=input('Input -1 to exit and -2 to return->')
                while back!='-1' and back!='-2':
                    back=input('Please input again->')
            elif lang==3:
                print('程式製作：隔壁老王ag')
                print('作者空間：https://space.bilibili.com/347752309')
                print('作者QQ：2311804153，2380994809，2260344549，2792168562，2320032556')
                print('作者粉絲群：240742269')
                print('堅決抵制“神山飛羽真-XrossSaber”！')
                print('請在B站拉黑此用戶並舉報：https://space.bilibili.com/423310471')
                print('程式版本：0.8.3')
                print('更新時間：2021年7月15日')
                print('如果程序無法正常運行，請用pip指令下載安裝requests插件和bs4插件')
                print('注意：VPN開啟時運行該程序可能會報錯！')
                print('當前代碼總行數：1452')
                print('程序大小：91394字節')
                back=input('輸入-1退出，-2返回->')
                while back!='-1' and back!='-2':
                    back=input('请重新输入->')
        elif mode==10:
            #i=os.system("cls")
            if lang==1:
                print('更新日志：（注意：彩蛋内容的更新不会在此体现）')
                print('v0.0.0\n第一个版本')
                print('基本功能：查询用户昵称；查询视频名称；查询专栏名称；查询音频名称')
                print('v0.1.0\n基本完善了多数功能，支持查询用户信息\n由于音频查询不能正常运行，暂时删除了此功能')
                print('v0.1.1\n修复了选择模式时的bug\n关于页面添加了提示')
                print('v0.2.0\n修复了程序中存在的一些错误\n'+ \
                      '视频、专栏、番剧支持直接输入数字')
                print('Mode1和Mode6合并\nMode1中增加了彩蛋')
                print('v0.2.6\n支持查询视频信息\n已知Bug：')
                print('在查询某些番剧的视频号时，标题显示不完整（已解决）')
                print('v0.3.0\n支持查询专栏信息\n修复了Mode3有时BV号显示错误的Bug')
                print('v0.3.1\n新增查询弹幕功能\n修复了视频简介出现\\n的情况')
                print('v0.3.2\n简化代码\n修复了输入番剧视频号标题显示不完整的Bug')
                print('v0.3.5\n番剧查询分为两部分，可使用ss或md，暂不支持ep代码')
                print('v0.4.0\nMode1增加了一些信息（多引用了一个API）')
                print('v0.4.4\n解决了查询番剧时报错的Bug\n增加了查询直播功能')
                print('已知Bug：\n查询直播间100%会被拦截（返回错误码-412）（未解决）')
                print('v0.4.5\n程序运行开始时检验插件是否安装到位，如果没有则出现提示')
                print('v0.5.0\n修复了视频简介显示不正常的问题\n加强了对“神山飞羽真-XrossSaber”的抵制力度')
                print('v0.5.1\n调整了更新日志的顺序，使最新更新置于最下方')
                print('v0.5.2\n解决了命令行模式下无法看到插件检查文本的问题')
                print('v0.5.3\n启动程序时显示当前日期和时间')
                print('v0.5.6\n主界面和Mode1添加英文')
                print('已知bug：\n使用Mode2必定出现AttributeError而无法使用，一直报错（未解决）')
                print('v0.5.7\nMode1修复英文歧义文本\nMode2增加英文（然而并没有什么用）')
                print('v0.5.8\n修复了Mode2和Mode3不提示“不加av或BV按av号算”的bug\nMode3部分增加英文')
                print('v0.6.0\nMode3完全增加英文')
                print('v0.6.2\nMode4完全增加英文\nMode3和Mode4可显示网站，便于打开网址')
                print('v0.6.3\nMode1增加用户等级\n修复了Mode1输入UID0后程序报错的bug')
                print('v0.6.5\n插件没有安装到位时可尝试自动安装\n增强兼容性\nMode5增加英文')
                print('“关于此程序”界面完全增加英文')
                print('v0.6.8\n更新日志增加英文')
                print('v0.7.0\nMode1增加用户签名\n修复了Mode1查询某些UID时报错的Bug\n暂时删除了Mode2\nMode6增加英文')
                print('v0.7.3\n修复Mode5和Mode6查询某些番剧时报错的Bug')
                print('v0.7.5\nMode8已完善，现在可以使用了')
                print('v0.7.6\nMode7增加英文')
                print('v0.7.7\nMode1；Mode2；关于此程序增加繁体中文\n已知Bug：未增加繁体中文的模式无法正常显示文字，将来语言完全增加后会修复，目前可以暂时使用其他语言')
                print('v0.7.9\nMode3、Mode4和Mode8增加繁体中文\n修复了用户签名出现\\n的情况')
                print('v0.8.0\nMode5增加繁体中文\n修复了更改语言时选择繁体中文后列表无限循环闪屏的问题')
                print('v0.8.2\nMode6增加繁体中文\n修复Mode7请求被拦截时无限循环闪屏的问题')
                print('v0.8.3\nMode1根据最近B站活动，“加了1天”文本现已增加其他语言')
                print('v0.8.4\n查询用户信息不再显示大串字符')
                back=input('输入-1退出，-2返回->')
            elif lang==2:
                print('Update log: (Attention: Surprises\' content updates won\'t be embodied here)')
                print('v0.0.0\nThe first version')
                print('Basic features: Inquiring usernames; Inquiring videos\' titles; Inquiring columns\' titles; Inquiring audio titles')
                print('v0.1.0\nBasically improved most of functions; Supported inquiring users\' info\nBecouse audio inquiring can\'t run normally, we temporarily deleted it')
                print('v0.1.1\nFixed the bug in choosing mode\nAdded notes in "About this program" site')
                print('v0.2.0\nFixed some bugs in the program\n'+ \
                      'Inquiring video; column; program supported inputing number directly')
                print('Mode1 and Mode6 were merged\nAdded surprises in Mode1')
                print('v0.2.6\nSupported inquiring videos\' info\nKnown bug: ')
                print('When you\'re inquiring some of the programs, title can\'t show completely (solved)')
                print('v0.3.0\nSupported inquiring columns\' info\nFixed the bug of showing wrong BV ID in Mode3')
                print('v0.3.1\nAdded the feature of inquiring videos\' danmaku\nFixed the situation of appearing "\\n" in the video introductions')
                print('v0.3.2\nSimplified code\nFixed the bug of uncompletely title in inquiring some programs')
                print('v0.3.5\nProgram inquiring has divided into two parts, you can input SS ID or MD ID, but you cannot input EP ID temporarily')
                print('v0.4.0\nMode1 was added some info (One more API was referenced)')
                print('v0.4.4\nSolved the bug that the error was reported when inquiring the program\nAdded the feature of inquiring live streaming room')
                print('Known bug: \nInquiring live streaming room will be intercepted certainly (returns error code -412) (unsolved)')
                print('v0.4.5\nWhen the program starts, we\'ll check whether the plugin is installed in place, if not, a prompt will appear')
                print('v0.5.0\nFixed the problem that the video introduction is not displayed properly\nThe boycotting strength to "神山飞羽真-XrossSaber" was strengthened')
                print('v0.5.1\nAdjusted the order of the update log so that the latest update is placed at the bottom')
                print('v0.5.2\nSolved the problem that the plugin check text could not be seen in the command line mode')
                print('v0.5.3\nDisplay the current date and time when starting the program')
                print('v0.5.6\nMain interface and Mode1 added English')
                print('Known bug: \nAttributeError must occur when using Mode2 and cannot be used, and the error is reported all the time (unsolved)')
                print('v0.5.7\nFixed English ambiguous text in Mode1\nMode2 added English (However, it is of no use)')
                print('v0.5.8\nFixed the bug that Mode2 and Mode3 did not prompt "If you don\'t add av or BV at first, we\'ll regard it as an AV ID"\nMode3 partially added English')
                print('v0.6.0\nMode3 completely added English')
                print('v0.6.2\nMode4 completely added English\nMode3 and Mode4 can show the link so that you can open the link faster')
                print('v0.6.3\nMode1 added users\' level\nFixed the bug that the program reported an error after inputting UID0 in Mode1')
                print('v0.6.5\nIf the plugin is not installed in place, we\'ll try to install it automatically\nEnhanced program\'s compatibility\nMode5 added English')
                print('"About this program" site completely added English')
                print('v0.6.8\nUpdate log added English')
                print('v0.7.0\nMode1 added users\' sign\nFixed the bug that the program reported an error after inputting certain UIDs in Mode1\nWe temporarily deleted Mode2\nMode6 added English')
                print('v0.7.3\nFixed the bug that the program reported an error after inputting certain program IDs in Mode5 and Mode6')
                print('v0.7.5\nMode8 is complete, now, you can use it')
                print('v0.7.6\nMode7 added English')
                print('v0.7.7\nMode1, Mode2, "About this program" added Traditional Chinese\nKnown bug: The text cannot be displayed normally in the mode without adding Traditional Chinese. It will be fixed after the full addition of Traditional Chinese in the future, and other languages can be used temporarily.')
                print('v0.7.9\nMode3, Mode4 and Mode8 added Traditional Chinese\nFixed the situation of appearing "\\n" in the users\' signs')
                print('v0.8.0\nMode5 added Traditional Chinese\nFixed an infinite looping splash screen after selecting Traditional Chinese when changing the language')
                print('v0.8.2\nMode6 added Traditional Chinese\nFixed an infinite looping splash screen after the request is intercepted in Mode7')
                print('v0.8.3\nAccording to bilibili recent activity, the text "Added 1 day" now added other languages')
                print('v0.8.4\nProgram won\'t show a lot of characters when inquiring Users\' info')
                back=input('Input -1 to exit and -2 to return->')
            while back!='-1' and back!='-2':
                if lang==1:
                    back=input('请重新输入->')
                elif lang==2:
                    back=input('Please input again->')
        elif mode==11:
            #i=os.system("cls")
            lan=lang
            print('1.简体中文')
            print('2.English')
            print('3.繁體中文')
            if lang==1:
                lang=input('请输入语言代码')
            elif lang==2:
                lang=input('Enter the language value')
            elif lang==3:
                lang=input('請輸入語言代碼')
            while lang!='1' and lang!='2' and lang!='3':
                #i=os.system("cls")
                print('1.简体中文')
                print('2.English')
                print('3.繁體中文')
                if lan==1:
                    lang=input('数据无效，请重新输入语言代码')
                elif lan==2:
                    lang=input('Invalid value, please enter the language value again')
                elif lan==3:
                    lang=input('數據無效，請重新輸入語言代碼')
            else:
                lang=int(lang)
                back='-2'
        elif mode==114514 or mode==1919810 or mode==1919 or mode==1145141919810:
            if lang==2:
                print('Attention: this place is not able to show English')
            import time
            if lang==3:
                inm='你的電腦被野獸先輩入侵力'
            else:
                inm='你的电脑被野兽先辈入侵力'
            for im in inm:
                print(im+' ',end='')
                time.sleep(0.5)
            i=os.system('"inm.mp4')
            p114514=print
            print()
            time.sleep(18)
            if lang==3:
                mni='太臭了，這電腦不能要了'
            else:
                mni='太臭了，这电脑不能要了'
            back='-2'
            for im in mni:
                p114514(im+' ',end='')
                time.sleep(0.5)
            print()
