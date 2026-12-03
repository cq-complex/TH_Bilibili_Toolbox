#当前代码总行数：561
#如果程序直接运行时，无法正常运行，请下载安装requests和bs4插件
import os
import datetime
import tkinter.messagebox
import tkinter.simpledialog
import requests
from bs4 import BeautifulSoup
from webbrowser import open as wopen
version='V0.9.6'
loading=tkinter.Tk()
info=tkinter.messagebox.showinfo
warn=tkinter.messagebox.showwarning
err=tkinter.messagebox.showerror
ipt=tkinter.simpledialog.askstring
ipti=tkinter.simpledialog.askinteger
btn=tkinter.Button
ist=tkinter.INSERT
db=tkinter.DISABLED
label=tkinter.Label
lmode=[str(i) for i in range(0,13)]+[None]
limode=[i for i in range(0,13)]
label()
ttl='B站查询实用工具 Chinese GUI Ver. by 辰浅 '+version
def outpt():
    global otyp
    otyp=tkinter.Tk()
    otyp.title(ttl)
    global edt
    edt=tkinter.Text(otyp,height=50,width=100)
    edt.pack()
    bcanc=btn(otyp,text='确定',command=otyp.destroy)
    bcanc.pack()
def md1():
    global mode
    uid=ipt(title=ttl,prompt='输入B站UID->')
    if uid==None:
        uid='-2'
    while uid!='-1' and uid!='-2':
        if uid==None:
            return None
        url='https://space.bilibili.com/'+uid
        try:
            page=requests.get(url)
        except ValueError:
            warn(title=ttl,message='您或许打开VPN了')
            uid=ipt(title=ttl,prompt='输入B站UID->')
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
            warn(title=ttl,message='<用户不存在或已注销，或是输入了非法的UID>\n')
            uid=ipt(title=ttl,prompt='输入B站UID->')
        elif code=='-404':
            warn(title=ttl,message='<用户不存在或已注销，或是输入了非法的UID>\n')
            uid=ipt(title=ttl,prompt='输入B站UID->')
        elif uid=='':
            err(title=ttl,message='<禁止为空，请重新输入>')
            uid=ipt(title=ttl,prompt='输入B站UID->')
        elif code=='-400':
            err(title=ttl,message='<请求错误>\n')
            uid=ipt(title=ttl,prompt='输入B站UID->')
        elif code=='-412':
            err(title=ttl,message='<请求被拦截>')
            uid=ipt(title=ttl,prompt='输入B站UID->')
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
                ban='正常'
            elif ban=='1':
                ban='被封禁'
                vipsit=soup3[soup3.index('"text":'):soup3.index('","label_theme"')][8:]
            if vipsit=='':
                vipsit='<未开通大会员或已过期>'
                offic=soup3[soup3.index('"role":'):soup3.index(',"title"')][7:]
                offic=int(offic)
            if offic==0:
                offic='<未认证>'
            elif 1<=offic<=2 or 7<=offic<=9:
                offic='个人认证'
            elif 3<=offic<=6:
                offic='机构认证'
            url2='https://api.bilibili.com/x/relation/stat?vmid='+uid
            page2=requests.get(url2)
            soup2=BeautifulSoup(page2.content,'html.parser')
            soup2=str(soup2)
            fans=soup2[soup2.index('"follower":'):soup2.index('}}')][11:] # 在API中获取信息
            follow=soup2[soup2.index('"following":'):soup2.index(',"whisper"')][12:]
            info(title=ttl,message='用户名：'+nm+'\nUID：'+uid+'\n性别：'+sx+'\n大会员状态：'+vipsit \
                 +'\n认证状态：'+offic+'\n账号状态：'+ban+'\n粉丝数：'+fans+'\n关注数：'+follow \
                 +'\n签名：\n'+sign+'\n等级：'+lv+'\nB站空间：'+url)
            uid=ipt(title=ttl,prompt='输入B站UID，输-1退出，输-2或点击“Cancel”返回->')
def md2():
    name=ipt(title=ttl,prompt='输入一个昵称检查可用性->')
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
        name=ipt(title=ttl,prompt='输入一个昵称检查可用性->')
def md3():
    vid=ipt(title=ttl,prompt='输入B站视频av号或BV号（不加av或BV按av号算）->')
    if vid==None:
        return None
    lvid2=['av','BV','bv']
    while vid!=None and vid[0:2] not in lvid2 and vid[0:1] not in lvid1 and vid not in lvid1:
        warn(title=ttl,message='请重新输入')
        vid=ipt(title=ttl,prompt='输入B站视频av号或BV号（不加av或BV按av号算）->')
    else:
        if vid==None:
            vid='-2'
        while vid!='-1' and vid!='-2':
            if vid[0:2]=='av' or vid[0:2]=='BV' or vid[0:2]=='bv':
                url='https://www.bilibili.com/video/'+vid
            elif vid[0:1] in lvid1:
                url='https://www.bilibili.com/video/av'+vid
            page=requests.get(url)
            soup=BeautifulSoup(page.content,'html.parser')
            title=soup.title.text
            if title[0:3]=='出错啦' or title[0:7]=='视频去哪了呢？':
                warn(title=ttl,message='<视频不存在或视频号非法，BV号必须加BV>')
                vid=ipt(title=ttl,prompt='输入B站视频av号或BV号（不加av或BV按av号算）->')
                if vid==None:
                    return None
                while vid!=None and vid[0:2] not in lvid2 and vid[0:1] not in lvid1 and vid not in lvid1:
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
                evaluate=evaluate.replace('\\n','\n')
                info(title=ttl,message='标题：'+tit+'\nav号：av'+avid+'\nBV号：'+vid[1:13]+'\n简介：\n'+evaluate.replace('\\r','') \
                    +'\n播放量：'+soup2[soup2.index('"view":'):soup2.index(',"danmaku"')][7:]+'\n弹幕数量：'+soup2[soup2.index('"danmaku":'):soup2.index(',"reply"')][10:] \
                    +'\n评论数量：'+soup2[soup2.index('"reply":'):soup2.index(',"favorite"')][8:]+'\n点赞数量：'+soup2[soup2.index('"like":'):soup2.index(',"dislike"')][7:] \
                    +'\n收藏数量：'+soup2[soup2.index('"favorite":'):soup2.index(',"coin"')][11:]+'\n投币数量：'+soup2[soup2.index('"coin":'):soup2.index(',"share"')][7:] \
                    +'\nUP主昵称：'+soup2[soup2.index('"name":'):soup2.index('","face"')][8:]+'\nUP主UID：'+soup2[soup2.index('"mid":'):soup2.index(',"name"')][6:] \
                    +'\n视频链接：https://www.bilibili.com/video/av'+avid+'\nUP主空间：https://space.bilibili.com/'+soup2[soup2.index('"mid":'):soup2.index(',"name"')][6:])
                vid=ipt(title=ttl,prompt='输入B站视频av号或BV号（不加av或BV按av号算）->')
                if vid==None:
                    return None
                while vid!=None and vid[0:2] not in lvid2 and vid[0:1] not in lvid1 and vid not in lvid1 and vid!=None:
                    vid=ipt(title=ttl,prompt='请重新输入->')
def md4():
    cid=ipt(title=ttl,prompt='输入B站专栏cv号->')
    while cid!=None and cid[0:2]!='cv' and cid[0:2]!='CV' and cid[0:1] not in lvid1 and cid not in lvid1:
        warn(title=ttl,message='请重新输入')
        cid=ipt(title=ttl,prompt='输入B站专栏cv号->')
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
                warn(title=ttl,message='<没十年脑血栓想不出这么输>')
                cid=ipt(title=ttl,prompt='输入B站专栏cv号->')
                while cid[0:2]!='cv' and cid[0:2]!='CV' and cid[0:1] not in lvid1 and cid not in lvid1:
                    warn(title=ttl,message='请重新输入')
                    cid=ipt(title=ttl,prompt='输入B站专栏cv号->')
            elif title[0:len(title)-7]=='出错啦' or title=='什么都没找到':
                warn(title=ttl,message='<专栏不存在或输入了非法的cv号>')
                cid=ipt(title=ttl,prompt='输入B站专栏cv号->')
                while cid[0:2]!='cv' and cid[0:2]!='CV' and cid[0:1] not in lvid1 and cid not in lvid1:
                    warn(title=ttl,message='请重新输入')
                    cid=ipt(title=ttl,prompt='输入B站专栏cv号->')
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
                    cid=ipt(title=ttl,prompt='输入B站专栏cv号->')
                    while cid!=None and cid[0:2]!='cv' and cid[0:2]!='CV' and cid[0:1] not in lvid1 and cid not in lvid1:
                        warn(title=ttl,message='请重新输入')
                        cid=ipt(title=ttl,prompt='输入B站专栏cv号->')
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
                info(title=ttl,message='标题：'+tit+'\nCV号：cv'+cid+'\n阅读量：'+view+'\n评论数量：'+reply \
                     +'\n点赞数量：'+like+'\n投币数量：'+coin+'\n收藏数量：'+favo+'\nUP主名称：'+auth+'\nUP主UID：'+authid \
                     +'\n专栏网站：https://www.bilibili.com/read/cv'+cid+'\nUP主空间：https://space.bilibili.com/'+authid)
                cid=ipt(title=ttl,prompt='输入B站专栏cv号->')
                while cid!=None and cid[0:2]!='cv' and cid[0:2]!='CV' and cid[0:1] not in lvid1 and cid not in lvid1:
                    warn(title=ttl,message='请重新输入')
                    cid=ipt(title=ttl,prompt='输入B站专栏cv号->')
        else:
            print()
            if cid==None:
                cid='-2'
def md5():
    bid=ipt(title=ttl,prompt='输入B站番剧ss代码->')
    if bid==None:
        return None
    while bid[0:2]!='ss' and bid[0:1] not in lvid1 and bid not in lvid1:
        warn(title=ttl,message='请重新输入')
        bid=ipt(title=ttl,prompt='输入B站番剧ss代码->')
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
                err(title=ttl,message='<番剧不存在或下架>')
                bid=ipt(title=ttl,prompt='输入B站番剧ss代码->')
                while bid[0:2]!='ss' and bid[0:1] not in lvid1 and bid not in lvid1:
                    warn(title=ttl,message='请重新输入')
                    bid=ipt(title=ttl,prompt='输入B站番剧ss代码->')
                if bid==None:
                    return None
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
                    sc='<暂无评分>'
                tot=shortit[shortit.index('"total":'):shortit.index(',"type"')][8:]
                if tot=='-1':
                    tot='<未完结>'
                if len(view)>20:
                    view=view[:view.index('}}],"series"')]
                info(title=ttl,message='标题：'+tit+'\nss号：'+bid+'\nmd号：'+mid+'\n简介：\n'+eva+'\n评分：'+sc \
                     +'\n总集数：'+tot+'\n播放量：'+view+'\n弹幕数量：'+dmk+'\n追番数量：'+fav+'\n投币数量：'+coin)
                bid=ipt(title=ttl,prompt='输入B站番剧ss代码->')
                while bid[0:2]!='ss' and bid[0:1] not in lvid1 and bid not in lvid1:
                    warn(title=ttl,message='请重新输入')
                    bid=ipt(title=ttl,prompt='输入B站番剧ss代码->')
                if bid==None:
                    return None
def md6():
    mid=ipt(title=ttl,prompt='输入B站番剧md代码->')
    while mid[0:2].lower()!='md' and mid[0:1] not in lvid1 and mid not in lvid1:
        warn(title=ttl,message='请重新输入')
        mid=ipt(title=ttl,prompt='输入B站番剧md代码->')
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
                err(title=ttl,message='<番剧不存在或下架>')
                mid=ipt(title=ttl,prompt='输入B站番剧md代码->')
                while mid[0:2].lower()!='md' and bid[0:1] not in lvid1 and bid not in lvid1:
                    warn(title=ttl,message='请重新输入')
                    mid=ipt(title=ttl,prompt='输入B站番剧md代码->')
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
                info(title=ttl,message='标题：'+tit+'\nss号：'+bid+'\nmd号：'+mid+'\n简介：\n'+eva+'\n评分：'+sc \
                     +'\n总集数：'+tot+'\n播放量：'+view+'\n弹幕数量：'+dmk+'\n追番数量：'+fav+'\n投币数量：'+coin)
                mid=ipt(title=ttl,prompt='输入B站番剧md代码->')
                while mid[0:2].lower()!='md' and bid[0:1] not in lvid1 and bid not in lvid1:
                    warn(title=ttl,message='请重新输入')
                    mid=ipt(title=ttl,prompt='输入B站番剧md代码->')
def md7():
    vid=ipt(title=ttl,prompt='输入B站视频BV号->')
    if vid==None:
        return None
    lvid2=['BV','bv']
    while vid[0:2] not in lvid2:
        warn(title=ttl,message='请重新输入')
        vid=ipt(title=ttl,prompt='输入B站视频BV号->')
    else:
        if vid==None:
            vid='-2'
        while vid!='-1' and vid!='-2':
            url='https://www.bilibili.com/video/'+vid
            page=requests.get(url)
            soup=BeautifulSoup(page.content,'html.parser')
            title=soup.title.text
            if title[0:3]=='出错啦' or title[0:7]=='视频去哪了呢？':
                warn(title=ttl,message='<视频不存在或视频号非法，必须加BV>')
                vid=ipt(title=ttl,prompt='输入B站视频BV号->')
                if vid==None:
                    return None
                while vid[0:2] not in lvid2:
                    vid=ipt(title=ttl,prompt='请重新输入->')
            else:
                url3='https://api.bilibili.com/x/web-interface/view?cid=114514&bvid='+vid
                vid='"'+vid+'"'
                page3=requests.get(url3)
                soup3=BeautifulSoup(page3.content,'html.parser')
                soup3=str(soup3)
                avid=soup3[soup3.index('"aid":'):soup3.index(',"videos"')][6:]
                outpt()
                edt.insert(ist,'av号：av'+avid)
                edt.configure(state=db)
                warn(title=ttl,message='操作完成')
                vid=ipt(title=ttl,prompt='输入B站视频BV号->')
                if vid==None:
                    return None
                while vid!=None and vid[0:2] not in lvid2 and vid[0:1] not in lvid1 and vid not in lvid1 and vid!=None:
                    vid=ipt(title=ttl,prompt='请重新输入->')
def md8():
    info(title=ttl,message='格式：\nID, 图片网址\n点击确定开始，网站输出在一个窗口中')
    url='http://app.bilibili.com/x/v2/splash/brand/list?appkey=1d8b6e7d45233436&ts=0&sign=78a89e153cd6231a4a4d55013aa063ce'
    page=requests.get(url)
    soup=BeautifulSoup(page.content,'html.parser')
    soup=str(soup)
    outpt()
    while True:
        try:
            ids=soup[soup.index('"id":'):soup.index(',"thumb"')][5:]
            thumb=soup[soup.index('"thumb":"'):soup.index('","thumb_hash"')][9:]
            soup=soup[soup.index('"logo_url"'):][5:]
            edt.insert(ist,ids+','+' '+thumb+'\n')
        except Exception:
            edt.configure(state=db)
            warn(title=ttl,message='操作完成')
            break
def md9():
    global soup2
    global rpl
    global tme
    vid=ipt(title=ttl,prompt='输入B站视频av号->')
    if vid==None:
        return None
    lvid2=['BV']
    while vid!=None and vid[0:2] not in lvid2 and vid[0:1] not in lvid1 and vid not in lvid1:
        warn(title=ttl,message='请重新输入')
        vid=ipt(title=ttl,prompt='输入B站视频av号->')
    else:
        if vid==None:
            vid='-2'
        while vid!='-1' and vid!='-2':
            if vid[0:2]=='BV':
                url='https://www.bilibili.com/video/'+vid
            elif vid[0:1] in lvid1:
                url='https://www.bilibili.com/video/av'+vid
            page=requests.get(url)
            soup=BeautifulSoup(page.content,'html.parser')
            title=soup.title.text
            if title[0:3]=='出错啦' or title[0:7]=='视频去哪了呢？':
                warn(title=ttl,message='<视频不存在或视频号非法>')
                vid=ipt(title=ttl,prompt='输入B站视频av号->')
                if vid==None:
                    vid='-2'
                while vid!=None and vid[0:2] not in lvid2 and vid[0:1] not in lvid1 and vid not in lvid1:
                    vid=ipt(title=ttl,prompt='请重新输入->')
            else:
                sor=ipti(title=ttl,prompt='输入评论排序方式：\n0：按时间\n1：按点赞数\n2：按回复数')
                sor=str(sor)
                pn=ipti(title=ttl,prompt='输入评论页码数，为防止卡顿，每页固定5个评论->')
                pn=str(pn)
                if vid[0:1] in lvid1:
                    avid=vid
                    url2='https://api.bilibili.com/x/v2/reply?type=1&ps=5&pn='+pn+'&sort='+sor+'&oid='+vid
                    page2=requests.get(url2)
                    soup2=BeautifulSoup(page2.content,'html.parser')
                    soup2=str(soup2)
                elif vid[0:2]=='BV':
                    url3='https://api.bilibili.com/x/web-interface/view?cid=114514&bvid='+vid
                    vid='"'+vid+'"'
                    page3=requests.get(url3)
                    soup3=BeautifulSoup(page3.content,'html.parser')
                    soup3=str(soup3)
                    avid=soup3[soup3.index('"aid":'):soup3.index(',"videos"')][6:]
                    url2='https://api.bilibili.com/x/v2/reply?type=1&ps=5&pn='+pn+'&sort='+sor+'&oid='+avid
                    page2=requests.get(url2)
                    soup2=BeautifulSoup(page2.content,'html.parser')
                    soup2=str(soup2)
                code=soup2[soup2.index('\"code\"')+7:]
                code=code[:code.index(',')]
                outpt()
                while True:
                    try:
                        soup2=soup2[soup2.index('"member"')+6:]
                    except Exception:
                        break
                    uid=soup2[soup2.index('"mid"'):soup2.index('","uname"')][7:]
                    uname=soup2[soup2.index('"uname"'):soup2.index('","sex"')][9:]
                    sex=soup2[soup2.index('"sex"'):soup2.index('","sign"')][7:]
                    sign=soup2[soup2.index('"sign"'):soup2.index('","avatar"')][8:].replace('\\n','\n')
                    msg=soup2[soup2.index('"message"'):soup2.index('","members"')][11:].replace('\\n','\n')
                    rpl=soup2[soup2.index('"replies"'):soup2.index(',"assist"')][10:]
                    edt.insert(ist,'评论者UID：'+uid+'\n评论者昵称：'+uname+'\n评论者性别：'+sex+'\n评论者用户签名：'+sign+'\n评论内容：'+msg+'\n回复内容：')
                    if rpl!='null':
                        edt.insert(ist,'[')
                        k=0
                        rpl=soup2[soup2.index('"replies"'):soup2.index('],"assist"')][10:]
                        while True:
                            k+=1
                            try:
                                rpl=rpl[rpl.index('"member"')+6:]
                            except Exception:
                                break
                            uid=rpl[rpl.index('"mid"'):rpl.index('","uname"')][7:]
                            uname=rpl[rpl.index('"uname"'):rpl.index('","sex"')][9:]
                            sex=rpl[rpl.index('"sex"'):rpl.index('","sign"')][7:]
                            sign=rpl[rpl.index('"sign"'):rpl.index('","avatar"')][8:].replace('\\n','\n')
                            try:
                                msg=rpl[rpl.index('"message"'):rpl.index('","members"')][11:].replace('\\n','\n')
                            except Exception:
                                msg=rpl[rpl.index('"message"'):rpl.index('","at_name_to_mid"')][11:].replace('\\n','\n')
                            tme=rpl[rpl.index('"time_desc"'):rpl.index('"},"folder"')][13:]
                            edt.insert(ist,'回复者'+str(k)+'：(\n回复者UID：'+uid+'\n回复者昵称：'+uname+'\n回复者性别：'+sex+'\n回复者用户签名：'+sign+'\n回复内容：'+msg+'\n回复发布时间：'+tme+')\n')
                        edt.insert(ist,']\n')
                    else:
                        edt.insert(ist,'暂无回复\n')
                    soup2=soup2[soup2.index('],"assist"'):]
                    tme=soup2[soup2.index('"time_desc"'):soup2.index('"},"folder"')][13:]
                    edt.insert(ist,'主评论发布时间：'+tme)
                    edt.insert(ist,'\n————————————————————\n')
                edt.configure(state=db)
                warn(title=ttl,message='操作完成')
                vid=ipt(title=ttl,prompt='输入B站视频av号->')
                if vid==None:
                    vid='-2'
                while vid!=None and vid[0:2] not in lvid2 and vid[0:1] not in lvid1 and vid not in lvid1 and vid!=None:
                    vid=ipt(title=ttl,prompt='请重新输入->')
def md10():
    info(title=ttl,message='正在开发，敬请期待')
def mdab():
    info(title=ttl,message=about)
def mdlg():
    info(title=ttl,message=dl0)
    info(title=ttl,message=dl1)
    info(title=ttl,message=dl2)
    info(title=ttl,message=dl3)
def mdcc():
    info(title=ttl,message='感谢使用。\n程序作者：辰浅（2258尹鹏飞）\n作者QQ：2311804153\n未经授权，禁止盗用！！！')
    loading.destroy()
photo=tkinter.PhotoImage(file='ClaraCopied.png')
il=tkinter.Label(loading,image=photo)
il.pack(side=tkinter.LEFT)
sl=label(loading,text='B站查询实用工具\n'+version,font=('楷体',12),fg='blue')
sl.pack()
sl1=label(loading,text='科技节特别版',font=('楷体',15),fg='red')
sl1.pack()
mp1='1:查询用户信息\n2:查询昵称是否可用\n3:查询视频信息\n\
4:查询专栏信息\n5:查询番剧信息(ss)\n6:查询番剧信息(md)\n7:BV号转AV号\n\
8:获取APP首页壁纸\n9:查询视频最新评论（开发中）\n10:搜索视频（开发中）\n关于此程序\n\
更新日志\n退出'
mpl=mp1.split('\n')
about='''程序制作：浅色の漫天星辰（2258尹鹏飞）
作者B站首页：https://space.bilibili.com/347752309
作者QQ：2311804153
作者交流群：240742269
程序版本：'''+version+'''
更新时间：2023年5月29日
预祝科技节圆满成功！
目前此程序仍然处于开发阶段，若想关注后续更新，可关注作者QQ()'''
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
v0.9.3\n程序对Mode1-Mode4进行了GUI优化，使得取消按键不再是个摆设（）
v0.9.4\n中间版本，开始开发GUI按钮界面，已开发Mode1-Mode5，并且删除了无用语句，大幅简化代码\n关于和更新日志不再单独标注Mode
v0.9.5\n移除了Mode7\n大幅简化代码和程序体积\nMode8整合进单独的对话框，摆脱了命令窗口\n点击确定进入下一页'''
dl3='''
v0.9.6\nMode9基本开发完毕\nMode7添加功能为BV转AV，方便Mode9操作
已知Bug：Mode9有时可能异常报错，可能与其中字符有关。后续我稍做研究并且尝试解决一下（未解决）
附加：作者这个榆木脑袋，不知道Requests库可以直接把api源码转成字典大幅简化操作，后续程序可能会大改，并且这次大改对于源码处理的操作将会大幅简化！'''
lvid1=[str(i) for i in range(-2,10)]
info(title=ttl,message='欢迎使用'+ttl+'\n'+'作者B站首页：https://space.bilibili.com/347752309')
b1=btn(loading,text=mpl[0],command=md1)
b2=btn(loading,text=mpl[1],command=md2)
b3=btn(loading,text=mpl[2],command=md3)
b4=btn(loading,text=mpl[3],command=md4)
b5=btn(loading,text=mpl[4],command=md5)
b6=btn(loading,text=mpl[5],command=md6)
b7=btn(loading,text=mpl[6],command=md7)
b8=btn(loading,text=mpl[7],command=md8)
b9=btn(loading,text=mpl[8],command=md9)
b10=btn(loading,text=mpl[9],command=md10)
bab=btn(loading,text=mpl[-3],command=mdab)
blg=btn(loading,text=mpl[-2],command=mdlg)
bcc=btn(loading,text=mpl[-1],command=mdcc)
bl=[b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,bab,blg,bcc]
for n in bl:
    n.pack()
loading.mainloop()
