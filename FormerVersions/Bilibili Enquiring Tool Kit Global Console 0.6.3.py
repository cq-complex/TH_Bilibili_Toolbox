import os
import datetime
excerr=0
try:
    from pip._internal import main
except Exception:
    excerr=1
i=os.system("cls")
print('语言列表：')
print('1.简体中文')
print('2.English')
lang=input('请输入语言代码（默认为1.中文）')
if lang=='':
    lang='1'
while lang!='1' and lang!='2':
    i=os.system("cls")
    print('输入无效，请重新输入')
    print('语言列表：')
    print('1.简体中文')
    print('2.English')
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
    i=os.system("cls") # 清空屏幕（仅限命令行模式）
    try:
        import requests
    except Exception:
        if lang==1:
            print('警告：未安装requests插件！即将尝试安装！')
        elif lang==2:
            print('Warning: The plugin \"requests\" isn\'t installed! About to try to install!')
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
        if excerr==0:
            main.main(['install', 'BeautifulSoup4'])
        else:
            os.system('pip install Beautifulsoup4')
    try:
        from bilibili_api import video
    except Exception:
        if lang==1:
            print('警告：未安装bilibili_api插件！即将尝试安装！')
        elif lang==2:
            print('Warning: The plugin \"bilibili_api\" isn\'t installed! About to try to install!')
        if excerr==0:
            main.main(['install', 'bilibili_api'])
        else:
            os.system('pip install bilibili_api')
    if lang==1:
        dt=datetime.datetime.now()
        print('B站查询实用工具 by 隔壁老王ag version 0.6.3 测试版')
        print(dt.strftime('当前日期：%Y年%m月%d日 时间：%H:%M:%S 星期：%A'))
        print('1:查询用户信息')
        print('2:获取视频弹幕（需安装bilibili_api by Passkou）')
        print('3:查询视频信息（AV号和BV号互转选我）')
        print('4:查询专栏信息')
        print('5:查询番剧名称(ss)')
        print('6:查询番剧名称(md)')
        print('7:查询用户直播间')
        print('8:获取APP首页壁纸（开发中）')
        print('9:关于此程序')
        print('10:更新日志')
        print('11:更改语言')
        print('0:退出')
        mode=input('输入模式序号->')
    elif lang==2:
        dt=datetime.datetime.now()
        print('Bilibili inquiring useful tool by 隔壁老王ag version 0.6.3 Insider')
        print(dt.strftime('Date：%m-%d-%Y Time：%H:%M:%S Week：%A'))
        print('1:Inquiring users\' info')
        print('2:Getting video danmaku（Requires bilibili_api by Passkou）')
        print('3:Inquiring videos\' info (Choose me if you need to conversion AV number to BV number)')
        print('4:Inquiring columns\'(passages\') info')
        print('5:Inquiring programs\' info (ss)')
        print('6:Inquiring programs\' info (md)')
        print('7:Inquiring users\' live streaming room')
        print('8:Getting APP home wallpapers (Developing)')
        print('9:About this program')
        print('10:Update log')
        print('11:Change language')
        print('0:Exit')
        mode=input('Input mode value->')
    while mode!='0' and mode!='1' and mode!='2' and mode!='3' and mode!='4' \
           and mode!='5' and mode!='6' and mode!='7' and mode!='8' \
           and mode!='9' and mode!='114514' and mode!='1919810' \
           and mode!='1919' and mode!='1145141919810' \
           and mode!='10' and mode!='11': # 输入不符合条件的数据
        i=os.system("cls")
        if lang==1:
            dt=datetime.datetime.now()
            print('数据无效，请重新输入')
            print(dt.strftime('当前日期：%Y年%m月%d日 时间：%H:%M:%S 星期：%A'))
            print('1:查询用户信息')
            print('2:获取视频弹幕（需安装bilibili_api by Passkou）')
            print('3:查询视频信息（AV号和BV号互转选我）')
            print('4:查询专栏信息')
            print('5:查询番剧名称(ss)')
            print('6:查询番剧名称(md)')
            print('7:查询用户直播间')
            print('8:获取APP首页壁纸（开发中）')
            print('9:关于此程序')
            print('10:更新日志')
            print('11:更改语言')
            print('0:退出')
            mode=input('输入模式序号->')
        elif lang==2:
            dt=datetime.datetime.now()
            print('Invalid value, please input again')
            print(dt.strftime('Date：%m-%d-%Y Time：%H:%M:%S Week：%A'))
            print('1:Inquiring users\' info')
            print('2:Getting video danmaku（Requires bilibili_api by Passkou）')
            print('3:Inquiring videos\' info (Choose me if you need to conversion AV number to BV number)')
            print('4:Inquiring columns\'(passages\') info')
            print('5:Inquiring programs\' info (ss)')
            print('6:Inquiring programs\' info (md)')
            print('7:Inquiring users\' live streaming room')
            print('8:Getting APP home wallpapers (Developing)')
            print('9:About this program')
            print('10:Update log')
            print('11:Change language')
            print('0:Exit')
            mode=input('Input mode value->')
    mode=int(mode)
    if mode!=0:
        if mode==1: #查询用户信息
            import requests # 添加requests模块（需要用pip安装）
            i=os.system("cls")
            if lang==1:
                uid=input('输入B站UID，输-1退出，输-2返回->')
            elif lang==2:
                uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
            while uid!='-1' and uid!='-2':
                i=os.system("cls") # 开始运算
                from bs4 import BeautifulSoup # 添加BS4模块（需要下载安装）
                url='https://space.bilibili.com/'+uid
                page=requests.get(url)
                soup=BeautifulSoup(page.content,'html.parser')
                title=soup.title.text # 以前用于获取空间标题以获取用户名称，目前用于验证用户状态
                url3='http://api.bilibili.com/x/space/acc/info?mid='+uid
                page3=requests.get(url3)
                soup3=BeautifulSoup(page3.content,'html.parser')
                soup3=str(soup3)
                if title[0:3]=='出错啦' and uid!='2181444':
                    if lang==1:
                        print('<用户不存在或已注销，或是输入了非法的UID>\n')
                        uid=input('输入B站UID，输-1退出，输-2返回->->')
                    elif lang==2:
                        print('<The user isn\'t existing or is logged out, or the UID is invalid>\n')
                        uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
                elif uid=='':
                    if lang==1:
                        print('<禁止为空，请重新输入>')
                        uid=input('输入B站UID，输-1退出，输-2返回->')
                    elif lang==2:
                        print('<Prohibited to be empty, please input again>')
                        uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
                elif str(soup3)=='{"code":-400,"message":"请求错误","ttl":1}':
                    if lang==1:
                        print('<请求错误>\n')
                        uid=input('输入B站UID，输-1退出，输-2返回->')
                    elif lang==2:
                        print('<Request error>\n')
                        uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
                else:
                    url3='http://api.bilibili.com/x/space/acc/info?mid='+uid
                    page3=requests.get(url3)
                    soup3=BeautifulSoup(page3.content,'html.parser')
                    soup3=str(soup3)
                    nm=soup3[soup3.index('"name":'):soup3.index('","sex"')][8:]
                    sx=soup3[soup3.index('"sex":'):soup3.index('","face"')][7:]
                    ban=soup3[soup3.index('"silence":'):soup3.index(',"birthday"')][10:]
                    lv=soup3[soup3.index('"level":'):soup3.index(',"jointime"')][8:]
                    if ban=='0':
                        if lang==1:
                            ban='正常'
                        elif lang==2:
                            ban='Normal'
                    elif ban=='1':
                        if lang==1:
                            ban='被封禁'
                        elif lang==2:
                            ban='Banned'
                    vipsit=soup3[soup3.index('"text":'):soup3.index('","label_theme"')][8:]
                    if vipsit=='':
                        if lang==1:
                            vipsit='<未开通大会员或已过期>'
                        elif lang==2:
                            vipsit='<The big member isn\'t opened or is out of date>'
                    offic=soup3[soup3.index('"role":'):soup3.index(',"title"')][7:]
                    offic=int(offic)
                    if offic==0:
                        if lang==1:
                            offic='<未认证>'
                        elif lang==2:
                            offic='<Uncertificated>'
                    elif 1<=offic<=2:
                        if lang==1:
                            offic='个人认证'
                        elif lang==2:
                            offic='Personal certification'
                    elif 3<=offic<=6:
                        if lang==1:
                            offic='机构认证'
                        elif lang==2:
                            offic='Institutional certification'
                    if lang==1:
                        print('用户名：'+nm) # 输出数据
                        print('UID：'+uid)
                    elif lang==2:
                        print('Username: '+nm) # 输出数据
                        print('UID: '+uid)
                    if lang==2:
                        if vipsit=='大会员':
                            vipsit='Big member'
                        elif vipsit=='年度大会员':
                            vipsit='Annual big member'
                        elif vipsit=='十年大会员':
                            vipsit='Ten years big member'
                        elif vipsit=='百年大会员':
                            vipsit='Centennial big member'
                        if sx=='男':
                            sx='Male'
                        elif sx=='女':
                            sx='Female'
                        elif sx=='保密':
                            sx='Keep secret'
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
                        print('等级：'+lv)
                        print('B站空间：'+url)
                    elif lang==2:
                        print('Gender: '+sx)
                        print('Big member situation: '+vipsit)
                        print('Certification situation: '+offic)
                        print('Account situation: '+ban)
                        print('Fan amount: '+fans)
                        print('Follow amount: '+follow)
                        print('Level: '+lv)
                        print('Bilibili space: '+url)
                    # 彩蛋部分
                    if uid=='347752309': # 隔壁老王ag
                        if lang==1:
                            print('支持一下程序作者呗：'+url)
                        elif lang==2:
                            print('Support the programmer: '+url)
                    elif uid=='42561463': # 浑元Rysn
                        if lang==1:
                            print('老中东悍匪了（')
                        elif lang==2:
                            print('Middle East Gangster(')
                    elif uid=='777536': # LexBurner
                        if lang==1:
                            print('祝蕾皇粉丝早日冲'+str(int(fans[0:1])-1)+'00万嗷')
                        elif lang==2:
                            print('Hope Lex\'s fans amount drops below '+str(int(fans[0:1])-1)+' million earlier!')
                    elif uid=='517327498': # 罗翔说刑法
                        if lang==1:
                            print('张三：危')
                        elif lang==2:
                            print('Zhang San is in danger!')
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
                    elif uid=='114514' or uid=='1919810': # 田所こうじ;菲丽克丝酱
                        if lang==1:
                            print('B 站 靓 号 （迫真）')
                        elif lang==2:
                            print('Smelly account number in bilibili')
                    elif uid=='114513' or uid=='114515' or uid=='1919' or uid=='810':
                        # 熊猫墨竹;水果宾治;葉梵音;Grigor
                        if uid==1:
                            print(uid+'(察觉)')
                        elif lang==2:
                            print(uid+'(ん?)')
                    elif uid=='208259' or uid=='2' or uid=='1': # 陈睿;碧诗;bishi
                        if uid==1:
                            print('封 号 斗 罗')
                        elif lang==2:
                            print('Account banning Douluo')
                    elif uid=='110902178': # Hinata老王
                        if uid==1:
                            print('作者的伙伴（迫真')
                        elif lang==2:
                            print('Programmer\'s partner (')
                    elif uid=='326499679': # 哔哩哔哩漫画
                        if uid==1:
                            print('B站粉丝之王（确信）')
                        elif lang==2:
                            print('The fans king in bilibili (Convinced)')
                    elif uid=='6823116': # 壁纸娘
                        if uid==1:
                            print('获取B站官方壁纸：https://space.bilibili.com/6823116/dynamic')
                        elif lang==2:
                            print('Get the official wallpapers of bilibili: https://space.bilibili.com/6823116/dynamic')
                    if lang==1:
                        uid=input('输入B站UID，输-1退出，输-2返回->')
                    elif lang==2:
                        uid=input('Input bilibili UID, input -1 to exit and -2 to return->')
        elif mode==2: #获取视频弹幕（需安装bilibili_api by Passkou）
            from bilibili_api import video # 添加bilibili_api模块（由Passkou制作，需要用pip安装）
            i=os.system("cls")
            if lang==1:
                vid=input('输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2返回->')
            elif lang==2:
                vid=input('Input bilibili video av number or BV number (if you don\'t add av or BV at first, we\'ll regard it as an av number), input -1 to exit and -2 to return->')
            while vid[0:2]!='av' and vid[0:2]!='BV' and vid[0:2]!='bv' and vid[0:1]!='0' and vid[0:1]!='1' \
                  and vid[0:1]!='2' and vid[0:1]!='3' and vid[0:1]!='4' and vid[0:1]!='5' and vid[0:1]!='6' \
                  and vid[0:1]!='7' and vid[0:1]!='8' and vid[0:1]!='9' and vid!='-1' and vid!='-2':
                i=os.system("cls")
                if lang==1:
                    print('请重新输入')
                    vid=input('输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2返回->')
                elif lang==2:
                    print('Please input again')
                    vid=input('Input bilibili video av number or BV number (if you don\'t add av or BV at first, we\'ll regard it as an av number), input -1 to exit and -2 to return->')
            else:
                while vid!='-1' and vid!='-2':
                    i=os.system("cls")
                    if vid[0:2]=='BV' or vid[0:2]=='bv':
                        Bvid=vid
                    elif vid[0:2]=='av':
                        Aid=vid[2:]
                    elif vid[0:1]=='0' or vid[0:1]=='1' or vid[0:1]=='2' or vid[0:1]=='3' or vid[0:1]=='4' \
                         or vid[0:1]=='5' or vid[0:1]=='6' or vid[0:1]=='7' or vid[0:1]=='8' or vid[0:1]=='9':
                        Aid=vid
                    err=0
                    if vid[0:2]=='BV' or vid[0:2]=='bv':
                        try:
                            info=video.get_video_info(bvid=Bvid)
                        except Exception as ex:
                            if lang==1:
                                print('<视频不存在或视频号非法，BV号必须加BV>')
                            elif lang==2:
                                print('<The video isn\'t existing or the video number is illegal, you must insert \"BV\" before the BV number>')
                            err=1
                    elif vid[0:2]=='av' or vid[0:1]=='0' or vid[0:1]=='1' or vid[0:1]=='2' or vid[0:1]=='3' or vid[0:1]=='4' \
                         or vid[0:1]=='5' or vid[0:1]=='6' or vid[0:1]=='7' or vid[0:1]=='8' or vid[0:1]=='9':
                        try:
                            info=video.get_video_info(aid=Aid)
                        except Exception as ex:
                            if lang==1:
                                print('<视频不存在或视频号非法，BV号必须加BV>')
                            elif lang==2:
                                print('<The video isn\'t existing or the video number is illegal, you must insert \"BV\" before the BV number>')
                            err=1
                    if err!=1:
                        page_id=info['pages'][0]['cid']
                        if vid[0:2]=='BV' or vid[0:2]=='bv':
                            danmakus=video.get_danmaku(bvid=Bvid,page_id=page_id)
                        elif vid[0:2]=='av' or vid[0:1]=='0' or vid[0:1]=='1' or vid[0:1]=='2' or vid[0:1]=='3' or vid[0:1]=='4' \
                             or vid[0:1]=='5' or vid[0:1]=='6' or vid[0:1]=='7' or vid[0:1]=='8' or vid[0:1]=='9':
                            danmakus=video.get_danmaku(aid=Aid,page_id=page_id)
                        if lang==1:
                            cancel=input('即将开始获取视频'+vid+'的弹幕，按回车开始，按-1取消')
                        elif lang==2:
                            cancel=input('We\'ll start to get the danmaku of video'+vid+', press Enter to start and press 1 to cancel')
                        if cancel!='-1':
                            for dm in danmakus:
                                print(str(dm))
                            if lang==1:
                                print('获取完成')
                            elif lang==2:
                                print('Successfully getting danmaku')
                        else:
                            if lang==1:
                                print('<操作已被取消>')
                            elif lang==2:
                                print('<Operation canceled>')
                    if lang==1:
                        vid=input('输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2返回->')
                    elif lang==2:
                        vid=input('Input bilibili video av number or BV number (if you don\'t add av or BV at first, we\'ll regard it as an av number), input -1 to exit and -2 to return->')
                    while vid[0:2]!='av' and vid[0:2]!='BV' and vid[0:2]!='bv' and vid[0:1]!='0' and vid[0:1]!='1' \
                          and vid[0:1]!='2' and vid[0:1]!='3' and vid[0:1]!='4' and vid[0:1]!='5' and vid[0:1]!='6' \
                          and vid[0:1]!='7' and vid[0:1]!='8' and vid[0:1]!='9' and vid!='-1' and vid!='-2':
                        i=os.system("cls")
                        if lang==1:
                            print('请重新输入')
                            vid=input('输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2返回->')
                        elif lang==2:
                            print('Please input again')
                            vid=input('Input bilibili video av number or BV number (if you don\'t add av or BV at first, we\'ll regard it as an av number), input -1 to exit and -2 to return->')
        elif mode==3:
            import requests
            i=os.system("cls")
            if lang==1:
                vid=input('输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2返回->')
            elif lang==2:
                vid=input('Input bilibili video av number or BV number (if you don\'t add av or BV at first, we\'ll regard it as an av number), input -1 to exit and -2 to return->')
            while vid[0:2]!='av' and vid[0:2]!='BV' and vid[0:2]!='bv' and vid[0:1]!='0' and vid[0:1]!='1' \
                  and vid[0:1]!='2' and vid[0:1]!='3' and vid[0:1]!='4' and vid[0:1]!='5' and vid[0:1]!='6' \
                  and vid[0:1]!='7' and vid[0:1]!='8' and vid[0:1]!='9' and vid!='-1' and vid!='-2':
                i=os.system("cls")
                if lang==1:
                    print('请重新输入')
                    vid=input('输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2返回->')
                elif lang==2:
                    print('Please input again')
                    vid=input('Input bilibili video av number or BV number (if you don\'t add av or BV at first, we\'ll regard it as an av number), input -1 to exit and -2 to return->')
            else:
                while vid!='-1' and vid!='-2':
                    i=os.system("cls")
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
                        i=os.system("cls")
                        if lang==1:
                            print('<视频不存在或视频号非法，BV号必须加BV>')
                            vid=input('输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2返回->')
                        elif lang==2:
                            print('<The video isn\'t existing or the video number is illegal, you must insert \"BV\" before the BV number>')
                            vid=input('Input bilibili video av number or BV number (if you don\'t add av or BV at first, we\'ll regard it as an av number), input -1 to exit and -2 to return->')
                        while vid[0:2]!='av' and vid[0:2]!='BV' and vid[0:2]!='bv' and vid[0:1]!='0' and vid[0:1]!='1' \
                              and vid[0:1]!='2' and vid[0:1]!='3' and vid[0:1]!='4' and vid[0:1]!='5' and vid[0:1]!='6' \
                              and vid[0:1]!='7' and vid[0:1]!='8' and vid[0:1]!='9' and vid!='-1' and vid!='-2':
                            if lang==1:
                                vid=input('请重新输入->')
                            elif lang==2:
                                vid=input('Please input again->')
                    else:
                        i=os.system("cls")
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
                            print('AV number: av'+avid)
                            print('BV number: '+vid[1:13])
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
                            vid=input('Input bilibili video av number or BV number (if you don\'t add av or BV at first, we\'ll regard it as an av number), input -1 to exit and -2 to return->')
                        while vid[0:2]!='av' and vid[0:2]!='BV' and vid[0:2]!='bv' and vid[0:1]!='0' and vid[0:1]!='1' \
                              and vid[0:1]!='2' and vid[0:1]!='3' and vid[0:1]!='4' and vid[0:1]!='5' and vid[0:1]!='6' \
                              and vid[0:1]!='7' and vid[0:1]!='8' and vid[0:1]!='9' and vid!='-1' and vid!='-2':
                            if lang==1:
                                vid=input('请重新输入->')
                            elif lang==1:
                                vid=input('Please input again->')
                else:
                    print()
        elif mode==4:
            import requests
            i=os.system("cls")
            if lang==1:
                cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
            elif lang==2:
                cid=input('Input bilibili column cv number, input -1 to exit and -2 to return->')
            while cid[0:2]!='cv' and cid[0:2]!='CV' and cid!='-1' and cid[0:1]!='0' and cid[0:1]!='1' \
                  and cid[0:1]!='2' and cid[0:1]!='3' and cid[0:1]!='4' and cid[0:1]!='5' and cid[0:1]!='6' \
                  and cid[0:1]!='7' and cid[0:1]!='8' and cid[0:1]!='9' and cid!='error' and cid!='-2':
                i=os.system("cls")
                if lang==1:
                    print('请重新输入')
                    cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
                elif lang==2:
                    print('Please input again')
                    cid=input('Input bilibili column cv number, input -1 to exit and -2 to return->')
            else:
                while cid!='-1' and cid!='-2':
                    i=os.system("cls")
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
                        i=os.system("cls")
                        if lang==1:
                            print('<没十年脑血栓想不出这么输>')
                            cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
                        elif lang==2:
                            print('<It\'s hard to come up with this idea without a cerebral thrombosis for 10 years>')
                            cid=input('Input bilibili column cv number, input -1 to exit and -2 to return->')
                        while cid[0:2]!='cv' and cid[0:2]!='CV' and cid!='-1' and cid[0:1]!='0' and cid[0:1]!='1' \
                            and cid[0:1]!='2' and cid[0:1]!='3' and cid[0:1]!='4' and cid[0:1]!='5' and cid[0:1]!='6' \
                            and cid[0:1]!='7' and cid[0:1]!='8' and cid[0:1]!='9' and cid!='error' and cid!='-2':
                            i=os.system("cls")
                            if lang==1:
                                print('请重新输入')
                                cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
                            elif lang==2:
                                print('Please input again')
                                cid=input('Input bilibili column cv number, input -1 to exit and -2 to return->')
                    elif title[0:len(title)-7]=='出错啦' or title=='什么都没找到':
                        i=os.system("cls")
                        if lang==1:
                            print('<专栏不存在或输入了非法的cv号>')
                            cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
                        elif lang==2:
                            print('<The column isn\'t existing or the inputed cv number is illegal>')
                            cid=input('Input bilibili column cv number, input -1 to exit and -2 to return->')
                        while cid[0:2]!='cv' and cid[0:2]!='CV' and cid!='-1' and cid[0:1]!='0' and cid[0:1]!='1' \
                            and cid[0:1]!='2' and cid[0:1]!='3' and cid[0:1]!='4' and cid[0:1]!='5' and cid[0:1]!='6' \
                            and cid[0:1]!='7' and cid[0:1]!='8' and cid[0:1]!='9' and cid!='error' and cid!='-2':
                            i=os.system("cls")
                            if lang==1:
                                print('请重新输入')
                                cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
                            elif lang==2:
                                print('Please input again')
                                cid=input('Input bilibili column cv number, input -1 to exit and -2 to return->')
                    else:
                        i=os.system("cls")
                        if cid[0:2]=='cv' or cid[0:2]=='CV':
                            cid=cid[2:]
                        elif cid[0:1]=='0' or cid[0:1]=='1' or cid[0:1]=='2' or cid[0:1]=='3' or cid[0:1]=='4' \
                             or cid[0:1]=='5' or cid[0:1]=='6' or cid[0:1]=='7' or cid[0:1]=='8' or cid[0:1]=='9':
                            cid=cid
                        url2='https://api.bilibili.com/x/article/viewinfo?id='+cid
                        page2=requests.get(url2)
                        soup2=BeautifulSoup(page2.content,'html.parser')
                        soup2=str(soup2)[93:]
                        tit=soup2[soup2.index('"title":'):soup2.index(',"banner_url"')][8:]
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
                            print('CV number: cv'+cid)
                            print('Read amount: '+view)
                            print('Replies amount: :'+reply)
                            print('Likes amount: '+like)
                            print('Coin amount: '+coin)
                            print('Favorite amount: '+favo)
                            print('UP master\'s name: '+auth)
                            print('UP master\'s UID：'+authid)
                            print('Column link: https://www.bilibili.com/read/cv'+cid)
                            print('UP master\'s bilibili space: https://space.bilibili.com/'+authid)
                            cid=input('Input bilibili column cv number, input -1 to exit and -2 to return->')
                        while cid[0:2]!='cv' and cid[0:2]!='CV' and cid!='-1' and cid[0:1]!='0' and cid[0:1]!='1' \
                            and cid[0:1]!='2' and cid[0:1]!='3' and cid[0:1]!='4' and cid[0:1]!='5' and cid[0:1]!='6' \
                            and cid[0:1]!='7' and cid[0:1]!='8' and cid[0:1]!='9' and cid!='error' and cid!='-2':
                            i=os.system("cls")
                            if lang==1:
                                print('请重新输入')
                                cid=input('输入B站专栏cv号，输-1退出，输-2返回->')
                            elif lang==2:
                                print('Please input again')
                                cid=input('Input bilibili column cv number, input -1 to exit and -2 to return->')
                else:
                    print()
        elif mode==5:
            import requests
            i=os.system("cls")
            if lang==1:
                bid=input('输入B站番剧ss代码，输-1退出，输-2返回->')
            elif lang==2:
                bid=input('Input bilibili program SS number, input -1 to exit and -2 to return->')
            while bid[0:2]!='ss' and bid[0:1]!='0' and bid[0:1]!='1' \
                  and bid[0:1]!='2' and bid[0:1]!='3' and bid[0:1]!='4' and \
                  bid[0:1]!='5' and bid[0:1]!='6' \
                  and bid[0:1]!='7' and bid[0:1]!='8' and bid[0:1]!='9' and \
                  bid!='-1' and bid!='-2':
                i=os.system("cls")
                print('请重新输入')
                bid=input('输入B站番剧ss代码，输-1退出，输-2返回->')
            else:
                while bid!='-1' and bid!='-2':
                    i=os.system("cls")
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
                        print('<番剧不存在或下架>')
                        bid=input('输入B站番剧ss代码，输-1退出，输-2返回->')
                        while bid[0:2]!='ss' and bid[0:1]!='0' and bid[0:1]!='1' \
                            and bid[0:1]!='2' and bid[0:1]!='3' and bid[0:1]!='4' and bid[0:1]!='5' and bid[0:1]!='6' \
                            and bid[0:1]!='7' and bid[0:1]!='8' and bid[0:1]!='9' and bid!='-1' and bid!='-2':
                            i=os.system("cls")
                            print('请重新输入')
                            bid=input('输入B站番剧ss代码，输-1退出，输-2返回->')
                    else:
                        if bid[0:2]=='ss':
                            bid=bid[2:]
                        else:
                            bid=bid
                        url2='http://api.bilibili.com/pgc/view/web/season?season_id='+bid
                        page2=requests.get(url2)
                        soup2=BeautifulSoup(page2.content,'html.parser')
                        soup2=str(soup2)
                        eva=soup2[soup2.index('"evaluate":'):soup2.index('","jp_title":')][12:]
                        eva=eva.replace('\\n','\n')
                        shortit=soup2[-520:]
                        tit=shortit[shortit.index('"title":'):shortit.index('","total"')][9:]
                        view=shortit[shortit.index('"views":'):shortit.index('},"status"')][8:]
                        fav=shortit[shortit.index('"favorites":'):shortit.index(',"likes"')][12:]
                        coin=shortit[shortit.index('"coins":'):shortit.index(',"danmakus"')][8:]
                        dmk=shortit[shortit.index('"danmakus":'):shortit.index(',"favorite"')][11:]
                        mid=soup2[soup2.index('"media_id":'):soup2.index(',"mode":')][11:]
                        try:
                            sc=soup2[soup2.index('"score":'):soup2.index('},"record"')][8:]
                        except ValueError:
                            sc='<暂无评分>'
                        tot=shortit[shortit.index('"total":'):shortit.index(',"type"')][8:]
                        if tot=='-1':
                            tot='<未完结>'
                        if len(view)>20:
                            view=view[:view.index('}}],"series"')]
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
                        while bid[0:2]!='ss' and bid[0:1]!='0' and bid[0:1]!='1' \
                            and bid[0:1]!='2' and bid[0:1]!='3' and bid[0:1]!='4' and bid[0:1]!='5' and bid[0:1]!='6' \
                            and bid[0:1]!='7' and bid[0:1]!='8' and bid[0:1]!='9' and bid!='-1' and bid!='-2':
                            i=os.system("cls")
                            print('请重新输入')
                            bid=input('输入B站番剧ss代码，输-1退出，输-2返回->')
        elif mode==6:
            import requests
            i=os.system("cls")
            mid=input('输入B站番剧md代码，输-1退出，输-2返回->')
            while mid[0:2]!='md' and mid[0:1]!='0' and mid[0:1]!='1' \
                  and mid[0:1]!='2' and mid[0:1]!='3' and mid[0:1]!='4' \
                  and mid[0:1]!='5' and mid[0:1]!='6' and mid[0:2]!='MD'\
                  and mid[0:1]!='7' and mid[0:1]!='8' and mid[0:1]!='9' \
                  and mid!='-1' and mid!='-2' and mid[0:2]!='Md' and mid[0:2]!='mD':
                i=os.system("cls")
                print('请重新输入')
                mid=input('输入B站番剧md代码，输-1退出，输-2返回->')
            else:
                while mid!='-1' and mid!='-2':
                    i=os.system("cls")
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
                        print('<番剧不存在或下架>')
                        mid=input('输入B站番剧md代码，输-1退出，输-2返回->')
                        while mid[0:2]!='md' and mid[0:1]!='0' and mid[0:1]!='1' \
                          and mid[0:1]!='2' and mid[0:1]!='3' and mid[0:1]!='4' \
                          and mid[0:1]!='5' and mid[0:1]!='6' and mid[0:2]!='MD'\
                          and mid[0:1]!='7' and mid[0:1]!='8' and mid[0:1]!='9' \
                          and mid!='-1' and mid!='-2' and mid[0:2]!='Md' and mid[0:2]!='mD':
                            i=os.system("cls")
                            print('请重新输入')
                            mid=input('输入B站番剧md代码，输-1退出，输-2返回->')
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
                        eva=soup3[soup3.index('"evaluate":'):soup3.index('","jp_title":')][12:]
                        eva=eva.replace('\\n','\n')
                        shortit=soup3[-500:]
                        tit=shortit[shortit.index('"title":'):shortit.index('","total"')][9:]
                        view=shortit[shortit.index('"views":'):shortit.index('},"status"')][8:]
                        fav=shortit[shortit.index('"favorites":'):shortit.index(',"likes"')][12:]
                        coin=shortit[shortit.index('"coins":'):shortit.index(',"danmakus"')][8:]
                        dmk=shortit[shortit.index('"danmakus":'):shortit.index(',"favorite"')][12:]
                        try:
                            sc=soup3[soup3.index('"score":'):soup3.index('},"record"')][8:]
                        except ValueError:
                            sc='<暂无评分>'
                        if len(view)>20:
                            view=view[:view.index('}}],"series"')]
                        print('标题：'+tit)
                        print('ss号：'+bid)
                        print('md号：'+mid)
                        print('简介：\n'+eva)
                        print('评分：'+sc)
                        print('播放量：'+view)
                        print('弹幕数量：'+dmk)
                        print('追番数量：'+fav)
                        print('投币数量：'+coin)
                        mid=input('输入B站番剧md代码，输-1退出，输-2返回->')
                        while mid[0:2]!='md' and mid[0:1]!='0' and mid[0:1]!='1' \
                          and mid[0:1]!='2' and mid[0:1]!='3' and mid[0:1]!='4' \
                          and mid[0:1]!='5' and mid[0:1]!='6' and mid[0:2]!='MD'\
                          and mid[0:1]!='7' and mid[0:1]!='8' and mid[0:1]!='9' \
                          and mid!='-1' and mid!='-2' and mid[0:2]!='Md' and mid[0:2]!='mD':
                            i=os.system("cls")
                            print('请重新输入')
                            mid=input('输入B站番剧md代码，输-1退出，输-2返回->')
        elif mode==7:
            import requests
            i=os.system("cls")
            uid=input('输入B站UID，输-1退出，输-2返回->')
            while uid!='-1' and uid!='-2':
                i=os.system("cls")
                url='http://api.live.bilibili.com/room/v1/Room/getRoomInfoOld?mid='+uid
                from bs4 import BeautifulSoup
                page=requests.get(url)
                soup=BeautifulSoup(page.content,'html.parser')
                soup=str(soup)
                code=soup[soup.index('"code":'):soup.index(',"message"')][7:]
                if uid=='':
                    print('<禁止为空，请重新输入>')
                    uid=input('输入B站UID，输-1退出，输-2返回->->')
                elif code!='0':
                    if code=='-412':
                        print('<请求被拦截，此情况经常会出现，目前暂无解决方案>')
                    else:
                        print('<请求错误，可能是因为用户不存在或已注销，或是输入了非法的uid>')
                    uid=input('输入B站UID，输-1退出，输-2返回->')
                else:
                    room=soup[soup.index('"roomStatus":'):soup.index(',"roundStatus"')][13:]
                    rnd=soup[soup.index('"roundStatus":'):soup.index(',"liveStatus"')][14:]
                    live=soup[soup.index('"liveStatus":'):soup.index(',"url"')][13:]
                    if room=='0':
                        room='否'
                    elif room=='1':
                        room='是'
                    if rnd=='0' and live=='0':
                        lvs='未直播'
                    elif rnd=='1':
                        lvs='正在轮播'
                    elif live=='1':
                        lvs='正在直播'
                    tit=soup[soup.index('"title":'):soup.index('","cover"')][9:]
                    url2='http://api.bilibili.com/x/space/acc/info?mid='+uid
                    page2=requests.get(url2)
                    soup2=BeautifulSoup(page2.content,'html.parser')
                    soup2=str(soup2)
                    nm=soup2[soup2.index('"name":'):soup2.index('","sex"')][8:]
                    print('播主名：'+nm) # 输出数据
                    print('UID：'+uid)
                    url2='https://api.bilibili.com/x/relation/stat?vmid='+uid
                    page2=requests.get(url2)
                    soup2=BeautifulSoup(page2.content,'html.parser')
                    soup2=str(soup2)
                    fans=soup2[soup2.index('"follower":'):soup2.index('}}')][11:] # 在API中获取信息
                    follow=soup2[soup2.index('"following":'):soup2.index(',"whisper"')][12:]
                    print('粉丝数：'+fans)
                    print('关注数：'+follow)
                    print('是否拥有直播间：'+room)
                    print('直播状态：'+lvs)
                    print('直播间标题：'+tit)
        elif mode==8:
            if lang==1:
                input('正在开发，敬请期待，回车返回')
            elif lang==1:
                input('Under development, stay tuned, press enter to return')
            back='-2'
        elif mode==9:
            i=os.system("cls")
            if lang==1:
                print('程序制作：隔壁老王ag')
                print('作者空间：https://space.bilibili.com/347752309')
                print('作者QQ：2311804153，2380994809，2260344549，2792168562，2320032556')
                print('作者粉丝群：240742269')
                print('坚决抵制“神山飞羽真-XrossSaber”！')
                print('请在B站拉黑此用户并举报：https://space.bilibili.com/423310471')
                print('程序版本：0.6.3')
                print('更新时间：2021年7月2日')
                print('如果程序无法正常运行，请用pip指令下载安装requests插件和bs4插件')
                print('当前代码总行数：980')
                print('程序大小：62184字节')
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
                print('Program version: 0.6.3')
                print('Update date: Jul. 2nd, 2021')
                print('If the program can\'t run normally, please use pip command to download and install requests plugin and bs4 plugin')
                print('Current total number of lines of code: 980')
                print('Program size: 62184 Bytes')
                back=input('Input -1 to exit and -2 to return->')
                while back!='-1' and back!='-2':
                    back=input('Please input again->')
        elif mode==10:
            i=os.system("cls")
            print('更新日志：（注意：彩蛋内容的更新不会在此体现）')
            print('v0.0.0\n第一个版本')
            print('基本功能：查询用户昵称；查询视频名称；查询专栏名称；查询音频名称')
            print('v0.1.0\n基本完善了多数功能，支持查询用户信息')
            print('v0.1.1\n修复了选择模式时的bug\n关于页面添加了提示')
            print('v0.2.0\n修复了程序中存在的一些错误\n'+ \
                  '视频、专栏、番剧支持直接输入数字')
            print('Mode1和Mode6合并\nMode1中增加了彩蛋')
            print('v0.2.6\n支持查询视频信息\n已知Bug：')
            print('在输入某些番剧的视频号后，标题显示不完整（已解决）')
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
            print('“关于此程序”界面完全增加英文')
            back=input('输入-1退出，-2返回->')
            while back!='-1' and back!='-2':
                back=input('请重新输入->')
        elif mode==11:
            i=os.system("cls")
            lan=lang
            print('1.简体中文')
            print('2.English')
            if lang==1:
                lang=input('请输入语言代码')
            elif lang==2:
                lang=input('Enter the language value')
            while lang!='1' and lang!='2':
                i=os.system("cls")
                print('1.简体中文')
                print('2.English')
                if lan==1:
                    lang=input('数据无效，请重新输入输入语言代码')
                elif lan==2:
                    lang=input('Invalid value, please enter the language value again')
            else:
                lang=int(lang)
                back='-2'
        elif mode==114514 or mode==1919810 or mode==1919 or mode==1145141919810:
            if lang==2:
                print('Attention: this place is not able to show English')
            import time
            inm='你的电脑被野兽先辈入侵力'
            for im in inm:
                print(im+' ',end='')
                time.sleep(0.5)
            i=os.system('"inm.mp4')
            p114514=print
            print()
            time.sleep(18)
            mni='太臭了，这电脑不能要了'
            back='-2'
            for im in mni:
                p114514(im+' ',end='')
                time.sleep(0.5)
            print()
