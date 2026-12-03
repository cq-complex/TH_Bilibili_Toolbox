#当前代码总行数：939
#如果程序直接运行时，无法正常运行，请下载安装requests插件，并且检查
import tkinter.messagebox
import tkinter.simpledialog
import requests as rq
import time
import UsersEgg
import threading
from webbrowser import open as wopen
from Wbi import *
from avbv import *
version='V0.9.98 Pre4'
try:
    from log import *
except Exception:
    logerr=1
else:
    logerr=0
loading=tkinter.Tk()
info=tkinter.messagebox.showinfo
warn=tkinter.messagebox.showwarning
err=tkinter.messagebox.showerror
askoc=tkinter.messagebox.askokcancel
ipt=tkinter.simpledialog.askstring
ipti=tkinter.simpledialog.askinteger
fon=('Microsoft YaHei UI',9)
loading.iconbitmap('icon.ico')
btn=tkinter.Button
ist=tkinter.INSERT
db=tkinter.DISABLED
norm=tkinter.NORMAL
requests=rq.session()
label=tkinter.Label
label()
ttl='B站查询实用工具 '+version
def outpt():
    global otyp
    otyp=tkinter.Tk()
    otyp.title(ttl)
    otyp.iconbitmap('icon.ico')
    global edt
    edt=tkinter.Text(otyp,height=40,width=140,font=fon)
    edt.pack()
    bcanc=btn(otyp,text='确定',command=otyp.destroy)
    bcanc.pack()
def outsmall():
    global otyp
    otyp=tkinter.Tk()
    otyp.title(ttl)
    otyp.iconbitmap('icon.ico')
    global edt
    edt=tkinter.Text(otyp,height=20,width=140,font=fon)
    edt.pack()
    bcanc=btn(otyp,text='确定',command=otyp.destroy)
    bcanc.pack()
def outlabel():
    global otyp
    otyp=tkinter.Tk()
    otyp.title(ttl)
    otyp.iconbitmap('icon.ico')
    otyp.geometry('800x200')
def md1():
    uid=ipti(title=ttl,prompt='输入B站UID->')
    if uid==None:
        return None
    ero=0
    uid=str(uid)
    url='https://space.bilibili.com/'+uid
    url3='https://api.vc.bilibili.com/account/v1/user/cards?uids='+uid
    page3=requests.get(url3)
    soup3=page3.json()
    code=soup3["code"]
    if code!=0:
        ero=1
        ertxt=soup3['message']
    elif len(soup3['data'])==0:
        ero=1
        ertxt='请求成功，但用户信息为空'
    else:
        data=soup3['data'][0]
        nm=data["name"]
        sx=data["sex"]
        ban=data["silence"]
        lv=str(data["level"])
        sign=data["sign"]
        if ban==0:
            ban='正常'
        elif ban==1:
            ban='被封禁'
        vipsit=data['vip']['label']['text']
        if vipsit=='':
            vipsit='<未开通大会员或已过期>'
        offic=data['official']['role']
        offict=data['official']['title']
        birth=data['birthday']
        if birth<0:
            birthday='无生日数据'
        else:
            birthday=time.strftime('%Y-%m-%d',time.localtime(birth))
        if offic==0:
            offic='未认证'
        elif 1<=offic<=2 or 7<=offic<=9:
            offic='个人认证：'
        elif 3<=offic<=6:
            offic='机构认证：'
        offic+=offict
    url2='https://api.bilibili.com/x/relation/stat?vmid='+uid
    page2=requests.get(url2)
    soup2=page2.json()
    code2=soup2['code']
    if code2!=0:
        ero=2
        ertxt2=soup2['message']
    else:
        fans=str(soup2['data']['follower']) # 在API中获取信息
        follow=str(soup2['data']['following'])
    if ero==0:
        messg='用户名：\t\t'+nm+'\nUID：\t\t'+uid+'\n性别：\t\t'+sx+'\n大会员状态：\t\t'+vipsit \
                +'\n认证状态：\t\t'+offic+'\n账号状态：\t\t'+ban+'\n粉丝数：\t\t'+fans+'\n关注数：\t\t'+follow \
                +'\n签名：\n'+sign+'\n等级：\t\t'+lv+'\n生日：\t\t'+birthday+'\nB站空间：\t\t'+url
        try:
            messg+='\n'+UsersEgg.eggd[int(uid)]
        except Exception:
            pass
        outsmall()
        edt.insert(ist,messg)
        edt.configure(state=db)
    elif ero==1:
        messg='由于 '+ertxt+'('+str(code)+')，只获取到以下信息：\nUID：\t\t'+uid+'\n粉丝数：\t\t'+fans+'\n关注数：\t\t'+follow \
                +'\nB站空间：\t\t'+url
        outsmall()
        edt.insert(ist,messg)
        edt.configure(state=db)
    else:
        messg='由于 '+ertxt+'('+str(code)+')和 '+ertxt2+'('+str(code2)+')，信息获取失败！'
        err(title=ttl,message=messg)
def md2():
    name=ipt(title=ttl,prompt='输入一个昵称检查可用性->')
    if name==None:
        return None
    url='https://passport.bilibili.com/web/generic/check/nickname?nickName='+name
    pg=requests.get(url)
    soup=pg.json()
    codes=soup["code"]
    if codes==0:
        info(title=ttl,message='昵称可用')
    else:
        msg=soup["message"]
        err(title=ttl,message='昵称不可用\n原因: '+msg+'('+str(codes)+')')
def md3():
    vid=ipt(title=ttl,prompt='输入B站视频av号或BV号或者链接（不加av或BV按av号算，链接目前只支持BV）->')
    if vid==None:
        return None
    lvid2=['av','BV','bv']
    if vid[:4]=='http':
        try:
            vid=vid[vid.index('BV'):][:12]
        except Exception:
            vid='ytdb'
    while vid!=None and vid[0:2] not in lvid2 and not vid.isnumeric():
        warn(title=ttl,message='请重新输入')
        vid=ipt(title=ttl,prompt='输入B站视频av号或BV号或者链接（不加av或BV按av号算，链接目前只支持BV）->')
        if vid==None:
            return None
        if vid[:4]=='http':
            try:
                vid=vid[vid.index('BV'):][:12]
            except Exception:
                vid='ytdb'
    else:
        if vid==None:
            return None
        if vid[0:2]=='av' or vid[0:2]=='BV' or vid[0:2]=='bv':
            url='https://www.bilibili.com/video/'+vid
        elif vid[0:1] in lvid1:
            url='https://www.bilibili.com/video/av'+vid
        if vid[0:2]=='av':
            avid=vid[2:]
            url2='https://api.bilibili.com/x/web-interface/view?aid='+avid
            page2=requests.get(url2)
            soup2=page2.json()
        elif vid[0:1] in lvid1:
            avid=vid
            url2='https://api.bilibili.com/x/web-interface/view?aid='+vid
            page2=requests.get(url2)
            soup2=page2.json()
        elif vid[0:2]=='BV' or vid[0:2]=='bv':
            url3='https://api.bilibili.com/x/web-interface/view?bvid='+vid
            page3=requests.get(url3)
            soup2=page3.json()
        code=soup2["code"]
        if code!=0:
            msge=soup2['message']
            if msge=='啥都木有':
                msge='视频不存在'
            warn(title=ttl,message='由于 '+msge+'('+str(code)+') ，信息获取失败！')
        else:
            data2=soup2['data']
            vid=data2["bvid"]
            avid=data2["aid"]
            evaluate=data2["desc"]
            tit=data2["title"]
            dura='%02d:%02d'%divmod(data2['duration'],60)
            pubd=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(data2['ctime']))
            stat2=data2['stat']
            outsmall()
            edt.insert(ist,'标题：\t\t'+tit+'\nav号：\t\tav'+str(avid)+'\nBV号：\t\t'+vid+'\n简介：\n'+evaluate 
                +'\n播放量：\t\t'+str(stat2["view"])+'\n弹幕数量：\t\t'+str(stat2["danmaku"]) 
                +'\n评论数量：\t\t'+str(stat2["reply"])+'\n点赞数量：\t\t'+str(stat2["like"]) 
                +'\n收藏数量：\t\t'+str(stat2["favorite"])+'\n投币数量：\t\t'+str(stat2["coin"])+'\n视频总时长：\t\t'+dura 
                +'\n发布时间：\t\t'+pubd+'\nUP主昵称：\t\t'+data2['owner']["name"]+'\nUP主UID：\t\t'+str(data2['owner']["mid"]) 
                +'\n视频链接：\t\thttps://www.bilibili.com/video/av'+str(avid)+'\nUP主空间：\t\thttps://space.bilibili.com/'+str(data2['owner']["mid"]))
            edt.configure(state=db)
def md4():
    cid=ipt(title=ttl,prompt='输入B站专栏cv号->').lower()
    while cid!=None and cid[0:2]!='cv' and not cid.isnumeric():
        warn(title=ttl,message='请重新输入')
        cid=ipt(title=ttl,prompt='输入B站专栏cv号->')
    else:
        if cid==None:
            return None
        if cid[0:2]=='cv':
            cid=cid[2:]
        elif cid[0:1] in lvid1:
            cid=cid
        url2='https://api.bilibili.com/x/article/viewinfo?id='+cid
        page2=requests.get(url2)
        soup2=page2.json()
        code=soup2["code"]
        if code!=0:
            msge=soup2['message']
            warn(title=ttl,message='由于 '+msge+'('+str(code)+') ，信息获取失败！')
        else:
            data=soup2['data']
            stat=data['stats']
            tit=data["title"]
            view=stat["view"]
            favo=stat["favorite"]
            like=stat["like"]
            authid=data["mid"]
            auth=data["author_name"]
            reply=stat["reply"]
            coin=stat["coin"]
            outsmall()
            edt.insert(ist,'标题：\t\t'+tit+'\nCV号：\t\tcv'+str(cid)+'\n阅读量：\t\t'+str(view)+'\n评论数量：\t\t'+str(reply) \
                +'\n点赞数量：\t\t'+str(like)+'\n投币数量：\t\t'+str(coin)+'\n收藏数量：\t\t'+str(favo)+'\nUP主名称：\t\t'+auth \
                +'\nUP主UID：\t\t'+str(authid) \
                +'\n专栏网站：\t\thttps://www.bilibili.com/read/cv'+str(cid)+'\nUP主空间：\t\thttps://space.bilibili.com/'+str(authid))
            edt.config(state=db)
def md05():
    bid=ipt(title=ttl,prompt='输入B站影视ss/ep/md代码（请加前缀用以区分）->')
    bid=bid.lower()
    bangumid=['ss','md','ep']
    while bid[0:2] not in bangumid and bid!=None:
        warn(title=ttl,message='请重新输入')
        bid=ipt(title=ttl,prompt='输入B站影视ss/ep/md代码（请加前缀用以区分）->')
    if bid==None:
        return None
    else:
        bid=bid.lower()
        if bid[0:2]=='ss':
            bid=bid[2:]
            tpe=1
            codm=0
        elif bid[0:2]=='ep':
            bid=bid[2:]
            tpe=2
            codm=0
        elif bid[0:2]=='md':
            mid=bid[2:]
            url3='http://api.bilibili.com/pgc/review/user?media_id='+mid
            page3=requests.get(url3)
            soup3=page3.json()
            codm=soup3['code']
            if codm!=0:
                errt1=soup3['message']
            else:
                resultm=soup3['result']['media']
                bid=resultm['season_id']
                tpe=1
        if codm!=0:
            warn(title=ttl,message='由于 '+errt1+'('+str(codm)+') ，信息获取失败！')
        else:
            if tpe==1:
                url2='http://api.bilibili.com/pgc/view/web/season?season_id='+str(bid)
            elif tpe==2:
                url2='https://api.bilibili.com/pgc/view/web/season?ep_id='+str(bid)
            page2=requests.get(url2)
            soup2=page2.json()
            code=soup2['code']
            msge=soup2['message']
            if code!=0:
                warn(title=ttl,message='由于 '+msge+'('+str(code)+') ，信息获取失败！')
            else:
                resl=soup2['result']
                eva=resl["evaluate"]
                tit=resl["title"]
                stat=resl['stat']
                view=stat["views"]
                fav=stat["favorites"]
                coin=stat["coins"]
                dmk=stat["danmakus"]
                mid=resl["media_id"]
                styles=resl['styles']
                style=''
                for i in styles:
                    style+=(i+'  ')
                actors=resl['actors'].replace('\n','\n\t\t')
                try:
                    sc=resl['rating']["score"]
                except Exception:
                    sc='<暂无评分>'
                tot=resl["total"]
                region=resl['areas'][0]['name']
                if tot==-1:
                    tot='<未完结>'
                outsmall()
                edt.insert(ist,'标题：\t\t'+tit+'\nss号：\t\t'+str(bid)+'\nmd号：\t\t'+str(mid)+'\n简介：\n'+eva
                        +'\n评分：\t\t'+str(sc) 
                        +'\n风格：\t\t'+style+'\n配音演员列表：\t\t'+actors+'\n地区：\t\t'+region 
                        +'\n总集数：\t\t'+str(tot)+'\n播放量：\t\t'+str(view)+'\n弹幕数量：\t\t'+str(dmk)+'\n追番人数：\t\t'+str(fav)
                        +'\n投币数量：\t\t' 
                        +str(coin))
                edt.config(state=db)
def md6():
    vid=ipti(title=ttl,prompt='输入B站视频AV号(不加av)->')
    if vid==None:
        return None
    try:
        bvid=av2bv(vid)
    except Exception:
        warn(title=ttl,message='AV号非法!')
    else:
        outsmall()
        edt.insert(ist,'BV号：BV'+str(bvid))
        edt.config(state=db)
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
            return None
        try:
            avid=bv2av(vid[2:])
        except Exception:
            warn(title=ttl,message='BV号非法!')
        else:
            outsmall()
            edt.insert(ist,'av号：'+str(avid))
            edt.config(state=db)
def md8():
    info(title=ttl,message='格式：\nID, 图片网址, 图片名称\n点击确定开始，网站输出在一个窗口中')
    url='http://app.bilibili.com/x/v2/splash/brand/list?appkey=1d8b6e7d45233436&ts=0&sign=78a89e153cd6231a4a4d55013aa063ce'
    page=requests.get(url)
    soup=page.json()
    ls=soup['data']['list']
    outpt()
    for i in ls:
        ids=str(i['id'])
        thumb=i['thumb']
        thumb_name=i['thumb_name']
        edt.insert(ist,ids+', '+thumb+', '+thumb_name+'\n')
    edt.configure(state=db)
def md9():
    vid=ipt(title=ttl,prompt='输入B站视频av号->')
    if vid==None:
        return None
    while vid!=None and vid[0:1] not in lvid1 and vid not in lvid1:
        warn(title=ttl,message='请重新输入')
        vid=ipt(title=ttl,prompt='输入B站视频av号->')
    else:
        if vid==None:
            return None
        sor=ipti(title=ttl,prompt='输入评论排序方式：\n0/3：按热度（默认）\n1：按热度+时间\n2：按时间')
        if sor==None:
            sor=0
        pn=ipti(title=ttl,prompt='输入评论页码数，每页固定15个评论(默认第一页)->')
        if pn==None:
            pn=1
        url2='https://api.bilibili.com/x/v2/reply/main?type=1&ps=15&next='+str(pn)+'&mode='+str(sor)+'&oid='+vid
        page2=requests.get(url2)
        soup2=page2.json()
        code=soup2['code']
        if code!=0:
            msge=soup2['message']
            warn(title=ttl,message='获取失败！原因：'+msge+'('+str(code)+')')
        else:
            outpt()
            rpls=soup2['data']['replies']
            for i in rpls:
                mbe=i['member']
                ct=i['content']
                uid=i["mid"]
                uname=mbe['uname']
                sex=mbe["sex"]
                sign=mbe["sign"]
                msg=ct["message"]
                rpl=i["replies"]
                edt.insert(ist,'评论者UID：'+str(uid)+'\n评论者昵称：'+uname+'\n评论者性别：'+sex+'\n评论者用户签名：'+sign+'\n评论内容：'+msg+'\n回复内容：')
                if rpl!=None:
                    edt.insert(ist,'[')
                    k=0
                    for n in rpl:
                        k+=1
                        mber=n["member"]
                        uid=n["mid"]
                        uname=mber["uname"]
                        sex=mber["sex"]
                        sign=mber["sign"]
                        ctr=n['content']
                        msg=ctr["message"]
                        tme=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(n['ctime']))
                        edt.insert(ist,'回复者'+str(k)+'：(\n回复者UID：'+str(uid)+'\n回复者昵称：'+uname+'\n回复者性别：'+sex+'\n回复者用户签名：'+sign+'\n回复内容：'+msg+'\n回复发布时间：'+tme+')\n')
                    edt.insert(ist,']\n')
                else:
                    edt.insert(ist,'暂无回复\n')
                tme=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(i['ctime']))
                edt.insert(ist,'主评论发布时间：'+tme)
                edt.insert(ist,'\n————————————————————\n')
            edt.configure(state=db)
def md10():
    info(title=ttl,message='正在开发，敬请期待')
def md11():
    page=requests.get('https://api.bilibili.com/x/web-interface/search/type?search_type=video&keyword=114514')
    soup=page.json()
    if soup['code']==-412:
        warn(title=ttl,message=soup['message']+'，请先登录！！！')
    elif soup['code']!=0:
        warn(title=ttl,message='出现错误：'+soup['message']+'('+str(soup['code'])+')')
    else:
        searkey=ipt(title=ttl,prompt='输入你要搜索的内容->')
        if searkey==None:
            return None
        pge=ipti(title=ttl,prompt='输入搜索内容页码（一页20个，默认第一页）->')
        if pge==None:
            pge=1
        url2='https://api.bilibili.com/x/web-interface/search/type?search_type=video&keyword='+searkey+'&page='+str(pge)
        odrl={0:'totalrank',1:'click',2:'pubdate',3:'dm',4:'stow',5:'scores',None:'totalrank'}
        odri=ipti(title=ttl,prompt='输入排序方式：\n0:综合排序（默认）\n1:最多点击\n2:最新发布\n3:最多弹幕\n4:最多收藏\n5:最多评论')
        try:
            odr=odrl[odri]
        except Exception:
            odr=odrl[0]
        dura=ipti(title=ttl,prompt='输入视频时长：\n0:全部（默认）\n1:10min以下\n2:10-30min\n3:30-60min\n4:60min以上')
        if dura==None or not 0<=dura<=4:
            dura=0
        url2+='&order='+odr+'&duration'+str(dura)
        page2=requests.get(url2)
        soup2=page2.json()
        try:
            resl=soup2['data']['result']
        except Exception:
            warn(title=ttl,message='无结果')
        else:
            outpt()
            for i in resl:
                uname=i['author']
                uid=str(i['mid'])
                titl=i['title']
                titl=titl.replace('<em class="keyword">','[[[').replace('</em>',']]]')
                avid=str(i['aid'])
                bvid=i['bvid']
                urls='https://www.bilibili.com/video/'+bvid
                dura=i['duration']
                tpn=i['typename']
                tpid=i['typeid']
                play=str(i['play'])
                like=str(i['like'])
                favo=str(i['favorites'])
                tag=i['tag']
                edt.insert(ist,'视频标题：\t\t'+titl+'\n视频AV号：\t\tav'+avid+'\n视频BV号：\t\t'+bvid+'\n视频标签：\t\t'+tag
                           +'\n视频总时长：\t\t'+dura \
                           +'\n视频分区；id：\t\t'+tpn+'；'+tpid+'\n播放量：\t\t'+play+'\n点赞量：\t\t'+like+'\n收藏量：\t\t'
                           +favo+'\n视频链接：\t\t'+urls \
                           +'\nUP主昵称；UID：\t\t'+uname+'；'+uid)
                edt.insert(ist,'\n————————————————————————————————————————————————\n')
            edt.configure(state=db)
def md12():
    info(title=ttl,message='正在开发，敬请期待')
def md13():
    while True:
        vid=ipt(title=ttl,prompt='输入B站视频av号或BV号或者链接（不加av或BV按av号算，链接目前只支持BV，每次都有可能不一样）->')
        if vid==None:
            return None
        lvid2=['av','BV','bv']
        if vid[:4]=='http':
            try:
                vid=vid[vid.index('BV'):][:12]
            except Exception:
                vid='ytdb'
        if vid!=None and vid[0:2] not in lvid2 and vid[0:1] not in lvid1 and vid not in lvid1:
            warn(title=ttl,message='请重新输入')
        else:
            break
    if vid==None:
        return None
    if vid[0:2]=='av' or vid[0:2]=='BV' or vid[0:2]=='bv':
        url='https://www.bilibili.com/video/'+vid
    elif vid[0:1] in lvid1:
        url='https://www.bilibili.com/video/av'+vid
    if vid[0:2]=='av':
        avid=vid[2:]
        url2='https://api.bilibili.com/x/web-interface/archive/related?aid='+avid
        page2=requests.get(url2)
        soup2=page2.json()
    elif vid[0:1] in lvid1:
        avid=vid
        url2='https://api.bilibili.com/x/web-interface/archive/related?aid='+vid
        page2=requests.get(url2)
        soup2=page2.json()
    elif vid[0:2]=='BV' or vid[0:2]=='bv':
        url3='https://api.bilibili.com/x/web-interface/archive/related?bvid='+vid
        page3=requests.get(url3)
        soup2=page3.json()
    code=soup2["code"]
    if code!=0:
        msge=soup2['message']
        if msge=='啥都木有':
            msge='视频不存在'
        warn(title=ttl,message='由于 '+msge+'('+str(code)+') ，信息获取失败！')
    else:
        data=soup2['data']
        if len(data)==0:
            warn(title=ttl,message='无数据')
        else:
            outpt()
            for i in data:
                avid=str(i['aid'])
                bvid=i['bvid']
                tpn=i['tname']
                tpid=str(i['tid'])
                intr=i['desc']
                titl=i['title']
                uname=i['owner']['name']
                uid=str(i['owner']['mid'])
                stat=i['stat']
                play=str(stat['view'])
                danm=str(stat['danmaku'])
                rpl=str(stat['reply'])
                favo=str(stat['favorite'])
                coin=str(stat['coin'])
                shar=str(stat['share'])
                dura='%02d:%02d'%divmod(i['duration'],60)
                like=str(stat['like'])
                url4=i['short_link_v2']
                edt.insert(ist,'视频标题：\t\t'+titl+'\n视频AV号：\t\tav'+avid+'\n视频BV号：\t\t'+bvid+'\n视频简介：\n'+intr
                            +'\n视频时长：\t\t'+dura \
                            +'\n视频分区；id：\t\t'+tpn+'；'+tpid+'\n播放量：\t\t'+play+'\n点赞量：\t\t'+like+'\n收藏量：\t\t'+favo
                            +'\n弹幕量：\t\t'+danm \
                            +'\n评论量：\t\t'+rpl+'\n投币量：\t\t'+coin+'\n分享量：\t\t'+shar+'\n视频短链接：\t\t'+url4 \
                            +'\nUP主昵称；UID：\t\t'+uname+'；'+uid)
                edt.insert(ist,'\n————————————————————————————————————————————————\n')
            edt.configure(state=db)
def md14():
    sid=ipti(title=ttl,prompt='输入B站音频AUID（不加au）')
    if sid==None:
        return None
    sid=str(sid)
    url='https://www.bilibili.com/audio/music-service-c/web/song/info?sid='+sid
    page=requests.get(url)
    soup=page.json()
    code=soup['code']
    if code!=0:
        msge=soup['msg']
        warn(title=ttl,message='出现错误：'+msge+'('+str(code)+')')
    else:
        data=soup['data']
        url2='https://www.bilibili.com/audio/au'+sid
        uid=data['uid']
        uname=data['uname']
        auth=data['author']
        titl=data['title']
        intr=data['intro']
        avid=data['aid']
        if avid==0:
            avid,bvid='无','无'
        else:
            avid=str(avid)
            bvid=data['bvid']
        outsmall()
        edt.insert(ist,'音频标题：\t\t'+titl+'\n音频简介：\n'+intr+'\n关联视频AV号：\t\t'+avid+'\n关联视频BV号：\t\t'+bvid \
             +'\nUP主昵称：\t\t'+uname+'\nUP主UID：\t\t'+str(uid)+'\n音频链接：\t\t'+url2)
        edt.config(state=db)
def md15():
    rid=ipti(title=ttl,prompt='输入直播间ID->')
    if rid==None:
        return None
    rid=str(rid)
    url='https://api.live.bilibili.com/room/v1/Room/get_info?room_id='+rid
    page=requests.get(url)
    soup=page.json()
    code=soup['code']
    if code!=0:
        mesg=soup['message']
        warn(title=ttl,message='发生错误：'+mesg+'('+str(code)+')')
    else:
        data=soup['data']
        uid=str(data['uid'])
        rid=str(data['room_id'])
        if data['short_id']==0:
            shortid='无短号'
        else:
            shortid=str(data['short_id'])
        prid=data['parent_area_id']
        prea=data['parent_area_name']
        arid=data['area_id']
        area=data['area_name']
        titl=data['title']
        livt=data['live_time']
        if livt=='0000-00-00 00:00:00':
            livt='未开播'
        badgedict={'v_company':'机构认证：','v_person':'个人认证：'}
        badge=data['new_pendants']['badge']
        desc=data['description']
        badg=''
        if badge==None:
            badg+='未认证'
        else:
            badg+=badgedict[badge['name']]+badge['desc']
        outsmall()
        edt.insert(ist,'直播间标题：\t\t'+titl+'\n直播间简介：\n'+desc+'\n开播时间：\t\t'+livt+'\n分区；代码：\t\t'+area+'；'+str(arid) \
             +'\n父分区；代码：\t\t'+prea+'；'+str(prid)+'\n播主UID：\t\t'+str(uid)+'\n直播间号：\t\t'+rid+'\n直播间短号：\t\t'+shortid)
        edt.config(state=db)
def md16():
    uid=ipti(title=ttl,prompt='输入播主UID->')
    if uid==None:
        return None
    uid=str(uid)
    url='https://api.live.bilibili.com/live_user/v1/Master/info?uid='+uid
    soup=requests.get(url).json()
    code=soup['code']
    if code!=0:
        emsg=soup['msg']
        warn(title=ttl,message='发生错误：'+emsg+'('+str(code)+')')
    else:
        data=soup['data']
        uname=data['info']['uname']
        lv=str(data['exp']['master_level']['level'])
        fans=str(data['follower_num'])
        rid=str(data['room_id'])
        medalname=data['medal_name']
        content=data['room_news']['content']
        ctime=data['room_news']['ctime']
        outsmall()
        edt.insert(ist,'播主昵称：\t\t'+uname+'\n播主UID：\t\t'+str(uid)+'\n播主直播等级：\t\t'+lv+'\n粉丝数：\t\t'+fans \
             +'\n粉丝勋章名称：\t\t'+medalname+'\n直播间公告：\n'+content+'\n公告发布时间：\t\t'+ctime+'\n直播间号：\t\t'+rid)
        edt.config(state=db)
def md17():
    info(title=ttl,message='正在开发，敬请期待')
def md18():
    url='https://api.bilibili.com/x/web-interface/popular/precious?'
    page=requests.get(url)
    soup=page.json()
    code=soup['code']
    if code!=0:
        warn(title=ttl,message='出现错误：'+soup['message']+'('+str(code)+')')
    else:
        data=soup['data']
        outpt()
        edt.insert(ist,data['title']+'——'+data['explain']+'\n——————————————————————————————————————————————————\n')
        lst=data['list']
        for i in lst:
            avid=str(i['aid'])
            bvid=i['bvid']
            fp=str(i['videos'])
            tpn=i['tname']
            tpid=str(i['tid'])
            titl=i['title']
            pbd=i['pubdate']
            pbdate=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(pbd))
            desc=i['desc']
            dura='%02d:%02d'%divmod(i['duration'],60)
            uid=str(i['owner']['mid'])
            uname=i['owner']['name']
            stat=i['stat']
            view=str(stat['view'])
            danm=str(stat['danmaku'])
            rpl=str(stat['reply'])
            favo=str(stat['favorite'])
            coin=str(stat['coin'])
            shar=str(stat['share'])
            like=str(stat['like'])
            try:
                location=i['pub_location']
            except Exception:
                location='无信息'
            surl=i['short_link_v2']
            reas=i['achievement']
            edt.insert(ist,'视频标题：\t\t'+titl+'\n视频AV号：\t\tav'+avid+'\n视频BV号：\t\t'+bvid+'\n视频简介：\n'+desc
                    +'\n视频总时长：\t\t'+dura 
                    +'\n视频分区；id：\t\t'+tpn+'；'+tpid+'\n发布日期：\t\t'+pbdate+'\n视频分P总数：\t\t'+fp+'\n受推荐理由：\t\t'+reas
                    +'\n播放量：\t\t'+view+'\n点赞量：\t\t'+like+'\n收藏量：\t\t'+favo+'\n弹幕量：\t\t'+danm 
                    +'\n评论量：\t\t'+rpl+'\n投币量：\t\t'+coin+'\n分享量：\t\t'+shar+'\n视频发布地区：\t\t'+location
                    +'\n视频短链接：\t\t'+surl 
                    +'\nUP主昵称；UID：\t\t'+uname+'；'+uid)
            edt.insert(ist,'\n——————————————————————————————————————————————————\n')
        edt.configure(state=db)
def md19():
    uid=ipti(title=ttl,prompt='输入B站UID->')
    url='https://api.bilibili.com/x/relation/stat?vmid='+str(uid)
    url3='https://api.vc.bilibili.com/account/v1/user/cards?uids='+str(uid)
    soup3=requests.get(url3).json()
    code3=soup3['code']
    if code3!=0:
        nm='[获取失败：'+str(code3)+'--'+soup3['message']+']'
    else:
        nm=soup3['data'][0]['name']
    time.sleep(0.1)
    tsl=0
    while tsl<1:
        tsl=ipti(title=ttl,prompt='输入请求间隔时间（秒）->')
        if tsl<1:
            warn(title=ttl,message='警告：时间太短！时间要求不小于1秒！')
    outlabel()
    def getuserfansrealtime():
        labl=tkinter.Label(otyp)
        labl.pack()
        while True:
            text=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(time.time()))+'，UID:'+str(uid)+'，昵称：'+nm
            try:
                soup=requests.get(url).json()
            except Exception:
                text+='  页面未回应'
            else:
                code=soup['code']
                if code!=0:
                    msger=soup['message']
                    text+='  发生错误：'+msger+'('+str(code)+')'
                else:
                    fans=soup['data']['follower']
                    text+='，UID:'+str(uid)+'  粉丝数量：'+str(fans)
            finally:
                try:
                    labl.config(text=text,font=('Microsoft YaHei UI',11))
                    otyp.update()
                    time.sleep(tsl)
                except Exception:
                    return None
    t=threading.Thread(target=getuserfansrealtime)
    t.start()
    otyp.mainloop()
def mdlu():
    url='https://api.bilibili.com/x/space/myinfo?'
    page=requests.get(url)
    soup=page.json()
    code=soup['code']
    if code!=0:
        msge=soup['message']
        warn(title=ttl,message=msge+'('+str(code)+')')
    else:
        data=soup['data']
        uid=str(data['mid'])
        uname=data['name']
        sex=data['sex']
        ban=data['silence']
        sign=data['sign']
        lv=str(data['level'])
        if ban==0:
            ban='正常'
        elif ban==1:
            ban='被封禁'
        vipsit=data['vip']['label']['text']
        if vipsit=='':
            vipsit='<未开通大会员或已过期>'
        offic=data['official']['role']
        offict=data['official']['title']
        if offic==0:
            offic='未认证'
        elif 1<=offic<=2 or 7<=offic<=9:
            offic='个人认证：'
        elif 3<=offic<=6:
            offic='机构认证：'
        offic+=offict
        coin=str(data['coins'])
        birth=data['birthday']
        if birth<0:
            birthday='无生日数据'
        else:
            birthday=time.strftime('%Y-%m-%d',time.localtime(birth))
        pend=data['pendant']
        pendid=pend['pid']
        if pendid==0:
            pendn='无'
        else:
            pendn=pend['name']
        np=data['nameplate']
        npid=np['nid']
        if npid==0:
            npn='无'
        else:
            npn=np['name']+'——'+np['level']+'：'+np['condition']
        url2='https://api.bilibili.com/x/relation/stat?vmid='+uid
        soup2=requests.get(url2).json()
        fans=str(soup2['data']['follower'])
        follow=str(soup2['data']['following'])
        url3='https://member.bilibili.com/x2/creative/h5/calendar/event?ts=0'
        soup3=requests.get(url3).json()
        data3=soup3['data']
        code3=soup3['code']
        err3=0
        if code3!=0 or data3['pfs']==None:
            err3=1
            jointime='查询失败'+str(code3)
        if err3!=1:
            jt=data3['pfs']['profile']['jointime']
            jointime=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(jt))
        url4='https://api.bilibili.com/x/web-interface/nav?'
        soup4=requests.get(url4).json()
        data4=soup4['data']
        viptime=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(data4['vipDueDate']//1000))
        issm=bool(data4['is_senior_member'])
        moral=str(data4['moral'])
        if issm:
            seniormember='是'
        else:
            seniormember='否'
        isjr=data4['is_jury']
        if isjr:
            jury='是'
        else:
            jury='否'
        mble=bool(data4['mobile_verified'])
        if mble:
            mobile='已验证'
        else:
            mobile='未验证'
        em=bool(data4['email_verified'])
        if em:
            email='已验证'
        else:
            email='未验证'
        wallet=data4['wallet']
        bcoin=str(wallet['bcoin_balance'])
        coupon=str(wallet['coupon_balance'])
        exp=str(data4['level_info']['current_exp'])
        outpt()
        edt.insert(ist,'用户名：\t\t'+uname+'\nUID：\t\t'+uid+'\n性别：\t\t'+sex+'\n大会员状态：\t\t'+vipsit
                +'\n大会员到期时间：\t\t'+viptime
                +'\n入站时间：\t\t'+jointime 
                +'\n认证状态：\t\t'+offic+'\n账号状态：\t\t'+ban+'\n粉丝数：\t\t'+fans+'\n关注数：\t\t'+follow+'\n硬币数量：\t\t'+coin
                +'\nB币数量：\t\t'+bcoin
                +'\n其中B币券数量：\t\t'+coupon+'\n签名：\n'+sign+'\n等级：\t\t'+lv+'\n当前经验：\t\t'+exp+'\n生日：\t\t'+birthday
                +'\n头像框：\t\t'+pendn+'\n勋章：\t\t'+npn+'\n手机验证状态：\t\t'+mobile+'\n邮箱验证状态：\t\t'+email
                +'\n是否为硬核会员：\t\t'+seniormember+'\n是否为风纪委员：\t\t'+jury+'\n节操值：\t\t'+moral
                +'\nB站空间：\t\thttps://space.bilibili.com/'+uid)
        edt.configure(state=db)
def mdlogin():
    url4='https://api.bilibili.com/x/web-interface/nav?'
    page4=requests.get(url4)
    soup4=page4.json()
    code4=soup4['code']
    if code4==0:
        data4=soup4['data']
        uid=str(data4['mid'])
        names=data4['uname']
        info(title=ttl,message='您已经登录，无需重复操作。如需退出登录，重新打开程序即可。\n用户昵称：'+names+'\n用户UID：'+uid)
    else:
        url='https://passport.bilibili.com/x/passport-login/web/qrcode/generate?'
        page=requests.get(url)
        soup=page.json()
        code=soup['code']
        if code!=0:
            msge=soup['message']
            warn(title=ttl,message='发生错误：'+msge+'('+str(code)+')')
        else:
            qrcdurl=soup['data']['url']
            qrcdk=soup['data']['qrcode_key']
            url2='https://passport.bilibili.com/x/passport-login/web/qrcode/poll?qrcode_key='+qrcdk
            ipt(title=ttl,prompt='请求已发送，请将下面的链接复制到手机浏览器后唤起B站（需安装并登录），复制完后可关闭此窗口\
                （注意：有效期180秒！！）',initialvalue=qrcdurl)
            page2=requests.get(url2)
            soup2=page2.json()
            code2=soup2['data']['code']
            shuax=True
            while code2!=0 and shuax and code2!=86038:
                msg2=soup2['data']['message']
                shuax=askoc(title=ttl,message='点击确定刷新状态。\n当前：'+msg2+'('+str(code2)+')\n点击取消中止')
                page2=requests.get(url2)
                soup2=page2.json()
                code2=soup2['data']['code']
            else:
                if not shuax:
                    return None
                elif code2==86038:
                    err(title=ttl,message='链接已失效！请保证操作时间不超过三分钟！！！')
                else:
                    requests.get(soup2['data']['url'])
                    url4='https://api.bilibili.com/x/web-interface/nav?'
                    page4=requests.get(url4)
                    soup4=page4.json()
                    code4=soup4['code']
                    if code4!=0:
                        msge4=soup4['message']
                        err(title=ttl,message='登录失败！('+msge4+'-'+str(code4)+')')
                    else:
                        data4=soup4['data']
                        uid=str(data4['mid'])
                        names=data4['uname']
                        info(title=ttl,message='登录成功！\n用户昵称：'+names+'\n用户UID：'+uid)
def mdab():
    outsmall()
    edt.insert(ist,about)
    edt.configure(state=db)
def mdlg():
    if logerr==0:
        outpt()
        edt.insert(ist,dl0)
        edt.configure(state=db)
    else:
        warn(title=ttl,message='更新日志文件丢失')
def mdcc():
    info(title=ttl,message='感谢使用。\n程序开发者：辰浅\n开发者QQ：2311804153\n未经授权，禁止盗用！！！')
    loading.destroy()
photo=tkinter.PhotoImage(file='ClaraCopied.png')
il=tkinter.Label(loading,image=photo)
il.pack(side=tkinter.LEFT)
sl=label(loading,text='B站查询实用工具\n'+version,font=('楷体',15),fg='blue')
sl.pack()
sl1=label(loading,text='终结测试版',font=('楷体',10),fg='red')
sl1.pack()
about='''程序开发：浅色の漫天星辰
开发者B站首页：https://space.bilibili.com/347752309
开发者QQ：2311804153
交流群：240742269
程序版本：'''+version+'''
更新时间：2023年6月13日
目前此程序仍然处于开发阶段，若想关注后续更新，可关注开发者QQ
若有部分功能失效，请及时告诉我，将会尽快尽力修复！'''
mpl={1:('查询用户信息',md1),2:('查询昵称是否可用',md2),3:('查询视频信息',md3),4:('查询专栏信息',md4),5:('查询影视信息',md05),
     6:('AV号转BV号',md6),7:('BV号转AV号',md7),8:('获取APP首页壁纸',md8),9:('查询视频评论',md9),10:('查询其他评论(D)',md10),
     11:('搜索视频（请先登录）',md11),12:('搜索其他（请先登录）(D)',md12),13:('获取单视频推荐列表',md13),14:('查询音频信息',md14),
     15:('查询直播间信息（直播间ID）',md15),16:('查询用户对应直播间信息',md16),17:('获取最新视频排行榜(D)',md17),
     18:('获取入站必刷视频',md18),19:('查看粉丝实时变动数据',md19),
     'lu':('登录用户信息',mdlu),'login':('登录（链接模拟扫码）',mdlogin),'ab':('关于此程序',mdab),'lg':('更新日志',mdlg),
     'cc':('退出',mdcc)}
loading.title(ttl)
lvid1=[str(i) for i in range(-2,10)]
info(title=ttl,message='欢迎使用'+ttl+'\n'+'开发者B站首页：https://space.bilibili.com/347752309')
for i in mpl:
    bto=btn(loading,text=mpl[i][0],command=mpl[i][1])
    bto.pack()
loading.mainloop()
