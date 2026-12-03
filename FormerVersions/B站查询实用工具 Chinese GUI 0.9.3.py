#当前代码总行数：636
#程序大小：39369字节
#如果程序直接运行时，无法正常运行，请下载安装requests和bs4插件
import os
import datetime
import tkinter.messagebox
import tkinter.simpledialog
loading=tkinter.Tk()
info=tkinter.messagebox.showinfo
warn=tkinter.messagebox.showwarning
err=tkinter.messagebox.showerror
ipt=tkinter.simpledialog.askstring
btn=tkinter.Button
label=tkinter.Label
lmode=[str(i) for i in range(0,13)]+[None]
limode=[i for i in range(0,13)]
label()
def md():
	global mode
	mode=1
photo=tkinter.PhotoImage(file='ClaraCopied.png')
il=tkinter.Label(loading,image=photo)
il.pack(side=tkinter.LEFT)
about='''程序制作：浅色の漫天星辰
作者B站首页：https://space.bilibili.com/347752309
作者QQ：2311804153
作者交流群：240742269
程序版本：0.9.3
更新时间：2023年5月26日'''
ttl='B站查询实用工具 Chinese GUI Ver. by 辰浅 V0.9.3'''
loading.title(ttl)
dl0='''更新日志：（注意：彩蛋内容的更新不会在此体现）
v0.0.0\n第一个版本
基本功能：查询用户昵称；查询视频名称；查询专栏名称；查询音频名称
v0.1.0\n基本完善了多数功能，支持查询用户信息\n由于音频查询不能正常运行，暂时删除了此功能
v0.1.1\n修复了选择模式时的bug\n关于页面添加了提示
v0.2.0\n修复了程序中存在的一些错误\n视频、专栏、番剧支持直接输入数字
Mode1和Mode6合并\nMode1中增加了彩蛋
v0.2.6\n支持查询视频信息\n已知Bug：
在查询某些番剧的视频号时，标题显示不完整（已解决）
v0.3.0\n支持查询专栏信息\n修复了Mode3有时BV号显示错误的Bug
v0.3.1\n新增查询弹幕功能\n修复了视频简介出现\\n的情况
v0.3.2\n简化代码\n修复了输入番剧视频号标题显示不完整的Bug
v0.3.5\n番剧查询分为两部分，可使用ss或md，暂不支持ep代码
v0.4.0\nMode1增加了一些信息（多引用了一个API）
v0.4.4\n解决了查询番剧时报错的Bug\n增加了查询直播功能
已知Bug：\n查询直播间100%会被拦截（返回错误码-412）（未解决）
v0.4.5\n程序运行开始时检验插件是否安装到位，如果没有则出现提示
v0.5.0\n修复了视频简介显示不正常的问题
v0.5.1\n调整了更新日志的顺序，使最新更新置于最下方
点击确定进入下一页'''
dl1='''v0.5.2\n解决了命令行模式下无法看到插件检查文本的问题
v0.5.3\n启动程序时显示当前日期和时间
v0.5.6\n主界面和Mode1添加英文
已知bug：\n使用Mode2必定出现AttributeError而无法使用，一直报错（未解决，已替换为其他功能）
v0.5.7\nMode1修复英文歧义文本\nMode2增加英文（然而并没有什么用）
v0.5.8\n修复了Mode2和Mode3不提示“不加av或BV按av号算”的bug\nMode3部分增加英文
v0.6.0\nMode3完全增加英文
v0.6.2\nMode4完全增加英文\nMode3和Mode4可显示网站，便于打开网址
v0.6.3\nMode1增加用户等级\n修复了Mode1输入UID0后程序报错的bug
v0.6.5\n插件没有安装到位时可尝试自动安装\n增强兼容性\nMode5增加英文
“关于此程序”界面完全增加英文
v0.6.8\n更新日志增加英文
v0.7.0\nMode1增加用户签名\n修复了Mode1查询某些UID时报错的Bug\n暂时删除了Mode2\nMode6增加英文
v0.7.3\n修复Mode5和Mode6查询某些番剧时报错的Bug
v0.7.5\nMode8已完善，现在可以使用了
v0.7.6\nMode7增加英文
v0.7.7\nMode1；Mode2；关于此程序增加繁体中文\n已知Bug：未增加繁体中文的模式无法正常显示文字，将来语言完全增加后会修复，目前可以暂时使用其他语言\n点击确定进入下一页'''
dl2='''
v0.7.9\nMode3、Mode4和Mode8增加繁体中文\n修复了用户签名出现\\n的情况
v0.8.0\nMode5增加繁体中文\n修复了更改语言时选择繁体中文后列表无限循环闪屏的问题
v0.8.2\nMode6增加繁体中文\n修复Mode7请求被拦截时无限循环闪屏的问题
v0.8.3\nMode1根据最近B站活动，“加了1天”文本现已增加其他语言
v0.8.4\n查询用户信息不再显示大串字符
v0.8.5\n程序分为多语言版和中文版，更加贴近切实需求
较大程度的简化代码
已知Bug：\nMode1一直出现请求被拦截而无法正常使用，而根据测试，发现其api貌似已经寄了，即使直接访问api也会提示操作频繁。未来版本可能会引用其他api以解决此问题（未解决）
v0.8.6\n新增查询昵称可用性（即昵称是否被占用或是否合法），作为Mode2的新功能
v0.9.0\n程序开始图形化，更加直观，但仍然存在诸多不足，敬请谅解！
v0.9.1\n程序基本完成图形化，并简化部分代码。但暂未对图形界面部分功能作出优化。\n新增查询视频评论和搜索功能，但暂未开发完成
v0.9.2\n程序进一步对GUI进行优化，删除了部分无用语句，并删除了关于和更新日志最后的“输入-1退出，-2返回，简便操作”
v0.9.3\n程序对Mode1-Mode4进行了GUI优化，使得取消按键不再是个摆设（）'''
excerr=0
lvid1=[str(i) for i in range(-2,10)]
try:
    from pip._internal import main
except Exception:
    excerr=1
mp1='1:查询用户信息\n2:查询昵称是否可用\n3:查询视频信息（AV号和BV号互转选我）\n\
4:查询专栏信息\n5:查询番剧信息(ss)\n6:查询番剧信息(md)\n7:查询用户直播间\n\
8:获取APP首页壁纸\n9:查询视频评论（开发中）\n10:搜索视频（开发中）\n11:关于此程序\n\
12:更新日志\n“Cancel”按键:退出'
lang=1
info(title=ttl,message='欢迎使用'+ttl+'\n'+'作者B站首页：https://space.bilibili.com/347752309')
uid='-2' # 防止程序无法进入
while uid=='-2' or vid=='-2' or bid=='-2' or cid=='-2' or back=='-2' or mid=='-2':
    uid=''
    vid=''
    bid=''
    cid=''
    mid=''
    back='' # 重置数据以防止出现无限循环
    try:
        import requests
    except Exception:
        if lang==1:
            warn(title=ttl,message='警告：未安装requests插件！即将尝试安装！')
        '''if excerr==0:
            main.main(['install', 'requests'])
        else:'''
        os.system('pip install requests')
    try:
        from bs4 import BeautifulSoup
    except Exception:
        if lang==1:
            warn(title=ttl,message='警告：未安装BeautifulSoup4插件！即将尝试安装！')
        '''if excerr==0:
            main.main(['install', 'BeautifulSoup4'])
        else:'''
        os.system('pip install Beautifulsoup4')
    if lang==1:
        dt=datetime.datetime.now()
        '''print()
        print(dt.strftime('当前日期：%Y年%m月%d日 时间：%H:%M:%S 星期：%A'))
        print(mp1)'''
        mode=ipt(title=ttl,prompt=ttl+'\n'+mp1+'\n'+'输入模式序号->')
    while mode not in lmode: # 输入不符合条件的数据
        #i=os.system("cls")
        if lang==1:
            mode=ipt(title=ttl,prompt='数据无效，请重新输入\n'+mp1+'\n输入模式序号->')
    if mode==None:
        mode=0
    mode=int(mode)
    if mode!=0 and mode!=None:
        if mode==1: #查询用户信息，此功能大概已经寄了，我也无能为力
            import requests # 添加requests模块（需要用pip安装）
            #i=os.system("cls")
            if lang==1:
                uid=ipt(title=ttl,prompt='输入B站UID，输-1退出，输-2或点击“Cancel”返回->')
                if uid==None:
                    uid='-2'
            while uid!='-1' and uid!='-2':
                # 开始运算
                from bs4 import BeautifulSoup # 添加BS4模块（需要下载安装）
                url='https://space.bilibili.com/'+uid
                try:
                    page=requests.get(url)
                except ValueError:
                    if lang==1:
                        warn(title=ttl,message='您或许打开VPN了')
                        uid=ipt(title=ttl,prompt='输入B站UID，输-1退出，输-2或点击“Cancel”返回->')
                        continue
                soup=BeautifulSoup(page.content,'html.parser')
                title=soup.title.text # 以前用于获取空间标题以获取用户名称，目前用于验证用户状态
                url3='http://api.bilibili.com/x/space/acc/info?mid='+uid
                page3=requests.get(url3)
                soup3=BeautifulSoup(page3.content,'html.parser')
                soup3=str(soup3)
                code=soup3[soup3.index('\"code\"')+7:]
                code=code[:code.index(',')]
                if title[0:3]=='出错啦' and uid!='2181444':
                    if lang==1:
                        warn(title=ttl,message='<用户不存在或已注销，或是输入了非法的UID>\n')
                        uid=ipt(title=ttl,prompt='输入B站UID，输-1退出，输-2或点击“Cancel”返回->')
                elif code=='-404':
                    if lang==1:
                        warn(title=ttl,message='<用户不存在或已注销，或是输入了非法的UID>\n')
                        uid=ipt(title=ttl,prompt='输入B站UID，输-1退出，输-2或点击“Cancel”返回->')
                elif uid=='':
                    if lang==1:
                        err(title=ttl,message='<禁止为空，请重新输入>')
                        uid=ipt(title=ttl,prompt='输入B站UID，输-1退出，输-2或点击“Cancel”返回->')
                elif code=='-400':
                    if lang==1:
                        err(title=ttl,message='<请求错误>\n')
                        uid=ipt(title=ttl,prompt='输入B站UID，输-1退出，输-2或点击“Cancel”返回->')
                elif code=='-412':
                    if lang==1:
                        err(title=ttl,message='<请求被拦截>')
                        uid=ipt(title=ttl,prompt='输入B站UID，输-1退出，输-2或点击“Cancel”返回->')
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
                    elif ban=='1':
                        if lang==1:
                            ban='被封禁'
                    vipsit=soup3[soup3.index('"text":'):soup3.index('","label_theme"')][8:]
                    if vipsit=='':
                        if lang==1:
                            vipsit='<未开通大会员或已过期>'
                    offic=soup3[soup3.index('"role":'):soup3.index(',"title"')][7:]
                    offic=int(offic)
                    if offic==0:
                        if lang==1:
                            offic='<未认证>'
                    elif 1<=offic<=2 or 7<=offic<=9:
                        if lang==1:
                            offic='个人认证'
                    elif 3<=offic<=6:
                        if lang==1:
                            offic='机构认证'
                    if lang==1:
                        print('用户名：'+nm) # 输出数据
                        print('UID：'+uid)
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
                    # 彩蛋部分
                    if uid=='347752309': # 隔壁老王ag
                        if lang==1:
                            print('支持一下程序作者呗：'+url)
                    elif uid=='42561463': # 浑元Rysn
                        if lang==1:
                            print('老中东悍匪了（')
                    elif uid=='777536': # LexBurner
                        if lang==1:
                            print('祝蕾皇粉丝早日冲'+str(int(fans[0:1])-1)+'00万嗷')
                    elif uid=='517327498': # 罗翔说刑法
                        if lang==1:
                            print('张三：危')
                    elif uid=='114514' or uid=='1919810': # 田所こうじ;菲丽克丝酱
                        if lang==1:
                            print('B 站 靓 号 （迫真）')
                    elif uid=='114513' or uid=='114515' or uid=='1919' or uid=='810':
                        # 熊猫墨竹;水果宾治;葉梵音;Grigor
                        if lang==1:
                            print(uid+'(察觉)')
                    elif uid=='208259' or uid=='2' or uid=='1': # 陈睿;碧诗;bishi
                        if lang==1:
                            print('封 号 斗 罗')
                    elif uid=='110902178': # Hinata老王
                        if lang==1:
                            print('作者的伙伴（迫真')
                    elif uid=='326499679' or uid=='401742377': # 哔哩哔哩漫画;原神
                        if lang==1:
                            print('B站粉丝之王（确信）')
                    elif uid=='6823116': # 壁纸娘
                        if lang==1:
                            print('获取B站官方壁纸：https://space.bilibili.com/6823116/dynamic')
                    if lang==1:
                        uid=ipt(title=ttl,prompt='输入B站UID，输-1退出，输-2或点击“Cancel”返回->')
        elif mode==2:
            name=ipt(title=ttl,prompt='输入一个昵称检查可用性，点击“Cancel”返回')
            back='-2'
            while name!=None:
                url='https://passport.bilibili.com/web/generic/check/nickname?nickName='+name
                pg=requests.get(url)
                soup=BeautifulSoup(pg.content,'html.parser')
                soup=str(soup)
                codes=soup[soup.index('"code":'):soup.index('}')][7:]
                if codes=='0':
                    info(title=ttl,message='昵称可用')
                else:
                    msg=codes[codes.index('"message":'):][10:]
                    err(title=ttl,message='昵称不可用\n原因:'+msg)
                name=ipt(title=ttl,prompt='输入一个昵称检查可用性，点击“Cancel”返回')
        elif mode==3:
            import requests
            if lang==1:
                vid=ipt(title=ttl,prompt='输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2或点击“Cancel”返回->')
            if vid==None:
                vid='-2'
            lvid2=['av','BV','bv']
            while vid!=None and vid[0:2] not in lvid2 and vid[0:1] not in lvid1 and vid not in lvid1:
                if lang==1:
                    warn(title=ttl,message='请重新输入')
                    vid=ipt(title=ttl,prompt='输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2或点击“Cancel”返回->')
            else:
                if vid==None:
                    vid='-2'
                while vid!='-1' and vid!='-2':
                    if vid[0:2]=='av' or vid[0:2]=='BV' or vid[0:2]=='bv':
                        url='https://www.bilibili.com/video/'+vid
                    elif vid[0:1] in lvid1:
                        url='https://www.bilibili.com/video/av'+vid
                    from bs4 import BeautifulSoup
                    page=requests.get(url)
                    soup=BeautifulSoup(page.content,'html.parser')
                    title=soup.title.text
                    if title[0:3]=='出错啦' or title[0:7]=='视频去哪了呢？':
                        if lang==1:
                            warn(title=ttl,message='<视频不存在或视频号非法，BV号必须加BV>')
                            vid=ipt(title=ttl,prompt='输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2或点击“Cancel”返回->')
                        if vid==None:
                            vid='-2'
                        while vid!=None and vid[0:2] not in lvid2 and vid[0:1] not in lvid1 and vid not in lvid1:
                            if lang==1:
                                vid=ipt(title=ttl,prompt='请重新输入->')
                    else:
                        if vid[0:2]=='av':
                            avid=vid[2:]
                            url2='https://api.bilibili.com/x/web-interface/view?cid=114514&aid='+avid
                            page2=requests.get(url2)
                            soup2=BeautifulSoup(page2.content,'html.parser')
                            soup2=str(soup2)
                            vid=soup2[soup2.index('"bvid":'):soup2.index(',"aid"')][7:]
                        elif vid[0:1] in lvid1:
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
                        code=soup2[soup2.index('\"code\"')+7:]
                        code=code[:code.index(',')]
                        try:
                            evaluate=soup2[soup2.index('"desc":'):soup2.index('","desc_v2"')][8:]
                        except Exception:
                            evaluate=soup2[soup2.index('"desc":'):soup2.index('","type"')][8:]
                        tit=soup2[soup2.index('"title":'):soup2.index('","pubdate"')][9:]
                        if lang==1:
                            evaluate=evaluate.replace('\\n','\n')
                            info(title=ttl,message='标题：'+tit+'\nav号：av'+avid+'\nBV号：'+vid[1:13]+'\n简介：\n'+evaluate.replace('\\r','') \
                                 +'\n播放量：'+soup2[soup2.index('"view":'):soup2.index(',"danmaku"')][7:]+'\n弹幕数量：'+soup2[soup2.index('"danmaku":'):soup2.index(',"reply"')][10:] \
                                 +'\n评论数量：'+soup2[soup2.index('"reply":'):soup2.index(',"favorite"')][8:]+'\n点赞数量：'+soup2[soup2.index('"like":'):soup2.index(',"dislike"')][7:] \
                                 +'\n收藏数量：'+soup2[soup2.index('"favorite":'):soup2.index(',"coin"')][11:]+'\n投币数量：'+soup2[soup2.index('"coin":'):soup2.index(',"share"')][7:] \
                                 +'\nUP主昵称：'+soup2[soup2.index('"name":'):soup2.index('","face"')][8:]+'\nUP主UID：'+soup2[soup2.index('"mid":'):soup2.index(',"name"')][6:] \
                                 +'\n视频链接：https://www.bilibili.com/video/av'+avid+'\nUP主空间：https://space.bilibili.com/'+soup2[soup2.index('"mid":'):soup2.index(',"name"')][6:])
                            vid=ipt(title=ttl,prompt='输入B站视频av号或BV号（不加av或BV按av号算），输-1退出，输-2或点击“Cancel”返回->')
                        if vid==None:
                            vid='-2'
                        while vid!=None and vid[0:2] not in lvid2 and vid[0:1] not in lvid1 and vid not in lvid1 and vid!=None:
                            if lang==1:
                                vid=ipt(title=ttl,prompt='请重新输入->')
        elif mode==4:
            import requests
            if lang==1:
                cid=ipt(title=ttl,prompt='输入B站专栏cv号，输-1退出，输-2或点击“Cancel”返回->')
            while cid!=None and cid[0:2]!='cv' and cid[0:2]!='CV' and cid[0:1] not in lvid1 and cid not in lvid1:
                if lang==1:
                    warn(title=ttl,message='请重新输入')
                    cid=ipt(title=ttl,prompt='输入B站专栏cv号，输-1退出，输-2或点击“Cancel”返回->')
            else:
                if cid==None:
                    cid='-2'
                while cid!='-1' and cid!='-2' and cid!=None:
                    if cid[0:2]=='cv' or cid[0:2]=='CV' or cid=='error':
                        url='https://www.bilibili.com/read/'+cid
                    elif cid[0:1] in lvid1:
                        url='https://www.bilibili.com/read/cv'+cid
                    from bs4 import BeautifulSoup
                    page=requests.get(url)
                    soup=BeautifulSoup(page.content,'html.parser')
                    title=soup.title.text
                    if title=='什么都没找到' and cid=='error':
                        if lang==1:
                            warn(title=ttl,message='<没十年脑血栓想不出这么输>')
                            cid=ipt(title=ttl,prompt='输入B站专栏cv号，输-1退出，输-2或点击“Cancel”返回->')
                        while cid[0:2]!='cv' and cid[0:2]!='CV' and cid[0:1] not in lvid1 and cid not in lvid1:
                            if lang==1:
                                warn(title=ttl,message='请重新输入')
                                cid=ipt(title=ttl,prompt='输入B站专栏cv号，输-1退出，输-2或点击“Cancel”返回->')
                    elif title[0:len(title)-7]=='出错啦' or title=='什么都没找到':
                        if lang==1:
                            warn(title=ttl,message='<专栏不存在或输入了非法的cv号>')
                            cid=ipt(title=ttl,prompt='输入B站专栏cv号，输-1退出，输-2或点击“Cancel”返回->')
                        while cid[0:2]!='cv' and cid[0:2]!='CV' and cid[0:1] not in lvid1 and cid not in lvid1:
                            if lang==1:
                                warn(title=ttl,message='请重新输入')
                                cid=ipt(title=ttl,prompt='输入B站专栏cv号，输-1退出，输-2或点击“Cancel”返回->')
                    else:
                        if cid[0:2]=='cv' or cid[0:2]=='CV':
                            cid=cid[2:]
                        elif cid[0:1] in lvid1:
                            cid=cid
                        url2='https://api.bilibili.com/x/article/viewinfo?id='+cid
                        page2=requests.get(url2)
                        soup2=BeautifulSoup(page2.content,'html.parser')
                        soup2=str(soup2)
                        code=soup2[soup2.index('"code":'):soup2.index(',"message"')][7:]
                        if code=='-404':
                            warn(title=ttl,message='<专栏不存在或输入了非法的cv号>')
                            cid=ipt(title=ttl,prompt='输入B站专栏cv号，输-1退出，输-2或点击“Cancel”返回->')
                            while cid!=None and cid[0:2]!='cv' and cid[0:2]!='CV' and cid[0:1] not in lvid1 and cid not in lvid1:
                                warn(title=ttl,message='请重新输入')
                                cid=ipt(title=ttl,prompt='输入B站专栏cv号，输-1退出，输-2或点击“Cancel”返回->')
                            continue
                        else:
                            soup2=soup2[93:]
                            tit=soup2[soup2.index('"title":'):soup2.index('","banner_url"')][9:]
                            view=soup2[soup2.index('"view":'):soup2.index(',"favorite"')][7:]
                            favo=soup2[soup2.index('"favorite":'):soup2.index(',"like"')][11:]
                            like=soup2[soup2.index('"like":'):soup2.index(',"dislike"')][7:]
                            authid=soup2[soup2.index('"mid":'):soup2.index(',"author_name"')][6:]
                            auth=soup2[soup2.index('"author_name":'):soup2.index('","is_author"')][15:]
                            reply=soup2[soup2.index('"reply":'):soup2.index(',"share"')][8:]
                            coin=soup2[soup2.index('"coin":'):soup2.index(',"dynamic"')][7:]
                        if lang==1:
                            info(title=ttl,message='标题：'+tit+'\nCV号：cv'+cid+'\n阅读量：'+view+'\n评论数量：'+reply \
                                 +'\n点赞数量：'+like+'\n投币数量：'+coin+'\n收藏数量：'+favo+'\nUP主名称：'+auth+'\nUP主UID：'+authid \
                                 +'\n专栏网站：https://www.bilibili.com/read/cv'+cid+'\nUP主空间：https://space.bilibili.com/'+authid)
                            cid=ipt(title=ttl,prompt='输入B站专栏cv号，输-1退出，输-2或点击“Cancel”返回->')
                            while cid!=None and cid[0:2]!='cv' and cid[0:2]!='CV' and cid[0:1] not in lvid1 and cid not in lvid1:
                                warn(title=ttl,message='请重新输入')
                                cid=ipt(title=ttl,prompt='输入B站专栏cv号，输-1退出，输-2或点击“Cancel”返回->')
                else:
                    print()
                    if cid==None:
                        cid='-2'
        elif mode==5:
            import requests
            if lang==1:
                bid=ipt(title=ttl,prompt='输入B站番剧ss代码，输-1退出，输-2返回->')
            while bid[0:2]!='ss' and bid[0:1] not in lvid1 and bid not in lvid1:
                if lang==1:
                    warn(title=ttl,message='请重新输入')
                    bid=ipt(title=ttl,prompt='输入B站番剧ss代码，输-1退出，输-2返回->')
            else:
                while bid!='-1' and bid!='-2':
                    if bid[0:2]=='ss':
                        url='https://www.bilibili.com/bangumi/play/'+bid
                    elif bid[0:1] in lvid1:
                        url='https://www.bilibili.com/bangumi/play/ss'+bid
                    from bs4 import BeautifulSoup
                    page=requests.get(url)
                    soup=BeautifulSoup(page.content,'html.parser')
                    title=soup.title.text
                    if title[0:3]=='出错啦':
                        if lang==1:
                            err(title=ttl,message='<番剧不存在或下架>')
                            bid=ipt(title=ttl,prompt='输入B站番剧ss代码，输-1退出，输-2返回->')
                        while bid[0:2]!='ss' and bid[0:1] not in lvid1 and bid not in lvid1:
                            if lang==1:
                                warn(title=ttl,message='请重新输入')
                                bid=ipt(title=ttl,prompt='输入B站番剧ss代码，输-1退出，输-2返回->')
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
                        tot=shortit[shortit.index('"total":'):shortit.index(',"type"')][8:]
                        if tot=='-1':
                            if lang==1:
                                tot='<未完结>'
                        if len(view)>20:
                            view=view[:view.index('}}],"series"')]
                        if lang==1:
                            info(title=ttl,message='标题：'+tit+'\nss号：'+bid+'\nmd号：'+mid+'\n简介：\n'+eva+'\n评分：'+sc \
                                 +'\n总集数：'+tot+'\n播放量：'+view+'\n弹幕数量：'+dmk+'\n追番数量：'+fav+'\n投币数量：'+coin)
                            bid=ipt(title=ttl,prompt='输入B站番剧ss代码，输-1退出，输-2返回->')
                        while bid[0:2]!='ss' and bid[0:1] not in lvid1 and bid not in lvid1:
                            if lang==1:
                                warn(title=ttl,message='请重新输入')
                                bid=ipt(title=ttl,prompt='输入B站番剧ss代码，输-1退出，输-2返回->')
        elif mode==6:
            import requests
            if lang==1:
                mid=ipt(title=ttl,prompt='输入B站番剧md代码，输-1退出，输-2返回->')
            while mid[0:2].lower()!='md' and mid[0:1] not in lvid1 and mid not in lvid1:
                if lang==1:
                    warn(title=ttl,message='请重新输入')
                    mid=ipt(title=ttl,prompt='输入B站番剧md代码，输-1退出，输-2返回->')
            else:
                while mid!='-1' and mid!='-2':
                    if mid[0:2].lower()=='md':
                        url='https://www.bilibili.com/bangumi/media/'+mid
                    elif mid[0:1] in lvid1:
                        url='https://www.bilibili.com/bangumi/media/md'+mid
                    from bs4 import BeautifulSoup
                    page=requests.get(url)
                    soup=BeautifulSoup(page.content,'html.parser')
                    title=soup.title.text
                    if title[0:3]=='出错啦':
                        if lang==1:
                            err(title=ttl,message='<番剧不存在或下架>')
                            mid=ipt(title=ttl,prompt='输入B站番剧md代码，输-1退出，输-2返回->')
                        while mid[0:2].lower()!='md' and bid[0:1] not in lvid1 and bid not in lvid1:
                            if lang==1:
                                warn(title=ttl,message='请重新输入')
                                mid=ipt(title=ttl,prompt='输入B站番剧md代码，输-1退出，输-2返回->')
                    else:
                        if mid[0:2].lower()=='md':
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
                            info(title=ttl,message='标题：'+tit+'\nss号：'+bid+'\nmd号：'+mid+'\n简介：\n'+eva+'\n评分：'+sc \
                                 +'\n总集数：'+tot+'\n播放量：'+view+'\n弹幕数量：'+dmk+'\n追番数量：'+fav+'\n投币数量：'+coin)
                            mid=ipt(title=ttl,prompt='输入B站番剧md代码，输-1退出，输-2返回->')
                        while mid[0:2].lower()!='md' and bid[0:1] not in lvid1 and bid not in lvid1:
                            if lang==1:
                                warn(title=ttl,message='请重新输入')
                                mid=ipt(title=ttl,prompt='输入B站番剧md代码，输-1退出，输-2返回->')
        elif mode==7:
            import requests
            if lang==1:
                uid=ipt(title=ttl,prompt='输入B站UID，输-1退出，输-2返回->')
            while uid!='-1' and uid!='-2':
                url='https://api.live.bilibili.com/room/v1/Room/getRoomInfoOld?mid='+uid
                from bs4 import BeautifulSoup
                page=requests.get(url)
                soup=BeautifulSoup(page.content,'html.parser')
                soup=str(soup)
                code=soup[soup.index('"code":'):soup.index(',"message"')][7:]
                if uid=='':
                    if lang==1:
                        err(title=ttl,message='<禁止为空，请重新输入>')
                        uid=ipt(title=ttl,prompt='输入B站UID，输-1退出，输-2返回->')
                elif code!='0':
                    if code=='-412':
                        if lang==1:
                            err(title=ttl,message='<请求被拦截，此情况经常会出现，目前暂无解决方案>')
                            uid=ipt(title=ttl,prompt='输入B站UID，输-1退出，输-2返回->')
                    else:
                        if lang==1:
                            err(title=ttl,message='<请求错误，可能是因为用户不存在或已注销，或是输入了非法的uid>')
                            uid=ipt(title=ttl,prompt='输入B站UID，输-1退出，输-2返回->')
                else:
                    room=soup[soup.index('"roomStatus":'):soup.index(',"roundStatus"')][13:]
                    rnd=soup[soup.index('"roundStatus":'):soup.index(',"liveStatus"')][14:]
                    live=soup[soup.index('"liveStatus":'):soup.index(',"url"')][13:]
                    if room=='0':
                        if lang==1:
                            room='否'
                    elif room=='1':
                        if lang==1:
                            room='是'
                    if rnd=='0' and live=='0':
                        if lang==1:
                            lvs='未直播'
                    elif rnd=='1':
                        if lang==1:
                            lvs='正在轮播'
                    elif live=='1':
                        if lang==1:
                            lvs='正在直播'
                    tit=soup[soup.index('"title":'):soup.index('","cover"')][9:]
                    url2='https://api.bilibili.com/x/space/acc/info?mid='+uid
                    page2=requests.get(url2)
                    soup2=BeautifulSoup(page2.content,'html.parser')
                    soup2=str(soup2)
                    nm=soup2[soup2.index('"name":'):soup2.index('","sex"')][8:]
                    if lang==1:
                        print('播主名：'+nm) # 输出数据
                        print('UID：'+uid)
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
        elif mode==8:
            i=os.system('cls')
            if lang==1:
                info(title=ttl,message='格式：\nID, 图片网址\n点击确定开始，网站输出在Console中')
            url='http://app.bilibili.com/x/v2/splash/brand/list?appkey=1d8b6e7d45233436&ts=0&sign=78a89e153cd6231a4a4d55013aa063ce'
            page=requests.get(url)
            soup=BeautifulSoup(page.content,'html.parser')
            soup=str(soup)
            while True:
                try:
                    ids=soup[soup.index('"id":'):soup.index(',"thumb"')][5:]
                    thumb=soup[soup.index('"thumb":"'):soup.index('","thumb_hash"')][9:]
                    soup=soup[soup.index('"logo_url"'):][5:]
                    print(ids+',',thumb)
                except Exception:
                    if lang==1:
                        warn(title=ttl,message='操作完成，请转到命令界面查看输出内容')
                    break
            if lang==1:
                back='-2'
        elif mode==9:
            info(title=ttl,message='正在开发，敬请期待')
            back='-2'
        elif mode==10:
            info(title=ttl,message='正在开发，敬请期待')
            back='-2'
        elif mode==11:
            if lang==1:
                info(title=ttl,message=about)
                back='-2'
        elif mode==12:
            if lang==1:
                info(title=ttl,message=dl0)
                info(title=ttl,message=dl1)
                info(title=ttl,message=dl2)
                back='-2'
info(title=ttl,message='感谢使用。')
loading.destroy()
