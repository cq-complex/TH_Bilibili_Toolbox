#当前代码总行数：2475
#如果程序直接运行时，无法正常运行，请下载安装requests、pyglet和rsa插件，并且检查
import tkinter.messagebox #TK消息框
import tkinter.simpledialog #TK输入框
import tkinter.font
pygl=True
avbv_tr=True
try:
    import pyglet
except Exception:
    pygl=False
import os
import requests as rq #requests
import time
import UsersEgg #彩蛋插件
import threading
import foreign #多语言插件
from pathlib import Path
from webbrowser import open as wopen
try:
    from avbv import * #AVBV互转插件
except Exception:
    avbv_tr=False
loading=tkinter.Tk()
info=tkinter.messagebox.showinfo
warn=tkinter.messagebox.showwarning
err=tkinter.messagebox.showerror
askoc=tkinter.messagebox.askokcancel
ipt=tkinter.simpledialog.askstring
ft=tkinter.font.Font
ipti=tkinter.simpledialog.askinteger
btn=tkinter.Button
ist=tkinter.INSERT
db=tkinter.DISABLED
norm=tkinter.NORMAL
requests=rq.session()
label=tkinter.Label
version='V0.9.99.2' #版本号
ttl='氚氢B站工具箱 '+version #标题
if pygl:
    try:
        pyglet.options['win32_gdi_font']=True
        p='./HS/'
        flist=os.listdir(p)
        for i in flist:
            fpath=Path(__file__).parent / ('./HS/'+i)
            pyglet.font.add_file(str(fpath))
    except Exception as ex:
        warn(title=ttl,message=f'Pyglet加载出错：{ex}\nFailed to load Pyglet: {ex}')
        pygl=False
try:
    from log import * #更新日志
except Exception:
    logerr=1
else:
    logerr=0
sess_data='8c771ab8%2C1720518802%2Ce3f8f%2A12CjBO3A6YeFO6qKd_Ll-85cvLj2vO_GcY2dVF-cqdEzwUR6KJjsfD142MtGlFlKLo6WcSVjV1STZacDBPbEVvdEJTYXV4NnFZejZKMXlEMW15YmFqSHJ2WTd4djBCSi1RVW95NFhJTnQyeEEzeEdIX2dvMjVSa1J5a0ZtMlZSM3NZQ1lJMmZxTFZnIIEC'
headers={
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Cookie": f"SESSDATA={sess_data}"
    }
fon=('HarmonyOS Sans SC',9) #默认中文字体
loading.iconbitmap('icon.ico')
label()
lang_desc='''
0或其他：简体中文
1: English
2：繁體中文
3：日本語
4: Deutsch
5: Français
6: ไทย
7: 한국어 (개발 중)
8: Русский (В разработке)
9: Tiếng Việt
10: Português (Em desenvolvimento)
11: Español (En desarrollo)
12: Հայերեն (Զարգացման պայմաններում)
13: Türkçe (Geliştirilme aşamasında)
14: አማርኛ (በልማት ላይ)'''
lang=1
fnt=0
if not pygl:
    fnt=1
legal=1
try:
    with open('./initialize.txt','r') as i:
        k=i.read().split('\n')
        try:
            langs=int(k[0][k[0].index('=')+1:])
            fnts=int(k[1][k[1].index('=')+1:])
        except Exception:
            warn(title=ttl,message='初始化文件不合法\nIllegal initialization file')
            legal=0
except Exception:
    initialize=0
else:
    initialize=legal
ld=foreign.chooselang[lang]+lang_desc
#0简体中文zh-CN 1英语en-GB 2繁体中文zh-TW 3日语ja-JP 4德语de-DE 
#5法语fr-FR 6泰语th-TH 7韩语ko-KR 8俄语ru-RU 
#9越南语vi-VN 10葡萄牙语pt-PT 11西班牙语es-ES 12亚美尼亚语hy-AM 
#13土耳其语tr-TR 14阿姆哈拉语am-ET
if not initialize:
    lang=ipti(title=ttl,prompt=ld)
else:
    lang=langs
    fnt=fnts
if lang in [i for i in range(15)]:
    pass
else:
    lang=0
fon=(foreign.fonts[lang][fnt],9)
ttll=[i+version for i in [
    '氚氢B站工具箱 ',
    'TH Bilibili Toolbox ',
    '氚氫B站工具箱 ',
    'TH Bilibiliツールボックス ',
    'TH Bilibili Werkzeugkasten ',
    'Boîte à outils TH bilibili ',
    'กล่องเครื่องมือ TH Bilibili ',
    'TH Bilibili 도구 상자 ',
    'Набор инструментов TH Bilibili ',
    'Hộp công cụ TH Bilibili ',
    'Caixa de Ferramentas TH Bilibili ',
    'La Caja de herramientas Th bilibili ',
    'TH Բիլիբիլի գործիքների տուփ ',
    'TH Bilibili Araç Kutusu ',
    'TH Bilibili ቱልባር '
]]
ttl=ttll[lang]
def outpt(): #大窗口
    global otyp
    otyp=tkinter.Tk()
    otyp.title(ttl)
    otyp.iconbitmap('icon.ico')
    global edt
    scrollbar_v=tkinter.Scrollbar(otyp)
    scrollbar_v.pack(side='right',fill='y')
    edt=tkinter.Text(otyp,height=40,width=140,yscrollcommand=scrollbar_v.set,font=fon)
    edt.pack()
    if lang==0:
        bcanc=btn(otyp,text='确定',command=otyp.destroy)
    elif lang==1:
        bcanc=btn(otyp,text='OK',command=otyp.destroy)
    elif lang==2:
        bcanc=btn(otyp,text='確定',command=otyp.destroy)
    elif lang==3:
        bcanc=btn(otyp,text='確かですか',command=otyp.destroy)
    elif lang==4:
        bcanc=btn(otyp,text='Okay',command=otyp.destroy)
    elif lang==5:
        bcanc=btn(otyp,text='D’accord',command=otyp.destroy)
    elif lang==6:
        bcanc=btn(otyp,text='กตกลง',command=otyp.destroy)
    elif lang==7:
        bcanc=btn(otyp,text='그래',command=otyp.destroy)
    elif lang==8:
        bcanc=btn(otyp,text='Хорошо',command=otyp.destroy)
    elif lang==9:
        bcanc=btn(otyp,text='Ok',command=otyp.destroy)
    elif lang==10:
        bcanc=btn(otyp,text='Ok',command=otyp.destroy)
    elif lang==11:
        bcanc=btn(otyp,text='De acuerdo',command=otyp.destroy)
    bcanc.pack()
def outsmall(): #小窗口
    global otyp
    otyp=tkinter.Tk()
    otyp.title(ttl)
    otyp.iconbitmap('icon.ico')
    global edt
    scrollbar_v=tkinter.Scrollbar(otyp)
    scrollbar_v.pack(side='right',fill='y')
    edt=tkinter.Text(otyp,height=20,width=140,yscrollcommand=scrollbar_v.set,font=fon)
    edt.pack()
    if lang==0:
        bcanc=btn(otyp,text='确定',command=otyp.destroy)
    elif lang==1:
        bcanc=btn(otyp,text='OK',command=otyp.destroy)
    elif lang==2:
        bcanc=btn(otyp,text='確定',command=otyp.destroy)
    elif lang==3:
        bcanc=btn(otyp,text='確かですか',command=otyp.destroy)
    elif lang==4:
        bcanc=btn(otyp,text='Okay',command=otyp.destroy)
    elif lang==5:
        bcanc=btn(otyp,text='D’accord',command=otyp.destroy)
    elif lang==6:
        bcanc=btn(otyp,text='กตกลง',command=otyp.destroy)
    elif lang==7:
        bcanc=btn(otyp,text='그래',command=otyp.destroy)
    elif lang==8:
        bcanc=btn(otyp,text='Хорошо',command=otyp.destroy)
    elif lang==9:
        bcanc=btn(otyp,text='Ok',command=otyp.destroy)
    elif lang==10:
        bcanc=btn(otyp,text='Ok',command=otyp.destroy)
    elif lang==11:
        bcanc=btn(otyp,text='De acuerdo',command=otyp.destroy)
    bcanc.pack()
def outlabel(): #标签窗口
    global otyp
    otyp=tkinter.Tk()
    otyp.title(ttl)
    otyp.iconbitmap('icon.ico')
    otyp.geometry('800x200')
def md1(): #查询用户信息
    global page3,page2
    if lang==0:
        uid=ipti(title=ttl,prompt='输入B站UID...')
    elif lang==1:
        uid=ipti(title=ttl,prompt='Input Bilibili User ID...')
    elif lang==2:
        uid=ipti(title=ttl,prompt='輸入B站UID...')
    elif lang==3:
        uid=ipti(title=ttl,prompt='BilibiliユーザーIDを入力...')
    elif lang==4:
        uid=ipti(title=ttl,prompt='Bitte geben Sie die Bilibili-Benutzer-ID ein...')
    elif lang==5:
        uid=ipti(title=ttl,prompt='Entrez l’ID utilisateur Bilibili...')
    elif lang==6:
        uid=ipti(title=ttl,prompt='ใส่ ID ผู้ใช้ Bilibili...')
    elif lang==7:
        uid=ipti(title=ttl,prompt='Bilibili 사용자 ID 입력...')
    elif lang==9:
        uid=ipti(title=ttl,prompt='Nhập ID người dùng Bilibili...')
    if uid==None:
        return None
    ero=0
    uid=str(uid)
    url='https://space.bilibili.com/'+uid
    url3='https://api.vc.bilibili.com/account/v1/user/cards?uids='+uid
    try:
        page3=requests.get(url3,headers=headers)
    except Exception as e:
        ertxt=str(e)
        if lang==0:
            warn(title=ttl,message='发生错误：'+ertxt)
        elif lang!=0:
            if lang==1:
                warn(title=ttl,message='An error occurred: '+ertxt)
            elif lang==2:
                warn(title=ttl,message='發生錯誤：'+ertxt)
            elif lang==3:
                warn(title=ttl,message='エラーが発生しました: '+ertxt)
            elif lang==4:
                warn(title=ttl,message='Ein Fehler ist aufgetreten: '+ertxt)
            elif lang==5:
                warn(title=ttl,message='Une erreur s’est produite : '+ertxt)
            elif lang==6:
                warn(title=ttl,message='เกิดข้อผิดพลาด: '+ertxt)
            elif lang==7:
                warn(title=ttl,message='오류가 발생했습니다: '+ertxt)
            elif lang==8:
                warn(title=ttl,message='Произошла ошибка: '+ertxt)
            elif lang==9:
                warn(title=ttl,message='Đã xảy ra lỗi: '+ertxt)
        return None
    soup3=page3.json()
    url2='https://api.bilibili.com/x/web-interface/card?mid='+uid
    try:
        page2=requests.get(url2,headers=headers)
    except Exception as e:
        ertxt=str(e)
        if lang==0:
            warn(title=ttl,message='发生错误：'+ertxt)
        elif lang!=0:
            if lang==1:
                warn(title=ttl,message='An error occurred: '+ertxt)
            elif lang==2:
                warn(title=ttl,message='發生錯誤：'+ertxt)
            elif lang==3:
                warn(title=ttl,message='エラーが発生しました: '+ertxt)
            elif lang==4:
                warn(title=ttl,message='Ein Fehler ist aufgetreten: '+ertxt)
            elif lang==5:
                warn(title=ttl,message='Une erreur s’est produite : '+ertxt)
            elif lang==6:
                warn(title=ttl,message='เกิดข้อผิดพลาด: '+ertxt)
            elif lang==7:
                warn(title=ttl,message='오류가 발생했습니다: '+ertxt)
            elif lang==8:
                warn(title=ttl,message='Произошла ошибка: '+ertxt)
            elif lang==9:
                warn(title=ttl,message='Đã xảy ra lỗi: '+ertxt)
        return None
    soup2=page2.json()
    code2=soup2['code']
    code=soup3["code"]
    if code!=0:
        ero=1
        ertxt=soup3['message']
        if lang!=0:
            ertxt=foreign.lang1[code][lang-1]
    elif len(soup3['data'])==0:
        ero=1
        if lang==0:
            ertxt='请求成功，但用户信息为空。'
        elif lang==1:
            ertxt='Request succeeded, but empty user information was returned.'
        elif lang==2:
            ertxt='請求成功，但用戶資訊為空。'
        elif lang==3:
            ertxt='要求は成功しましたが、空のユーザー情報が返されました'
        elif lang==4:
            ertxt='Die Anforderung war erfolgreich, aber es wurden leere Benutzerinformationen zurückgegeben.'
        elif lang==5:
            ertxt='La demande a réussi, mais des informations utilisateur vides ont été renvoyées.'
        elif lang==6:
            ertxt='คําขอสําเร็จ แต่ข้อมูลผู้ใช้ที่ว่างเปล่าถูกส่งคืน'
        elif lang==7:
            ertxt='요청이 성공했지만 빈 사용자 정보가 반환되었습니다.'
        elif lang==9:
            ertxt='Yêu cầu thành công, nhưng thông tin người dùng trống đã được trả về.'
    else:
        data=soup2['data']['card']
        nm=data["name"]
        sx=data["sex"]
        data3=soup3['data'][0]
        if lang!=0:
            sx=foreign.lang1[sx][lang-1]
        ban=data3["silence"]
        lv=str(data["level_info"]['current_level'])
        sign=data["sign"]
        if lang==0 or lang==2:
            if ban==0:
                ban='正常'
            elif ban==1:
                ban='被封禁'
        elif lang==1:
            if ban==0:
                ban='Normal'
            elif ban==1:
                ban='Banned'
        elif lang==3:
            if ban==0:
                ban='正常'
            elif ban==1:
                ban='禁止'
        elif lang==4:
            if ban==0:
                ban='Normal'
            elif ban==1:
                ban='Verboten'
        elif lang==5:
            if ban==0:
                ban='Normal'
            elif ban==1:
                ban='Interdit'
        elif lang==6:
            if ban==0:
                ban='ปกติ'
            elif ban==1:
                ban='ห้าม'
        elif lang==7:
            if ban==0:
                ban='보통'
            elif ban==1:
                ban='금지'
        elif lang==9:
            if ban==0:
                ban='Bình thường'
            elif ban==1:
                ban='Bị cấm'
        vipsit=data['vip']['label']['text']
        if vipsit=='':
            if lang==0:
                vipsit='未开通大会员或已过期'
            elif lang==1:
                vipsit='Big member is not opened or out of date'
            elif lang==2:
                vipsit='未開通大會員或已過期'
            elif lang==3:
                vipsit='ビッグメンバーが開いていないか、古くなっています'
            elif lang==4:
                vipsit='Großes Mitglied ist nicht geöffnet oder veraltet'
            elif lang==5:
                vipsit='Le grand membre n’est pas ouvert ou n’est pas à jour'
            elif lang==6:
                vipsit='สมาชิกรายใหญ่ไม่ได้เปิดหรือล้าสมัย'
            elif lang==7:
                vipsit='큰 멤버가 열려 있지 않거나 오래되었습니다.'
            elif lang==9:
                vipsit='Thành viên lớn không được mở hoặc lỗi thời'
        elif lang!=0:
            vipsit=foreign.lang1[vipsit][lang-1]
        offic=data['Official']['role']
        offict=data['Official']['title']
        #birth=data['birthday']
        birth=-1
        if birth<0:
            if lang==0:
                birthday='无生日数据'
            elif lang==1:
                birthday='No birthday data'
            elif lang==2:
                birthday='無生日數據'
            elif lang==3:
                birthday='誕生日データなし'
            elif lang==4:
                birthday='Keine Geburtstagsdaten'
            elif lang==5:
                birthday='Pas de données sur la date de naissance'
            elif lang==6:
                birthday='ไม่มีข้อมูลวันเกิด'
            elif lang==7:
                birthday='생일 데이터 없음'
            elif lang==9:
                birthday='Không có dữ liệu ngày sinh'
        else:
            if lang==0 or lang==2 or lang==3 or lang==7:
                birthday=time.strftime('%Y-%m-%d',time.localtime(birth))
            elif lang==1 or lang==9:
                birthday=time.strftime('%m-%d-%Y',time.localtime(birth))
            elif lang==4 or lang==5 or lang==6:
                birthday=time.strftime('%d-%m-%Y',time.localtime(birth))
        if offic==0:
            offic='未认证'
        elif 1<=offic<=2 or 7<=offic<=9:
            offic='个人认证：'
        elif 3<=offic<=6:
            offic='机构认证：'
        if lang!=0:
            offic=foreign.lang1[offic][lang-1]
        offic+=offict
    if code2!=0:
        ero=2
        ertxt2=soup2['message']
        if lang!=0:
            ertxt2=foreign.lang1[code2][lang-1]
    else:
        fans=str(soup2['data']['card']['fans']) # 在API中获取信息
        follow=str(soup2['data']['card']['friend'])
    if ero==0:
        if lang==0:
            messg='昵称：\t\t'+nm+'\nUID：\t\t'+uid+'\n性别：\t\t'+sx+'\n大会员状态：\t\t'+vipsit \
                    +'\n认证状态：\t\t'+offic+'\n账号状态：\t\t'+ban+'\n粉丝数：\t\t'+fans+'\n关注数：\t\t'+follow \
                    +'\n签名：\n'+sign+'\n等级：\t\t'+lv+'\n生日：\t\t'+birthday+'\nB站空间：\t\t'+url
        elif lang==1:
            messg='Username:\t\t\t'+nm+'\nUID:\t\t\t'+uid+'\nGender:\t\t\t'+sx+'\nBig member status:\t\t\t'+vipsit \
                    +'\nCertification status:\t\t\t'+offic+'\nAccount Status:\t\t\t'+ban+'\nFans quantity:\t\t\t'+fans+'\nFollow quantity:\t\t\t'+follow \
                    +'\nSign:\n'+sign+'\nLevel:\t\t\t'+lv+'\nBirthday: \t\t\t'+birthday+'\nBilibili space link:\t\t\t'+url
        elif lang==2:
            messg='昵稱：\t\t'+nm+'\nUID：\t\t'+uid+'\n性別：\t\t'+sx+'\n大會員狀態：\t\t'+vipsit \
                    +'\n認證狀態：\t\t'+offic+'\n帳號狀態：\t\t'+ban+'\n粉絲數：\t\t'+fans+'\n關注數：\t\t'+follow \
                    +'\n簽名：\n'+sign+'\n等級：\t\t'+lv+'\n生日：\t\t'+birthday+'\nB站空間：\t\t'+url
        elif lang==3:
            messg='ユーザー名：\t\t'+nm+'\nUID：\t\t'+uid+'\nジェンダー：\t\t'+sx+'\nビッグメンバーのステータス：\t\t'+vipsit \
                    +'\n認証取得状況：\t\t'+offic+'\nアカウントステータス：\t\t'+ban+'\nファン数：\t\t'+fans+'\nフォローするユーザーの数：\t\t'+follow \
                    +'\n署名：\n'+sign+'\n等級：\t\t'+lv+'\n誕生日：\t\t'+birthday+'\n空間リンク：\t\t'+url
        elif lang==4:
            messg='Nutzername:\t\t'+nm+'\nUID:\t\t'+uid+'\nGeschlecht:\t\t'+sx+'\nGroßer Mitgliedsstatus:\t\t'+vipsit \
                    +'\nStatus der Zertifizierung:\t\t'+offic+'\nKontostatus:\t\t'+ban+'\nAnzahl der Follower:\t\t'+fans+'\nAnzahl der Benutzer, denen Sie folgen möchten:\t\t'+follow \
                    +'\nUnterschrift:\n'+sign+'\nNiveau:\t\t'+lv+'\nGeburtstag:\t\t'+birthday+'\nLink des Bilibili-Raums:\t\t'+url
        elif lang==5:
            messg='Nom d’utilisateur:\t\t'+nm+'\nUID:\t\t'+uid+'\nGenre:\t\t'+sx+'\nStatut de membre important:\t\t'+vipsit \
                    +'\nStatut de la certification:\t\t'+offic+'\nStatut du compte:\t\t'+ban+'\nNombre de fans:\t\t'+fans \
                    +'\nSuivre le montant:\t\t'+follow \
                    +'\nSigne:\n'+sign+'\nNiveau:\t\t'+lv+'\nAnniversaire:\t\t'+birthday+'\nLien de l’espace Bilibili:\t\t'+url
        elif lang==6:
            messg='ชื่อผู้ใช้:\t\t\t'+nm+'\nยูไอดี:\t\t\t'+uid+'\nเพศ:\t\t\t'+sx+'\nสถานะสมาชิกขนาดใหญ่:\t\t\t'+vipsit \
                    +'\nสถานะการรับรอง:\t\t\t'+offic+'\nสถานะบัญชี:\t\t\t'+ban+'\nจํานวนแฟนๆ:\t\t\t'+fans+'\nจํานวนเงินที่ติดตาม:\t\t\t'+follow \
                    +'\nสัญลักษณ์:\n'+sign+'\nระดับ:\t\t\t'+lv+'\nวันเกิด: \t\t\t'+birthday+'\nลิงก์พื้นที่ Bilibili:\t\t\t'+url
        elif lang==7:
            messg='사용자 이름:\t\t\t'+nm+'\n사용자 ID:\t\t\t'+uid+'\n성별:\t\t\t'+sx+'\n빅 회원 상태:\t\t\t'+vipsit \
                    +'\n인증현황:\t\t\t'+offic+'\n계정 상태:\t\t\t'+ban+'\n팬 금액:\t\t\t'+fans+'\n팔로우 금액:\t\t\t'+follow \
                    +'\n기호:\n'+sign+'\n수준:\t\t\t'+lv+'\n생일: \t\t\t'+birthday+'\n빌리빌리 스페이스 링크:\t\t\t'+url
        elif lang==9:
            messg='Tên đăng nhập:\t\t'+nm+'\nUID:\t\t'+uid+'\nGiống:\t\t'+sx+'\nTrạng thái thành viên lớn:\t\t'+vipsit \
                    +'\nTình trạng chứng nhận:\t\t'+offic+'\nTrạng thái tài khoản:\t\t'+ban+'\nSố tiền người hâm mộ:\t\t'+fans \
                    +'\nTheo dõi số tiền:\t\t'+follow \
                    +'\nDấu:\n'+sign+'\nMức:\t\t'+lv+'\nSinh nhật:\t\t'+birthday+'\nLiên kết không gian Bilibili:\t\t'+url
        if lang==0:
            try:
                messg+='\n'+UsersEgg.eggd[int(uid)]
            except Exception:
                pass
        outsmall()
        edt.insert(ist,messg)
        edt.configure(state=db)
    elif ero==1:
        if lang==0:
            messg='由于 '+ertxt+'('+str(code)+')，只获取到以下信息：\nUID：\t\t'+uid+'\n粉丝数：\t\t'+fans+'\n关注数：\t\t'+follow \
                    +'\nB站空间：\t\t'+url
        elif lang==1:
            messg='Due to '+ertxt+'('+str(code)+'), only succeeded in getting the following information:\nUID:\t\t' \
                   +uid+'\nFan quantity:\t\t'+fans+'\nFollow quantity:\t\t'+follow+'\nBilibili space link:\t\t'+url
        elif lang==2:
            messg='由於 '+ertxt+'('+str(code)+')，只獲取到以下資訊：\nUID：\t\t'+uid+'\n粉絲數：\t\t'+fans+'\n關注數：\t\t'+follow \
                    +'\nB站空間：\t\t'+url
        elif lang==3:
            messg=''+ertxt+'('+str(code)+')なので、以下の情報しか得られません：\nUID：\t\t'+uid+'\nファン数：\t\t'+fans+'\nフォローするユーザーの数：\t\t'+follow \
                    +'\n空間リンク：\t\t'+url
        elif lang==4:
            messg='Aufgrund von '+ertxt+'('+str(code)+') konnten nur die folgenden Informationen erhalten werden:\nUID：\t\t'+uid+'\nAnzahl der Follower:\t\t'+fans+'\nAnzahl der Benutzer, denen Sie folgen möchten:\t\t'+follow \
                    +'\nLink des Bilibili-Raums:\t\t'+url
        elif lang==5:
            messg='En raison de '+ertxt+'('+str(code)+'), n’a réussi qu’à obtenir les informations suivantes :\nUID：\t\t'+uid+'\nNombre de fans:\t\t'+fans+'\nSuivre le montant:\t\t'+follow \
                    +'\nLien de l’espace Bilibili:\t\t'+url
        elif lang==6:
            messg='เนื่องจาก '+ertxt+'('+str(code)+') จึงประสบความสําเร็จในการรับข้อมูลต่อไปนี้เท่านั้น:\nยูไอดี:\t\t'+uid+'\nจํานวนแฟนๆ:\t\t'+fans+'\nจํานวนเงินที่ติดตาม:\t\t'+follow \
                    +'\nลิงก์พื้นที่ Bilibili:\t\t'+url
        elif lang==7:
            messg=''+ertxt+'('+str(code)+')로 인해, 다음 정보만 얻는 데 성공했습니다.\n사용자 ID:\t\t' \
                   +uid+'\n팬 금액:\t\t'+fans+'\n팔로우 금액:\t\t'+follow+'\n빌리빌리 스페이스 링크:\t\t'+url
        elif lang==9:
            messg='Do '+ertxt+'('+str(code)+'), chỉ thành công trong việc nhận được thông tin sau:\nUID：\t\t'+uid \
                    +'\nSố tiền người hâm mộ:\t\t'+fans+'\nTheo dõi số tiền:\t\t'+follow \
                    +'\nLiên kết không gian Bilibili:\t\t'+url
        outsmall()
        edt.insert(ist,messg)
        edt.configure(state=db)
    else:
        try:
            if lang==0:
                messg='由于 '+ertxt+'('+str(code)+')和 '+ertxt2+'('+str(code2)+')，信息获取失败！'
            elif lang==1:
                messg='Due to '+ertxt+'('+str(code)+') and '+ertxt2+'('+str(code2)+'), failed to get information!'
            elif lang==2:
                messg='由於 '+ertxt+'('+str(code)+')和 '+ertxt2+'('+str(code2)+')，資訊獲取失敗！'
            elif lang==3:
                messg=''+ertxt+'('+str(code)+') と '+ertxt2+'('+str(code2)+') により、情報取得に失敗しました！'
            elif lang==4:
                messg='Aufgrund von '+ertxt+'('+str(code)+') und '+ertxt2+'('+str(code2)+') konnten keine Informationen abgerufen werden!'
            elif lang==5:
                messg='En raison de '+ertxt+'('+str(code)+') et '+ertxt2+'('+str(code2)+'), impossible d’obtenir des informations !'
            elif lang==6:
                messg='เนื่องจาก '+ertxt+'('+str(code)+') และ '+ertxt2+'('+str(code2)+') จึงไม่สามารถรับข้อมูลได้!'
            elif lang==7:
                messg=''+ertxt+'('+str(code)+') 및 '+ertxt2+'('+str(code2)+')로 인해 정보를 얻지 못했습니다!'
            elif lang==9:
                messg='Do '+ertxt+'('+str(code)+') và '+ertxt2+'('+str(code2)+'), không lấy được thông tin!'
            err(title=ttl,message=messg)
        except Exception:
            if lang==0:
                messg='由于 '+ertxt2+'('+str(code2)+')，只获取到以下信息：\n用户名：\t\t'+nm+'\nUID：\t\t'+uid+'\n性别：\t\t'+sx+'\n大会员状态：\t\t'+vipsit \
                        +'\n认证状态：\t\t'+offic+'\n账号状态：\t\t'+ban \
                        +'\n签名：\n'+sign+'\n等级：\t\t'+lv+'\n生日：\t\t'+birthday+'\nB站空间：\t\t'+url
            elif lang==1:
                messg='Due to '+ertxt2+'('+str(code2)+'), only succeeded in getting the following information:\nUsername:\t\t\t'+nm+'\nUID:\t\t\t'+uid+'\nGender:\t\t\t'+sx \
                        +'\nBig member status:\t\t\t'+vipsit \
                        +'\nCertification Status:\t\t\t'+offic+'\nAccount Status:\t\t\t'+ban \
                        +'\nSign:\n'+sign+'\nLevel:\t\t\t'+lv+'\nBirthday:\t\t\t'+birthday+'\nBilibili space link:\t\t\t'+url
            elif lang==2:
                messg='由於 '+ertxt2+'('+str(code2)+')，只獲取到以下資訊：\n用戶名：\t\t'+nm+'\nUID：\t\t'+uid+'\n性别：\t\t'+sx+'\n大會員狀態：\t\t'+vipsit \
                        +'\n認證狀態：\t\t'+offic+'\n帳號狀態：\t\t'+ban \
                        +'\n簽名：\n'+sign+'\n等級：\t\t'+lv+'\n生日：\t\t'+birthday+'\nB站空間：\t\t'+url
            elif lang==3:
                messg=''+ertxt2+'('+str(code2)+')なので、以下の情報しか得られません：\nユーザー名：\t\t'+nm+'\nUID：\t\t'+uid+'\nジェンダー：\t\t'+sx+'\nビッグメンバーのステータス：\t\t'+vipsit \
                        +'\n認証取得状況：\t\t'+offic+'\nアカウントステータス：\t\t'+ban \
                        +'\n署名：\n'+sign+'\n等級：\t\t'+lv+'\n誕生日：\t\t'+birthday+'\n空間リンク：\t\t'+url
            elif lang==4:
                messg='Aufgrund von '+ertxt2+'('+str(code2)+') konnten nur die folgenden Informationen erhalten werden:\nNutzername:\t\t'+nm+'\nUID:\t\t'+uid+'\nGeschlecht:\t\t'+sx+'\nGroßer Mitgliedsstatus:\t\t'+vipsit \
                        +'\nStatus der Zertifizierung:\t\t'+offic+'\nKontostatus:\t\t'+ban \
                        +'\nUnterschrift:\n'+sign+'\nNiveau:\t\t'+lv+'\nGeburtstag:\t\t'+birthday+'\nLink des Bilibili-Raums:\t\t'+url
            elif lang==5:
                messg='En raison de '+ertxt2+'('+str(code2)+'), n’a réussi qu’à obtenir les informations suivantes :\nNom d’utilisateur:\t\t'+nm \
                        +'\nUID:\t\t'+uid+'\nGenre:\t\t'+sx+'\nStatut de membre important:\t\t'+vipsit \
                        +'\nStatut de la certification:\t\t'+offic+'\nStatut du compte:\t\t'+ban \
                        +'\nSigne:\n'+sign+'\nNiveau:\t\t'+lv+'\nAnniversaire:\t\t'+birthday+'\nLien de l’espace Bilibili:\t\t'+url
            elif lang==6:
                messg='เนื่องจาก '+ertxt2+'('+str(code2)+') จึงประสบความสําเร็จในการรับข้อมูลต่อไปนี้เท่านั้น:\nชื่อผู้ใช้:\t\t'+nm \
                        +'\nยูไอดี:\t\t'+uid+'\nเพศ:\t\t'+sx+'\nสถานะสมาชิกขนาดใหญ่:\t\t'+vipsit \
                        +'\nสถานะการรับรอง:\t\t'+offic+'\nสถานะบัญชี:\t\t'+ban \
                        +'\nสัญลักษณ์:\n'+sign+'\nระดับ:\t\t'+lv+'\nวันเกิด:\t\t'+birthday+'\nลิงก์พื้นที่ Bilibili:\t\t'+url
            elif lang==7:
                messg=''+ertxt2+'('+str(code2)+')로 인해, 다음 정보만 얻는 데 성공했습니다.\n사용자 이름:\t\t\t'+nm \
                        +'\n사용자 ID:\t\t\t'+uid+'\n성별:\t\t\t'+sx \
                        +'\n빅 회원 상태:\t\t\t'+vipsit \
                        +'\n인증현황:\t\t\t'+offic+'\n계정 상태:\t\t\t'+ban \
                        +'\n기호:\n'+sign+'\n수준:\t\t\t'+lv+'\n생일:\t\t\t'+birthday+'\n빌리빌리 스페이스 링크:\t\t\t'+url
            elif lang==9:
                messg='Do '+ertxt2+'('+str(code2)+'), chỉ thành công trong việc nhận được thông tin sau:\nTên đăng nhập:\t\t'+nm \
                        +'\nUID:\t\t'+uid+'\nGiống:\t\t'+sx+'\nTrạng thái thành viên lớn:\t\t'+vipsit \
                        +'\nTình trạng chứng nhận:\t\t'+offic+'\nTrạng thái tài khoản:\t\t'+ban \
                        +'\nDấu:\n'+sign+'\nMức:\t\t'+lv+'\nSinh nhật:\t\t'+birthday+'\nLiên kết không gian Bilibili:\t\t'+url
            outsmall()
            edt.insert(ist,messg)
            edt.configure(state=db)
def md2(): #查询昵称是否可用
    if lang==0:
        name=ipt(title=ttl,prompt='输入一个昵称检查可用性...')
    elif lang==1:
        name=ipt(title=ttl,prompt='Input a nickname to check if it can be used...')
    elif lang==2:
        name=ipt(title=ttl,prompt='輸入一個昵稱檢查是否可用...')
    elif lang==3:
        name=ipt(title=ttl,prompt='ニックネームを入力して、使用できるかどうかを確認します...')
    elif lang==4:
        name=ipt(title=ttl,prompt='Geben Sie einen Spitznamen ein, um zu prüfen, ob er verwendet werden kann...')
    elif lang==5:
        name=ipt(title=ttl,prompt='Entrez un pseudo pour vérifier s’il peut être utilisé...')
    if name==None:
        return None
    url='https://passport.bilibili.com/web/generic/check/nickname?nickName='+name
    pg=requests.get(url,headers=headers)
    soup=pg.json()
    codes=soup["code"]
    if codes==0:
        if lang==0:
            info(title=ttl,message='昵称可用')
        elif lang==1:
            info(title=ttl,message='Nickname can be used')
        elif lang==2:
            info(title=ttl,message='昵稱可用')
        elif lang==3:
            info(title=ttl,message='ニックネームが使える')
        elif lang==4:
            info(title=ttl,message='Spitzname kann verwendet werden')
        elif lang==5:
            info(title=ttl,message='Le surnom peut être utilisé')
    else:
        msg=soup["message"]
        if lang==0:
            err(title=ttl,message='昵称不可用\n原因: '+msg+'('+str(codes)+')')
        elif lang!=0:
            msg=foreign.lang1[codes][lang-1]
            if lang==1:
                err(title=ttl,message='Nickname cannot be used\nReason: '+msg+'('+str(codes)+')')
            elif lang==2:
                err(title=ttl,message='昵稱不可用\n原因: '+msg+'('+str(codes)+')')
            elif lang==3:
                err(title=ttl,message='ニックネームは使用できません\n理由：'+msg+'('+str(codes)+')')
            elif lang==4:
                err(title=ttl,message='Spitzname kann nicht verwendet werden\nGrund: '+msg+'('+str(codes)+')')
            elif lang==5:
                err(title=ttl,message='Le surnom ne peut pas être utilisé\nRaison: '+msg+'('+str(codes)+')')
def md3(): #查询视频信息
    if lang==0:
        vid=ipt(title=ttl,prompt='输入B站视频av号或BV号或者链接（不加av或BV按av号算，链接目前只支持BV）...')
    elif lang==1:
        vid=ipt(title=ttl,prompt='Input Bilibili video AVID, BVID, or link (Without AV or BV at the beginning of the ID, it will be treated as an AVID. Link only supports BVID)...')
    if vid==None:
        return None
    lvid2=['av','BV','bv']
    if vid[:4]=='http':
        try:
            vid=vid[vid.index('BV'):][:12]
        except Exception:
            vid='ytdb'
    while vid!=None and vid[0:2] not in lvid2 and not vid.isnumeric():
        if lang==0:
            warn(title=ttl,message='请重新输入')
            vid=ipt(title=ttl,prompt='输入B站视频av号或BV号或者链接（不加av或BV按av号算，链接目前只支持BV）...')
        elif lang==1:
            warn(title=ttl,message='Please input again')
            vid=ipt(title=ttl,prompt='Input Bilibili video AVID, BVID, or link (Without AV or BV at the beginning of the ID, it will be treated as an AVID. Link only supports BVID)...->')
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
            page2=requests.get(url2,headers=headers)
            soup2=page2.json()
        elif vid[0:1] in lvid1:
            avid=vid
            url2='https://api.bilibili.com/x/web-interface/view?aid='+vid
            page2=requests.get(url2,headers=headers)
            soup2=page2.json()
        elif vid[0:2]=='BV' or vid[0:2]=='bv':
            url3='https://api.bilibili.com/x/web-interface/view?bvid='+vid
            page3=requests.get(url3,headers=headers)
            soup2=page3.json()
        code=soup2["code"]
        if code!=0:
            msge=soup2['message']
            if lang!=0:
                msge=foreign.lang1[code][lang-1]
            if msge=='啥都木有':
                if lang==0:
                    msge='视频不存在'
                elif lang==1:
                    msge='The video does not exist'
            if lang==0:
                warn(title=ttl,message='由于 '+msge+'('+str(code)+') ，信息获取失败！')
            elif lang==1:
                warn(title=ttl,message='Due to '+msge+'('+str(code)+'), failed to get information!')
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
            if lang==0:
                edt.insert(ist,'标题：\t\t'+tit
                    +'\nav号：\t\tav'+str(avid)
                    +'\nBV号：\t\t'+vid
                    +'\n简介：\n'+evaluate 
                    +'\n播放量：\t\t'+str(stat2["view"])
                    +'\n弹幕数量：\t\t'+str(stat2["danmaku"]) 
                    +'\n评论数量：\t\t'+str(stat2["reply"])
                    +'\n点赞数量：\t\t'+str(stat2["like"]) 
                    +'\n收藏数量：\t\t'+str(stat2["favorite"])
                    +'\n投币数量：\t\t'+str(stat2["coin"])
                    +'\n视频总时长：\t\t'+dura 
                    +'\n发布时间：\t\t'+pubd
                    +'\nUP主昵称：\t\t'+data2['owner']["name"]
                    +'\nUP主UID：\t\t'+str(data2['owner']["mid"]) 
                    +'\n视频链接：\t\thttps://www.bilibili.com/video/av'+str(avid)
                    +'\nUP主空间：\t\thttps://space.bilibili.com/'+str(data2['owner']["mid"]))
            elif lang==1:
                edt.insert(ist,'Title:\t\t\t'+tit
                    +'\nAVID:\t\t\tav'+str(avid)
                    +'\nBVTD:\t\t\t'+vid
                    +'\nIntroduction:\n'+evaluate 
                    +'\nPlay quantity:\t\t\t'+str(stat2["view"])
                    +'\nDanmaku quantity:\t\t\t'+str(stat2["danmaku"]) 
                    +'\nComment quantity:\t\t\t'+str(stat2["reply"])
                    +'\nLike quantity:\t\t\t'+str(stat2["like"]) 
                    +'\nFavorite quantity:\t\t\t'+str(stat2["favorite"])
                    +'\nCoin quantity:\t\t\t'+str(stat2["coin"])
                    +'\nVideo duration:\t\t\t'+dura 
                    +'\nRelease time:\t\t\t'+pubd
                    +'\nUP master\'s nickname:\t\t\t'+data2['owner']["name"]
                    +'\nUP master\'s UID:\t\t\t'+str(data2['owner']["mid"]) 
                    +'\nVideo link:\t\t\thttps://www.bilibili.com/video/av'+str(avid)
                    +'\nUP master\'s space:\t\t\thttps://space.bilibili.com/'+str(data2['owner']["mid"]))
            edt.configure(state=db)
def md4(): #查询专栏信息
    iptl=[
        '输入B站专栏cv号（不加cv）...',
        'Input Bilibili column CVID (Do not add "cv" at the beginning)...'
    ]
    cid=ipti(title=ttl,prompt=iptl[lang])
    if cid==None:
        return None
    url2=f'https://api.bilibili.com/x/article/viewinfo?id={cid}'
    page2=requests.get(url2,headers=headers)
    soup2=page2.json()
    code=soup2["code"]
    if code!=0:
        msge=soup2['message']
        warnl=[
            f'由于 {msge}({code}) ，信息获取失败！',
            f'Due to {msge}({code}), failed to get information!'
        ]
        warn(title=ttl,message=warnl[lang])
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
        if lang==0:
            edt.insert(ist,'标题：\t\t'+tit
                +'\nCV号：\t\tcv'+str(cid)
                +'\n阅读量：\t\t'+str(view)
                +'\n评论数量：\t\t'+str(reply) \
                +'\n点赞数量：\t\t'+str(like)
                +'\n投币数量：\t\t'+str(coin)
                +'\n收藏数量：\t\t'+str(favo)
                +'\nUP主昵称：\t\t'+auth \
                +'\nUP主UID：\t\t'+str(authid) \
                +'\n专栏网站：\t\thttps://www.bilibili.com/read/cv'+str(cid)
                +'\nUP主空间：\t\thttps://space.bilibili.com/'+str(authid))
        elif lang==1:
            edt.insert(ist,'Title:\t\t'+tit
                +'\nCVID:\t\tcv'+str(cid)
                +'\nView quantity:\t\t'+str(view)
                +'\nComment quantity:\t\t'+str(reply) \
                +'\nLike quantity:\t\t'+str(like)
                +'\nCoin quantity:\t\t'+str(coin)
                +'\nFavorite quantity:\t\t'+str(favo)
                +'\nUP master\'s nickname:\t\t'+auth \
                +'\nUP master\'s UID:\t\t'+str(authid) \
                +'\nColumn link:\t\thttps://www.bilibili.com/read/cv'+str(cid)
                +'\nUP master\'s space:\t\thttps://space.bilibili.com/'+str(authid))
        edt.config(state=db)
def md05(): #查询影视信息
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
            page3=requests.get(url3,headers=headers)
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
            page2=requests.get(url2,headers=headers)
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
                outpt()
                edt.insert(ist,'标题：\t\t'+tit
                        +'\nss号或对应集ep号：\t\t'+str(bid)
                        +'\nmd号：\t\t'+str(mid)
                        +'\n简介：\n'+eva
                        +'\n评分：\t\t'+str(sc) 
                        +'\n风格：\t\t'+style
                        +'\n配音演员列表：\t\t'+actors
                        +'\n地区：\t\t'+region 
                        +'\n总集数：\t\t'+str(tot)
                        +'\n播放量：\t\t'+str(view)
                        +'\n弹幕数量：\t\t'+str(dmk)
                        +'\n追番人数：\t\t'+str(fav)
                        +'\n投币数量：\t\t' 
                        +str(coin))
                edt.config(state=db)
def md6(): #AV号转BV号
    if not avbv_tr:
        warn(title=ttl,message='avbv互转插件缺失')
        return None
    info(title=ttl,message='此功能摘自github的12345-mcpython，若有侵权请联系删除。')
    vid=ipti(title=ttl,prompt='输入B站视频AV号(不加av)->')
    if vid==None:
        return None
    try:
        bvid=av2bv(vid)
    except Exception:
        warn(title=ttl,message='AV号非法!')
    else:
        outsmall()
        edt.insert(ist,'BV号：'+str(bvid))
        edt.config(state=db)
def md7(): #BV号转AV号
    if not avbv_tr:
        warn(title=ttl,message='avbv互转插件缺失')
        return None
    info(title=ttl,message='此功能摘自github的12345-mcpython，若有侵权请联系删除。')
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
            avid=bv2av(vid)
        except Exception:
            warn(title=ttl,message='BV号非法!')
        else:
            outsmall()
            edt.insert(ist,'av号：'+str(avid))
            edt.config(state=db)
def md8(): #获取APP首页壁纸
    url='http://app.bilibili.com/x/v2/splash/brand/list?appkey=1d8b6e7d45233436&ts=0&sign=78a89e153cd6231a4a4d55013aa063ce'
    page=requests.get(url,headers=headers)
    soup=page.json()
    ls=soup['data']['list']
    outpt()
    for i in ls:
        ids=str(i['id'])
        thumb=i['thumb']
        thumb_name=i['thumb_name']
        edt.insert(ist,ids+', '+thumb+', '+thumb_name+'\n')
    edt.configure(state=db)
def md9(): #查询视频评论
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
        page2=requests.get(url2,headers=headers)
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
                edt.insert(ist,'评论者UID：'+str(uid)
                           +'\n评论者昵称：'+uname
                           +'\n评论者性别：'+sex
                           +'\n评论者用户签名：\n'+sign
                           +'\n评论内容：\n'+msg
                           +'\n回复内容：')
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
                        edt.insert(ist,'回复者'+str(k)
                                   +'：(\n回复者UID：'+str(uid)
                                   +'\n回复者昵称：'+uname
                                   +'\n回复者性别：'+sex
                                   +'\n回复者用户签名：\n'+sign
                                   +'\n回复内容：\n'+msg
                                   +'\n回复发布时间：'+tme+')\n')
                    edt.insert(ist,']\n')
                else:
                    edt.insert(ist,'暂无回复\n')
                tme=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(i['ctime']))
                edt.insert(ist,'主评论发布时间：'+tme)
                edt.insert(ist,'\n————————————————————\n')
            edt.configure(state=db)
def md10(): #查询其他评论
    scwd=tkinter.Tk()
    scwd.geometry('700x150')
    scwd.title(ttl)
    scwd.iconbitmap('icon.ico')
    blist=[
        ('专栏评论','音频评论','动态评论','相簿评论'),
        ('Column comments','Audio comments','Dynamic comments','Album comments'),
        ('專欄評論','音訊評論','動態評論','相簿評論')
    ]
    def col():
        vid=ipti(title=ttl,prompt='输入B站专栏cv号（不加cv）->')
        if vid==None:
            return None
        else:
            if vid==None:
                return None
            sor=ipti(title=ttl,prompt='输入评论排序方式：\n0/3：按热度（默认）\n1：按热度+时间\n2：按时间')
            if sor==None:
                sor=0
            pn=ipti(title=ttl,prompt='输入评论页码数，每页固定15个评论(默认第一页)->')
            if pn==None:
                pn=1
            url2=f'https://api.bilibili.com/x/v2/reply/main?type=12&ps=15&next={pn}&mode={sor}&oid={vid}'
            page2=requests.get(url2,headers=headers)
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
                    edt.insert(ist,'评论者UID：'+str(uid)
                            +'\n评论者昵称：'+uname
                            +'\n评论者性别：'+sex
                            +'\n评论者用户签名：\n'+sign
                            +'\n评论内容：\n'+msg
                            +'\n回复内容：')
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
                            edt.insert(ist,'回复者'+str(k)
                                    +'：(\n回复者UID：'+str(uid)
                                    +'\n回复者昵称：'+uname
                                    +'\n回复者性别：'+sex
                                    +'\n回复者用户签名：\n'+sign
                                    +'\n回复内容：\n'+msg
                                    +'\n回复发布时间：'+tme+')\n')
                        edt.insert(ist,']\n')
                    else:
                        edt.insert(ist,'暂无回复\n')
                    tme=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(i['ctime']))
                    edt.insert(ist,'主评论发布时间：'+tme)
                    edt.insert(ist,'\n————————————————————\n')
                edt.configure(state=db)
        scwd.mainloop()
    def aud():
        vid=ipti(title=ttl,prompt='输入B站音频au号（不加au）->')
        if vid==None:
            return None
        else:
            if vid==None:
                return None
            sor=ipti(title=ttl,prompt='输入评论排序方式：\n0/3：按热度（默认）\n1：按热度+时间\n2：按时间')
            if sor==None:
                sor=0
            pn=ipti(title=ttl,prompt='输入评论页码数，每页固定15个评论(默认第一页)->')
            if pn==None:
                pn=1
            url2=f'https://api.bilibili.com/x/v2/reply/main?type=14&ps=15&next={pn}&mode={sor}&oid={vid}'
            page2=requests.get(url2,headers=headers)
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
                    edt.insert(ist,'评论者UID：'+str(uid)
                            +'\n评论者昵称：'+uname
                            +'\n评论者性别：'+sex
                            +'\n评论者用户签名：\n'+sign
                            +'\n评论内容：\n'+msg
                            +'\n回复内容：')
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
                            edt.insert(ist,'回复者'+str(k)
                                    +'：(\n回复者UID：'+str(uid)
                                    +'\n回复者昵称：'+uname
                                    +'\n回复者性别：'+sex
                                    +'\n回复者用户签名：\n'+sign
                                    +'\n回复内容：\n'+msg
                                    +'\n回复发布时间：'+tme+')\n')
                        edt.insert(ist,']\n')
                    else:
                        edt.insert(ist,'暂无回复\n')
                    tme=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(i['ctime']))
                    edt.insert(ist,'主评论发布时间：'+tme)
                    edt.insert(ist,'\n————————————————————\n')
                edt.configure(state=db)
    def dyn():
        vid=ipti(title=ttl,prompt='输入B站文字动态代码->')
        if vid==None:
            return None
        else:
            if vid==None:
                return None
            sor=ipti(title=ttl,prompt='输入评论排序方式：\n0/3：按热度（默认）\n1：按热度+时间\n2：按时间')
            if sor==None:
                sor=0
            pn=ipti(title=ttl,prompt='输入评论页码数，每页固定15个评论(默认第一页)->')
            if pn==None:
                pn=1
            url2=f'https://api.bilibili.com/x/v2/reply/main?type=17&ps=15&next={pn}&mode={sor}&oid={vid}'
            page2=requests.get(url2,headers=headers)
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
                    edt.insert(ist,'评论者UID：'+str(uid)
                            +'\n评论者昵称：'+uname
                            +'\n评论者性别：'+sex
                            +'\n评论者用户签名：\n'+sign
                            +'\n评论内容：\n'+msg
                            +'\n回复内容：')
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
                            edt.insert(ist,'回复者'+str(k)
                                    +'：(\n回复者UID：'+str(uid)
                                    +'\n回复者昵称：'+uname
                                    +'\n回复者性别：'+sex
                                    +'\n回复者用户签名：\n'+sign
                                    +'\n回复内容：\n'+msg
                                    +'\n回复发布时间：'+tme+')\n')
                        edt.insert(ist,']\n')
                    else:
                        edt.insert(ist,'暂无回复\n')
                    tme=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(i['ctime']))
                    edt.insert(ist,'主评论发布时间：'+tme)
                    edt.insert(ist,'\n————————————————————\n')
                edt.configure(state=db)
    def alb():
        vid=ipti(title=ttl,prompt='输入B站相簿（图片动态）代码->')
        if vid==None:
            return None
        else:
            if vid==None:
                return None
            sor=ipti(title=ttl,prompt='输入评论排序方式：\n0/3：按热度（默认）\n1：按热度+时间\n2：按时间')
            if sor==None:
                sor=0
            pn=ipti(title=ttl,prompt='输入评论页码数，每页固定15个评论(默认第一页)->')
            if pn==None:
                pn=1
            url2=f'https://api.bilibili.com/x/v2/reply/main?type=11&ps=15&next={pn}&mode={sor}&oid={vid}'
            page2=requests.get(url2,headers=headers)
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
                    edt.insert(ist,'评论者UID：'+str(uid)
                            +'\n评论者昵称：'+uname
                            +'\n评论者性别：'+sex
                            +'\n评论者用户签名：\n'+sign
                            +'\n评论内容：\n'+msg
                            +'\n回复内容：')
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
                            edt.insert(ist,'回复者'+str(k)
                                    +'：(\n回复者UID：'+str(uid)
                                    +'\n回复者昵称：'+uname
                                    +'\n回复者性别：'+sex
                                    +'\n回复者用户签名：\n'+sign
                                    +'\n回复内容：\n'+msg
                                    +'\n回复发布时间：'+tme+')\n')
                        edt.insert(ist,']\n')
                    else:
                        edt.insert(ist,'暂无回复\n')
                    tme=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(i['ctime']))
                    edt.insert(ist,'主评论发布时间：'+tme)
                    edt.insert(ist,'\n————————————————————\n')
                edt.configure(state=db)
    bco=btn(scwd,text=blist[lang][0],command=col)
    bau=btn(scwd,text=blist[lang][1],command=aud)
    bdy=btn(scwd,text=blist[lang][2],command=dyn)
    bal=btn(scwd,text=blist[lang][3],command=alb)
    bl=[bco,bau,bdy,bal]
    for i in bl:
        i.pack()
def md11(): #搜索视频
    page=requests.get('https://api.bilibili.com/x/web-interface/search/type?search_type=video&keyword=114514',headers=headers)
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
        page2=requests.get(url2,headers=headers)
        soup2=page2.json()
        try:
            resl=soup2['data']['result']
        except Exception:
            warn(title=ttl,message='无结果')
        else:
            outpt()
            for i in resl:
                uname=i['author']
                uid=i['mid']
                titl=i['title'].replace('&quot;','"')
                titl=titl.replace('<em class="keyword">','[[[').replace('</em>',']]]')
                avid=i['aid']
                bvid=i['bvid']
                urls='https://www.bilibili.com/video/'+bvid
                dura=i['duration']
                tpn=i['typename']
                tpid=i['typeid']
                play=i['play']
                like=i['like']
                favo=i['favorites']
                pubdate=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(i['pubdate']))
                desc=i['description']
                tag=i['tag']
                edt.insert(ist,f'视频标题：\t\t{titl}'
                           +f'\n视频AV号：\t\tav{avid}'
                           +f'\n视频BV号：\t\t{bvid}'
                           +f'\n视频标签：\t\t{tag}'
                           +f'\n视频总时长：\t\t{dura}'
                           +f'\n视频发布时间：\t\t{pubdate}'
                           +f'\n视频分区；id：\t\t{tpn}；{tpid}'
                           +f'\n视频简介：\n{desc}'
                           +f'\n播放量：\t\t{play}'
                           +f'\n点赞量：\t\t{like}'
                           +f'\n收藏量：\t\t{favo}'
                           +f'\n视频链接：\t\t{urls}'
                           +f'\nUP主昵称；UID：\t\t{uname}；{uid}')
                edt.insert(ist,'\n————————————————————————————————————————————————\n')
            edt.configure(state=db)
def md12(): #搜索其他
    scwd=tkinter.Tk()
    scwd.title(ttl)
    scwd.iconbitmap('icon.ico')
    blist=[
        ('搜索专栏','搜索音频','搜索番剧','搜索影视','搜索直播间及主播','搜索话题','搜索用户','搜索相簿'),
        ('Search Columns','Search Audio','Search Bangumi','Search Movies','Search live streaming rooms and anchors','Search Subjects(Tags)','Search accounts','Search Albums'),
        ('專欄評論','音訊評論','動態評論','相簿評論')
    ]
    info(title=ttl,message='正在开发，敬请期待')
def md13(): #获取单视频推荐列表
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
        page2=requests.get(url2,headers=headers)
        soup2=page2.json()
    elif vid[0:1] in lvid1:
        avid=vid
        url2='https://api.bilibili.com/x/web-interface/archive/related?aid='+vid
        page2=requests.get(url2,headers=headers)
        soup2=page2.json()
    elif vid[0:2]=='BV' or vid[0:2]=='bv':
        url3='https://api.bilibili.com/x/web-interface/archive/related?bvid='+vid
        page3=requests.get(url3,headers=headers)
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
                avid=i['aid']
                bvid=i['bvid']
                tpn=i['tname']
                tpid=i['tid']
                intr=i['desc']
                titl=i['title']
                uname=i['owner']['name']
                uid=i['owner']['mid']
                stat=i['stat']
                play=stat['view']
                danm=stat['danmaku']
                rpl=stat['reply']
                favo=stat['favorite']
                coin=stat['coin']
                shar=stat['share']
                try:
                    location=i['dimension']['pub_location']
                except Exception:
                    location='无'
                dura='%02d:%02d'%divmod(i['duration'],60)
                like=stat['like']
                url4=i['short_link_v2']
                edt.insert(ist,f'视频标题：\t\t{titl}'
                            +f'\n视频AV号：\t\tav{avid}'
                            +f'\n视频BV号：\t\t{bvid}'
                            +f'\n视频简介：\n{intr}'
                            +f'\n视频时长：\t\t{dura}'
                            +f'\n视频分区；id：\t\t{tpn}；{tpid}'
                            +f'\n视频发布地区：\t\t{location}'
                            +f'\n播放量：\t\t{play}'
                            +f'\n点赞量：\t\t{like}'
                            +f'\n收藏量：\t\t{favo}'
                            +f'\n弹幕量：\t\t{danm}'
                            +f'\n评论量：\t\t{rpl}'
                            +f'\n投币量：\t\t{coin}'
                            +f'\n分享量：\t\t{shar}'
                            +f'\n视频短链接：\t\t{url4}'
                            +f'\nUP主昵称；UID：\t\t{uname}；{uid}')
                edt.insert(ist,'\n————————————————————————————————————————————————\n')
            edt.configure(state=db)
def md14(): #查询音频信息
    sid=ipti(title=ttl,prompt='输入B站音频AUID（不加au）')
    if sid==None:
        return None
    sid=str(sid)
    url='https://www.bilibili.com/audio/music-service-c/web/song/info?sid='+sid
    page=requests.get(url,headers=headers)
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
        edt.insert(ist,'音频标题：\t\t'+titl
             +'\n音频简介：\n'+intr
             +'\n关联视频AV号：\t\t'+avid
             +'\n关联视频BV号：\t\t'+bvid
             +'\nUP主昵称：\t\t'+uname
             +'\nUP主UID：\t\t'+str(uid)
             +'\n音频链接：\t\t'+url2)
        edt.config(state=db)
def md15(): #查询直播间信息（直播间ID）
    rid=ipti(title=ttl,prompt='输入直播间ID->')
    if rid==None:
        return None
    rid=str(rid)
    url='https://api.live.bilibili.com/room/v1/Room/get_info?room_id='+rid
    page=requests.get(url,headers=headers)
    soup=page.json()
    code=soup['code']
    if code!=0:
        mesg=soup['message']
        warn(title=ttl,message='发生错误：'+mesg+'('+str(code)+')')
    else:
        data=soup['data']
        uid=data['uid']
        rid=data['room_id']
        if data['short_id']==0:
            shortid='无短号'
        else:
            shortid=data['short_id']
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
        edt.insert(ist,f'直播间标题：\t\t{titl}'
             +f'\n直播间简介：\n{desc}'
             +f'\n开播时间：\t\t{livt}'
             +f'\n分区；代码：\t\t{area}；{arid}'
             +f'\n父分区；代码：\t\t{prea}；{prid}'
             +f'\n播主UID：\t\t{uid}'
             +f'\n直播间号：\t\t{rid}'
             +f'\n直播间短号：\t\t{shortid}')
        edt.config(state=db)
def md16(): #查询用户对应直播间信息
    uid=ipti(title=ttl,prompt='输入播主UID->')
    if uid==None:
        return None
    uid=str(uid)
    url='https://api.live.bilibili.com/live_user/v1/Master/info?uid='+uid
    soup=requests.get(url,headers=headers).json()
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
        edt.insert(ist,f'播主昵称：\t\t{uname}'
             +f'\n播主UID：\t\t{uid}'
             +f'\n播主直播等级：\t\t{lv}'
             +f'\n粉丝数：\t\t{fans}'
             +f'\n粉丝勋章名称：\t\t{medalname}'
             +f'\n直播间公告：\n{content}'
             +f'\n公告发布时间：\t\t{ctime}'
             +f'\n直播间号：\t\t{rid}')
        edt.config(state=db)
def md17(): #获取最新视频排行榜
    info(title=ttl,message='正在开发，敬请期待')
def md18(): #获取入站必刷视频
    url='https://api.bilibili.com/x/web-interface/popular/precious?'
    page=requests.get(url,headers=headers)
    soup=page.json()
    code=soup['code']
    if code!=0:
        if lang==0:
            warn(title=ttl,message='出现错误：'+soup['message']+'('+str(code)+')')
        elif lang==1:
            warn(title=ttl,message='An error occurred: '+foreign.lang1[code]+'('+str(code)+')')
    else:
        data=soup['data']
        outpt()
        video_amount=data['explain'][11:-6]
        if lang==0:
            edt.insert(ist,data['title']+'——'+data['explain']+'\n——————————————————————————————————————————————————\n')
        else:
            edt.insert(ist,foreign.lang1['入站必刷'][lang-1]%video_amount+'\n——————————————————————————————————————————————————\n')
        lst=data['list']
        for i in lst:
            avid=str(i['aid'])
            bvid=i['bvid']
            fp=str(i['videos'])
            tpn=i['tname']
            tpid=str(i['tid'])
            titl=i['title']
            pbd=i['pubdate']
            if lang==0:
                pbdate=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(pbd))
            elif lang==1:
                pbdate=time.strftime('%m-%d-%Y %H:%M:%S',time.localtime(pbd))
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
                if lang==0:
                    location='无信息'
                elif lang==1:
                    location='No Information'
            surl=i['short_link_v2']
            reas=i['achievement']
            if lang==0:
                edt.insert(ist,'视频标题：\t\t'+titl
                        +'\n视频AV号：\t\tav'+avid
                        +'\n视频BV号：\t\t'+bvid
                        +'\n视频简介：\n'+desc
                        +'\n视频总时长：\t\t'+dura 
                        +'\n视频分区；id：\t\t'+tpn+'；'+tpid
                        +'\n发布日期：\t\t'+pbdate
                        +'\n视频分P总数：\t\t'+fp
                        +'\n受推荐理由：\t\t'+reas
                        +'\n播放量：\t\t'+view
                        +'\n点赞量：\t\t'+like
                        +'\n收藏量：\t\t'+favo
                        +'\n弹幕量：\t\t'+danm 
                        +'\n评论量：\t\t'+rpl
                        +'\n投币量：\t\t'+coin
                        +'\n分享量：\t\t'+shar
                        +'\n视频发布地区：\t\t'+location
                        +'\n视频短链接：\t\t'+surl 
                        +'\nUP主昵称；UID：\t\t'+uname+'；'+uid)
            elif lang==1:
                edt.insert(ist,'Title:\t\t'+titl
                        +'\nAVID:\t\tav'+avid
                        +'\nBVID:\t\t'+bvid
                        +'\nIntroduction:\n'+desc
                        +'\nTotal time:\t\t'+dura 
                        +'\nPartition; id: \t\t'+tpn+'; '+tpid
                        +'\nAnnounce date:\t\t'+pbdate
                        +'\nVideo quantity:\t\t'+fp
                        +'\nReason to be recommended:\t\t'+reas
                        +'\nPlay quantity:\t\t'+view
                        +'\nLike quantity:\t\t'+like
                        +'\nFavorite quantity:\t\t'+favo
                        +'\nDanmaku quantity:\t\t'+danm 
                        +'\nComment quantity:\t\t'+rpl
                        +'\nCoin quantity:\t\t'+coin
                        +'\nShare quantity:\t\t'+shar
                        +'\nAnnounce location:\t\t'+location
                        +'\nShort link of video:\t\t'+surl 
                        +'\nUP master\'s nickname; UID:\t\t'+uname+'; '+uid)
            edt.insert(ist,'\n——————————————————————————————————————————————————\n')
        edt.configure(state=db)
def md19(): #查看用户粉丝实时变动数据
    if lang==0:
        uid=ipti(title=ttl,prompt='输入B站UID...')
    elif lang==1:
        uid=ipti(title=ttl,prompt='Input Bilibili UID...')
    url='https://api.bilibili.com/x/relation/stat?vmid='+str(uid)
    url3='https://api.vc.bilibili.com/account/v1/user/cards?uids='+str(uid)
    soup3=requests.get(url3,headers=headers).json()
    code3=soup3['code']
    if code3!=0:
        if lang==0:
            nm='[获取失败：'+str(code3)+'--'+soup3['message']+']'
        elif lang==1:
            nm='[Request failed: '+str(code3)+'--'+foreign.lang1[code3]+']'
    else:
        nm=soup3['data'][0]['name']
    time.sleep(0.1)
    tsl=0
    while tsl<1:
        if lang==0:
            tsl=ipti(title=ttl,prompt='输入请求间隔时间（秒）...')
            if tsl<1:
                warn(title=ttl,message='警告：时间太短！时间要求不小于1秒！')
        elif lang==1:
            tsl=ipti(title=ttl,prompt='Input request interval time [second(s)]...')
            if tsl<1:
                warn(title=ttl,message='Warning: Interval time is too short! No less than 1 second!')
    outlabel()
    def getuserfansrealtime():
        labl=tkinter.Label(otyp)
        labl.pack()
        while True:
            if lang==0:
                text=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(time.time()))+'，UID:'+str(uid)+'，昵称：'+nm
            elif lang==1:
                text=time.strftime('%m-%d-%Y %H:%M:%S',time.localtime(time.time()))+'，UID:'+str(uid)+', Nickname: '+nm
            try:
                soup=requests.get(url,headers=headers).json()
            except Exception:
                if lang==0:
                    text+='  页面未回应'
                elif lang==1:
                    text+='  Site did not response'
            else:
                code=soup['code']
                if code!=0:
                    msger=soup['message']
                    if lang==0:
                        text+='  发生错误：'+msger+'('+str(code)+')'
                    elif lang==1:
                        msger=foreign.lang1[code]
                        text+='  An error occurred: '+msger+'('+str(code)+')'
                else:
                    fans=soup['data']['follower']
                    if lang==0:
                        text+='，UID:'+str(uid)+'  粉丝数量：'+str(fans)
                    elif lang==1:
                        text+=', UID:'+str(uid)+'  Fan quantity: '+str(fans)
            finally:
                try:
                    labl.config(text=text,font=(foreign.fonts[lang][fnt],11))
                    otyp.update()
                    time.sleep(tsl)
                except Exception:
                    pass
    t=threading.Thread(target=getuserfansrealtime)
    t.start()
    otyp.mainloop()
def mdlu(): #登录用户信息
    url='https://api.bilibili.com/x/space/myinfo?'
    page=requests.get(url,headers=headers)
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
        if lang!=0:
            sex=foreign.lang1[sex][lang-1]
        ban=data['silence']
        sign=data['sign']
        lv=str(data['level'])
        if lang==0 or lang==2:
            if ban==0:
                ban='正常'
            elif ban==1:
                ban='被封禁'
        elif lang==1:
            if ban==0:
                ban='Normal'
            elif ban==1:
                ban='Banned'
        elif lang==3:
            if ban==0:
                ban='正常'
            elif ban==1:
                ban='禁止'
        elif lang==4:
            if ban==0:
                ban='Normal'
            elif ban==1:
                ban='Verboten'
        elif lang==5:
            if ban==0:
                ban='Normal'
            elif ban==1:
                ban='Interdit'
        elif lang==6:
            if ban==0:
                ban='ปกติ'
            elif ban==1:
                ban='ห้าม'
        elif lang==7:
            if ban==0:
                ban='보통'
            elif ban==1:
                ban='금지'
        elif lang==8:
            if ban==0:
                ban='Нормальный'
            elif ban==1:
                ban='Запрещены'
        elif lang==9:
            if ban==0:
                ban='Bình thường'
            elif ban==1:
                ban='Bị cấm'
        vipsit=data['vip']['label']['text']
        if vipsit=='':
            if lang==0:
                vipsit='未开通大会员或已过期'
            elif lang==1:
                vipsit='Big member is not opened or out of date'
            elif lang==2:
                vipsit='未開通大會員或已過期'
            elif lang==3:
                vipsit='ビッグメンバーが開いていないか、古くなっています'
            elif lang==4:
                vipsit='Großes Mitglied ist nicht geöffnet oder veraltet'
            elif lang==5:
                vipsit='Le grand membre n’est pas ouvert ou n’est pas à jour'
            elif lang==6:
                vipsit='สมาชิกรายใหญ่ไม่ได้เปิดหรือล้าสมัย'
            elif lang==7:
                vipsit='큰 멤버가 열려 있지 않거나 오래되었습니다.'
            elif lang==8:
                vipsit='Большой элемент не открыт или устарел'
            elif lang==9:
                vipsit='Thành viên lớn không được mở hoặc lỗi thời'
        elif lang!=0:
            vipsit=foreign.lang1[vipsit][lang-1]
        offic=data['official']['role']
        offict=data['official']['title']
        if offic==0:
            offic='未认证'
        elif 1<=offic<=2 or 7<=offic<=9:
            offic='个人认证：'
        elif 3<=offic<=6:
            offic='机构认证：'
        if lang!=0:
            offic=foreign.lang1[offic][lang-1]
        offic+=offict
        coin=str(data['coins'])
        birth=data['birthday']
        if birth<0:
            if lang==0:
                birthday='无生日数据'
            elif lang==1:
                birthday='No birthday data'
            elif lang==2:
                birthday='無生日數據'
            elif lang==3:
                birthday='誕生日データなし'
            elif lang==4:
                birthday='Keine Geburtstagsdaten'
            elif lang==5:
                birthday='Pas de données sur la date de naissance'
            elif lang==6:
                birthday='ไม่มีข้อมูลวันเกิด'
            elif lang==7:
                birthday='생일 데이터 없음'
            elif lang==8:
                birthday='Нет данных о дате рождения'
            elif lang==9:
                birthday='Không có dữ liệu ngày sinh'
        else:
            if lang==0 or lang==2 or lang==3 or lang==7:
                birthday=time.strftime('%Y-%m-%d',time.localtime(birth))
            elif lang==1 or lang==9:
                birthday=time.strftime('%m-%d-%Y',time.localtime(birth))
            elif lang==4 or lang==5 or lang==6 or lang==8:
                birthday=time.strftime('%d-%m-%Y',time.localtime(birth))
        pend=data['pendant']
        pendid=pend['pid']
        if pendid==0:
            if lang==0:
                pendn='无'
            elif lang==1:
                pendn='Nothing'
            elif lang==2:
                pendn='無'
            elif lang==3:
                pendn='何もない'
            elif lang==4:
                pendn='Nichts'
            elif lang==5:
                pendn='Rien'
            elif lang==6:
                pendn='ไม่มีอะไร'
            elif lang==7:
                pendn='무'
            elif lang==8:
                pendn='Ничто'
            elif lang==9:
                pendn='Sự không có'
        else:
            pendn=pend['name']
        np=data['nameplate']
        npid=np['nid']
        if npid==0:
            if lang==0:
                npn='无'
            elif lang==1:
                npn='Nothing'
            elif lang==2:
                npn='無'
            elif lang==3:
                npn='何もない'
            elif lang==4:
                npn='Nichts'
            elif lang==5:
                npn='Rien'
            elif lang==6:
                npn='ไม่มีอะไร'
            elif lang==7:
                npn='무'
            elif lang==8:
                npn='Ничто'
            elif lang==9:
                npn='Sự không có'
        else:
            if lang==0:
                npn=np['name']+'——'+np['level']+'：'+np['condition']
            else:
                npl=foreign.lang1[np['level']][lang-1]
                npn=np['name']+'——'+npl+': '+np['condition']
        url2='https://api.bilibili.com/x/relation/stat?vmid='+uid
        soup2=requests.get(url2,headers=headers).json()
        fans=str(soup2['data']['follower'])
        follow=str(soup2['data']['following'])
        url3='https://member.bilibili.com/x2/creative/h5/calendar/event?ts=0'
        soup3=requests.get(url3,headers=headers).json()
        data3=soup3['data']
        code3=soup3['code']
        err3=0
        if code3!=0 or data3['pfs']==None:
            err3=1
            if lang==0:
                jointime='查询失败'+str(code3)
            elif lang==1:
                jointime='Fail to inquire'+str(code3)
            elif lang==2:
                jointime='查詢失敗'+str(code3)
            elif lang==3:
                jointime='問い合わせに失敗する'+str(code3)
            elif lang==4:
                jointime='Versäumnis, sich zu erkundigen'+str(code3)
            elif lang==5:
                jointime='Ne pas se renseigner'+str(code3)
            elif lang==6:
                jointime='ไม่สามารถสอบถามได้'+str(code3)
            elif lang==7:
                jointime='문의하지 않음'+str(code3)
            elif lang==8:
                jointime='Не удалось узнать'+str(code3)
            elif lang==9:
                jointime='Không hỏi'+str(code3)
        if err3!=1:
            jt=data3['pfs']['profile']['jointime']
            if lang==0 or lang==2 or lang==3 or lang==7:
                jointime=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(jt))
            elif lang==1 or lang==9:
                jointime=time.strftime('%m-%d-%Y %H:%M:%S',time.localtime(jt))
            elif lang==4 or lang==5 or lang==6 or lang==8:
                jointime=time.strftime('%d-%m-%Y %H:%M:%S',time.localtime(jt))
        url4='https://api.bilibili.com/x/web-interface/nav?'
        soup4=requests.get(url4,headers=headers).json()
        data4=soup4['data']
        if lang==0 or lang==2 or lang==3 or lang==7:
            viptime=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(data4['vipDueDate']//1000))
        elif lang==1 or lang==9:
            viptime=time.strftime('%m-%d-%Y %H:%M:%S',time.localtime(data4['vipDueDate']//1000))
        elif lang==4 or lang==5 or lang==6 or lang==8:
            viptime=time.strftime('%d-%m-%Y %H:%M:%S',time.localtime(data4['vipDueDate']//1000))
        issm=bool(data4['is_senior_member'])
        moral=str(data4['moral'])
        em=bool(data4['email_verified'])
        mble=bool(data4['mobile_verified'])
        isjr=data4['is_jury']
        if lang==0:
            if issm:
                seniormember='是'
            else:
                seniormember='否'
            if isjr:
                jury='是'
            else:
                jury='否'
            if mble:
                mobile='已验证'
            else:
                mobile='未验证'
            if em:
                email='已验证'
            else:
                email='未验证'
        elif lang==1:
            if issm:
                seniormember='Yes'
            else:
                seniormember='No'
            if isjr:
                jury='Yes'
            else:
                jury='No'
            if mble:
                mobile='Certificated'
            else:
                mobile='Uncertificated'
            if em:
                email='Certificated'
            else:
                email='Uncertificated'
        elif lang==2:
            if issm:
                seniormember='是'
            else:
                seniormember='否'
            if isjr:
                jury='是'
            else:
                jury='否'
            if mble:
                mobile='已驗證'
            else:
                mobile='未驗證'
            if em:
                email='已驗證'
            else:
                email='未驗證'
        elif lang==3:
            if issm:
                seniormember='はい'
            else:
                seniormember='いいえ'
            if isjr:
                jury='はい'
            else:
                jury='いいえ'
            if mble:
                mobile='認定済み'
            else:
                mobile='未認証'
            if em:
                email='認定済み'
            else:
                email='未認証'
        elif lang==4:
            if issm:
                seniormember='Ja'
            else:
                seniormember='Nein'
            if isjr:
                jury='Ja'
            else:
                jury='Nein'
            if mble:
                mobile='Zertifiziert'
            else:
                mobile='Unzertifiziert'
            if em:
                email='Zertifiziert'
            else:
                email='Unzertifiziert'
        elif lang==5:
            if issm:
                seniormember='Oui'
            else:
                seniormember='Non'
            if isjr:
                jury='Oui'
            else:
                jury='Non'
            if mble:
                mobile='Certifié'
            else:
                mobile='Sans certificat'
            if em:
                email='Certifié'
            else:
                email='Sans certificat'
        elif lang==6:
            if issm:
                seniormember='ใช่'
            else:
                seniormember='ไม่ใช่'
            if isjr:
                jury='ใช่'
            else:
                jury='ไม่ใช่'
            if mble:
                mobile='รับรอง'
            else:
                mobile='ไม่ได้รับการรับรอง'
            if em:
                email='รับรอง'
            else:
                email='ไม่ได้รับการรับรอง'
        elif lang==7:
            if issm:
                seniormember='예'
            else:
                seniormember='아니요'
            if isjr:
                jury='예'
            else:
                jury='아니요'
            if mble:
                mobile='인증'
            else:
                mobile='인증되지 않음'
            if em:
                email='인증'
            else:
                email='인증되지 않음'
        elif lang==8:
            if issm:
                seniormember='Да'
            else:
                seniormember='Нет'
            if isjr:
                jury='Да'
            else:
                jury='Нет'
            if mble:
                mobile='Дипломированный'
            else:
                mobile='Бездокументарных'
            if em:
                email='Дипломированный'
            else:
                email='Бездокументарных'
        elif lang==9:
            if issm:
                seniormember='Có'
            else:
                seniormember='Không'
            if isjr:
                jury='Có'
            else:
                jury='Không'
            if mble:
                mobile='Chứng nhận'
            else:
                mobile='Chưa được cấp giấy chứng nhận'
            if em:
                email='Chứng nhận'
            else:
                email='Chưa được cấp giấy chứng nhận'
        wallet=data4['wallet']
        bcoin=str(wallet['bcoin_balance'])
        coupon=str(wallet['coupon_balance'])
        exp=str(data4['level_info']['current_exp'])
        outpt()
        if lang==0:
            edt.insert(ist,'用户名：\t\t'+uname+'\nUID：\t\t'+uid+'\n性别：\t\t'+sex+'\n大会员状态：\t\t'+vipsit
                    +'\n大会员到期时间：\t\t'+viptime
                    +'\n入站时间：\t\t'+jointime 
                    +'\n认证状态：\t\t'+offic+'\n账号状态：\t\t'+ban+'\n粉丝数：\t\t'+fans+'\n关注数：\t\t'+follow+'\n硬币数量：\t\t'+coin
                    +'\nB币数量：\t\t'+bcoin
                    +'\n其中B币券数量：\t\t'+coupon+'\n签名：\n'+sign+'\n等级：\t\t'+lv+'\n当前经验：\t\t'+exp+'\n生日：\t\t'+birthday
                    +'\n头像框：\t\t'+pendn+'\n勋章：\t\t'+npn+'\n手机验证状态：\t\t'+mobile+'\n邮箱验证状态：\t\t'+email
                    +'\n是否为硬核会员：\t\t'+seniormember+'\n是否为风纪委员：\t\t'+jury+'\n节操值：\t\t'+moral
                    +'\nB站空间：\t\thttps://space.bilibili.com/'+uid)
        elif lang==1:
            edt.insert(ist,'Username:\t\t\t\t'+uname+'\nUID:\t\t\t\t'+uid+'\nGender:\t\t\t\t'+sex+'\nBig member status:\t\t\t\t'+vipsit
                    +'\nBig member expiration time:\t\t\t\t'+viptime
                    +'\nTime of joining Bilibili:\t\t\t\t'+jointime 
                    +'\nCertification status:\t\t\t\t'+offic+'\nAccount Status:\t\t\t\t'+ban+'\nFans quantity:\t\t\t\t'+fans
                    +'\nFollow quantity:\t\t\t\t'+follow
                    +'\nCoin quantity:\t\t\t\t'+coin
                    +'\nB Coin quantity:\t\t\t\t'+bcoin
                    +'\nB Coin coupon quantity inside:\t\t\t\t'+coupon+'\nSign:\n'+sign+'\nLevel:\t\t\t\t'+lv+'\nCurrent EXP:\t\t\t\t'+exp
                    +'\nBirthday:\t\t\t\t'+birthday
                    +'\nAvatar frame:\t\t\t\t'+pendn+'\nNameplate:\t\t\t\t'+npn+'\nPhone certification status:\t\t\t\t'+mobile
                    +'\nEmail certification status:\t\t\t\t'+email
                    +'\nWhether is senior member:\t\t\t\t'+seniormember+'\nWhether is jury(judgment):\t\t\t\t'+jury+'\nMoral value:\t\t\t\t'+moral
                    +'\nBilibili space link:\t\t\t\thttps://space.bilibili.com/'+uid)
        elif lang==2:
            edt.insert(ist,'使用者名：\t\t'+uname+'\nUID：\t\t'+uid+'\n性別：\t\t'+sex+'\n大會員狀態：\t\t'+vipsit
                    +'\n大會員到期時間：\t\t'+viptime
                    +'\n入站時間：\t\t'+jointime 
                    +'\n認證狀態：\t\t'+offic+'\n賬號狀態：\t\t'+ban+'\n粉絲數：\t\t'+fans+'\n關注數：\t\t'+follow+'\n硬幣數量：\t\t'+coin
                    +'\nB幣數量：\t\t'+bcoin
                    +'\n其中B幣券數量：\t\t'+coupon+'\n簽名：\n'+sign+'\n等級：\t\t'+lv+'\n當前經驗：\t\t'+exp+'\n生日：\t\t'+birthday
                    +'\n頭像框：\t\t'+pendn+'\n勳章：\t\t'+npn+'\n手機驗證狀態：\t\t'+mobile+'\n郵箱驗證狀態：\t\t'+email
                    +'\n是否為硬核會員：\t\t'+seniormember+'\n是否為風紀委員：\t\t'+jury+'\n節操值：\t\t'+moral
                    +'\nB站空間：\t\thttps://space.bilibili.com/'+uid)
        elif lang==3:
            edt.insert(ist,'ユーザー名:\t\t\t\t'+uname+'\nUID:\t\t\t\t'+uid+'\nジェンダー:\t\t\t\t'+sex+'\nビッグメンバーのステータス:\t\t\t\t'+vipsit
                    +'\nビッグメンバーの有効期限:\t\t\t\t'+viptime
                    +'\nBilibiliに入社時期:\t\t\t\t'+jointime 
                    +'\n認証取得状況:\t\t\t\t'+offic+'\nアカウントステータス:\t\t\t\t'+ban+'\nファン数:\t\t\t\t'+fans+'\nフォローするユーザーの数:\t\t\t\t'+follow
                    +'\nコイン数量:\t\t\t\t'+coin
                    +'\nBコイン数量:\t\t\t\t'+bcoin
                    +'\nBコインクーポンの数量:\t\t\t\t'+coupon+'\n署名:\n'+sign+'\n等級:\t\t\t\t'+lv+'\n現在の経験値:\t\t\t\t'+exp
                    +'\n誕生日:\t\t\t\t'+birthday
                    +'\nアバターフレーム:\t\t\t\t'+pendn+'\nネームプレート:\t\t\t\t'+npn+'\n電話の認証ステータス:\t\t\t\t'+mobile
                    +'\n電子メールの認定ステータス:\t\t\t\t'+email
                    +'\nシニアメンバーかどうか:\t\t\t\t'+seniormember+'\n風紀委員かどうか:\t\t\t\t'+jury+'\n道徳的価値:\t\t\t\t'+moral
                    +'\n空間リンク:\t\t\t\thttps://space.bilibili.com/'+uid)
        elif lang==4:
            edt.insert(ist,'Nutzername:\t\t\t\t'+uname+'\nUID:\t\t\t\t'+uid+'\nGeschlecht:\t\t\t\t'+sex+'\nGroßer Mitgliedsstatus:\t\t\t\t'+vipsit
                    +'\nAblaufzeit für große Mitglieder:\t\t\t\t'+viptime
                    +'\nZeitpunkt des Beitritts zu Bilibili:\t\t\t\t'+jointime 
                    +'\nStatus der Zertifizierung:\t\t\t\t'+offic+'\nKontostatus:\t\t\t\t'+ban+'\nAnzahl der Follower:\t\t\t\t'+fans
                    +'\nMenge verfolgen:\t\t\t\t'+follow
                    +'\nMenge der Münzen:\t\t\t\t'+coin
                    +'\nB Coin Menge:\t\t\t\t'+bcoin
                    +'\nB Coin Coin Coupon Menge im Inneren:\t\t\t\t'+coupon+'\nUnterschrift:\n'+sign+'\nNiveau:\t\t\t\t'+lv+'\nAktueller EXP:\t\t\t\t'+exp
                    +'\nGeburtstag:\t\t\t\t'+birthday
                    +'\nAvatar-Rahmen:\t\t\t\t'+pendn+'\nNamensschild:\t\t\t\t'+npn+'\nStatus der Telefonzertifizierung:\t\t\t\t'+mobile
                    +'\nE-Mail-Zertifizierungsstatus:\t\t\t\t'+email
                    +'\nOb es sich um ein leitendes Mitglied handelt:\t\t\t\t'+seniormember+'\nOb die Jury:\t\t\t\t'+jury+'\nMoralischer Wert:\t\t\t\t'+moral
                    +'\nLink des Bilibili-Raums:\t\t\t\thttps://space.bilibili.com/'+uid)
        elif lang==5:
            edt.insert(ist,'Nom d’utilisateur:\t\t\t\t'+uname+'\nUID:\t\t\t\t'+uid+'\nGenre:\t\t\t\t'+sex+'\nStatut de membre important:\t\t\t\t'+vipsit
                    +'\nDélai d’expiration des membres importants:\t\t\t\t'+viptime
                    +'\nMoment de l’adhésion à Bilibili:\t\t\t\t'+jointime 
                    +'\nStatut de la certification:\t\t\t\t'+offic+'\nStatut du compte:\t\t\t\t'+ban+'\nNombre de fans:\t\t\t\t'+fans
                    +'\nSuivre le montant:\t\t\t\t'+follow
                    +'\nquantité de pièces:\t\t\t\t'+coin
                    +'\nquantité de B Coin:\t\t\t\t'+bcoin
                    +'\nquantité de B Coin coupon à l’intérieur:\t\t\t\t'+coupon+'\nSigne:\n'+sign+'\nNiveau:\t\t\t\t'+lv
                    +'\nEXP actuelle:\t\t\t\t'+exp
                    +'\nAnniversaire:\t\t\t\t'+birthday
                    +'\nCadre d’avatar:\t\t\t\t'+pendn+'\nPlaque:\t\t\t\t'+npn+'\nÉtat de la certification téléphonique:\t\t\t\t'+mobile
                    +'\nStatut de certification de l’e-mail:\t\t\t\t'+email
                    +'\nQu’il s’agisse d’un membre senior:\t\t\t\t'+seniormember+'\nEst-ce que le jury est:\t\t\t\t'+jury+'\nValeur morale:\t\t\t\t'+moral
                    +'\nLien de l’espace Bilibili:\t\t\t\thttps://space.bilibili.com/'+uid)
        elif lang==6:
            edt.insert(ist,'ชื่อผู้ใช้:\t\t\t\t'+uname+'\nยูไอดี:\t\t\t\t'+uid+'\nเพศ:\t\t\t\t'+sex+'\nสถานะสมาชิกขนาดใหญ่:\t\t\t\t'+vipsit
                    +'\nเวลาหมดอายุของสมาชิกรายใหญ่:\t\t\t\t'+viptime
                    +'\nเวลาเข้าร่วม Bilibili:\t\t\t\t'+jointime 
                    +'\nสถานะการรับรอง:\t\t\t\t'+offic+'\nสถานะบัญชี:\t\t\t\t'+ban+'\nจํานวนแฟนๆ:\t\t\t\t'+fans
                    +'\nจํานวนเงินที่ติดตาม:\t\t\t\t'+follow
                    +'\nจํานวน Coin ชิ้น:\t\t\t\t'+coin
                    +'\nจํานวน B Coin ชิ้น:\t\t\t\t'+bcoin
                    +'\nปริมาณคูปอง B Coin ภายใน:\t\t\t\t'+coupon+'\nสัญลักษณ์:\n'+sign+'\nระดับ:\t\t\t\t'+lv+'\nค่าประสบการณ์ปัจจุบัน:\t\t\t\t'+exp
                    +'\nวันเกิด:\t\t\t\t'+birthday
                    +'\nกรอบอวตาร:\t\t\t\t'+pendn+'\nแผ่นป้าย:\t\t\t\t'+npn+'\nสถานะการรับรองโทรศัพท์:\t\t\t\t'+mobile
                    +'\nสถานะการรับรองอีเมล:\t\t\t\t'+email
                    +'\nไม่ว่าจะเป็นสมาชิกอาวุโส:\t\t\t\t'+seniormember+'\nไม่ว่าจะเป็นคณะลูกขุน:\t\t\t\t'+jury+'\nคุณค่าทางศีลธรรม:\t\t\t\t'+moral
                    +'\nลิงก์พื้นที่ Bilibili:\t\t\t\thttps://space.bilibili.com/'+uid)
        elif lang==7:
            edt.insert(ist,'사용자 이름:\t\t\t\t'+uname+'\n사용자 ID:\t\t\t\t'+uid+'\n성별:\t\t\t\t'+sex+'\n빅 회원 상태:\t\t\t\t'+vipsit
                    +'\n큰 회원 만료 시간:\t\t\t\t'+viptime
                    +'\n빌리빌리 가입 시기:\t\t\t\t'+jointime 
                    +'\n인증현황:\t\t\t\t'+offic+'\n계정 상태:\t\t\t\t'+ban+'\n팬 금액:\t\t\t\t'+fans
                    +'\n팔로우 금액:\t\t\t\t'+follow
                    +'\n코인 수량:\t\t\t\t'+coin
                    +'\nB Coin 수량:\t\t\t\t'+bcoin
                    +'\nB Coin 쿠폰 수량 내부:\t\t\t\t'+coupon+'\n기호:\n'+sign+'\n수준:\t\t\t\t'+lv+'\n현재 경험치:\t\t\t\t'+exp
                    +'\n생일:\t\t\t\t'+birthday
                    +'\n아바타 프레임:\t\t\t\t'+pendn+'\n이름표:\t\t\t\t'+npn+'\n전화 인증 상태:\t\t\t\t'+mobile
                    +'\n이메일 인증 상태:\t\t\t\t'+email
                    +'\n시니어 회원인지 여부:\t\t\t\t'+seniormember+'\n배심원 여부:\t\t\t\t'+jury+'\n도덕적 가치:\t\t\t\t'+moral
                    +'\n빌리빌리 스페이스 링크:\t\t\t\thttps://space.bilibili.com/'+uid)
        elif lang==8:
            edt.insert(ist,'Имя пользователя:\t\t\t\t'+uname+'\nUID:\t\t\t\t'+uid+'\nРод:\t\t\t\t'+sex
                    +'\nСтатус «Большой участник»:\t\t\t\t'+vipsit
                    +'\nБольшое время истечения срока действия элемента:\t\t\t\t'+viptime
                    +'\nВремя присоединения к Bilibili:\t\t\t\t'+jointime 
                    +'\nСтатус сертификации:\t\t\t\t'+offic+'\nСостояние аккаунта:\t\t\t\t'+ban+'\nКоличество вентиляторов:\t\t\t\t'+fans
                    +'\nКоличество подписки:\t\t\t\t'+follow
                    +'\nКоличество монет:\t\t\t\t'+coin
                    +'\nКоличество монет B:\t\t\t\t'+bcoin
                    +'\nКоличество купона B Coin внутри:\t\t\t\t'+coupon+'\nЗнак:\n'+sign+'\nУровень:\t\t\t\t'+lv
                    +'\nТекущий опыт:\t\t\t\t'+exp
                    +'\nДень рождения:\t\t\t\t'+birthday
                    +'\nРамка аватара:\t\t\t\t'+pendn+'\nПаспортная табличка:\t\t\t\t'+npn
                    +'\nСостояние сертификации телефона:\t\t\t\t'+mobile
                    +'\nСостояние сертификации по электронной почте:\t\t\t\t'+email
                    +'\nЯвляется ли он старшим членом:\t\t\t\t'+seniormember+'\nЯвляется ли жюри:\t\t\t\t'+jury
                    +'\nМоральная ценность:\t\t\t\t'+moral
                    +'\nСсылка на пространство Bilibili:\t\t\t\thttps://space.bilibili.com/'+uid)
        elif lang==9:
            edt.insert(ist,'Tên đăng nhập:\t\t\t\t'+uname+'\nUID:\t\t\t\t'+uid+'\nGiống:\t\t\t\t'+sex+'\nTrạng thái thành viên lớn:\t\t\t\t'+vipsit
                    +'\nThời gian hết hạn thành viên lớn:\t\t\t\t'+viptime
                    +'\nThời điểm tham gia Bilibili:\t\t\t\t'+jointime 
                    +'\nTình trạng chứng nhận:\t\t\t\t'+offic+'\nTrạng thái tài khoản:\t\t\t\t'+ban+'\nSố tiền người hâm mộ:\t\t\t\t'+fans
                    +'\nTheo dõi số tiền:\t\t\t\t'+follow
                    +'\nSố lượng coin:\t\t\t\t'+coin
                    +'\nSố lượng B Coin:\t\t\t\t'+bcoin
                    +'\nSố lượng phiếu giảm giá B Coin bên trong:\t\t\t\t'+coupon+'\nDấu:\n'+sign+'\nMức:\t\t\t\t'+lv+'\nEXP hiện tại:\t\t\t\t'+exp
                    +'\nSinh nhật:\t\t\t\t'+birthday
                    +'\nKhung hình đại diện:\t\t\t\t'+pendn+'\nBảng tên:\t\t\t\t'+npn+'\nTrạng thái chứng nhận điện thoại:\t\t\t\t'+mobile
                    +'\nTrạng thái chứng nhận email:\t\t\t\t'+email
                    +'\nCho dù là thành viên cao cấp:\t\t\t\t'+seniormember+'\nCho dù bồi thẩm đoàn là:\t\t\t\t'+jury+'\nGiá trị đạo đức:\t\t\t\t'+moral
                    +'\nLiên kết không gian Bilibili:\t\t\t\thttps://space.bilibili.com/'+uid)
        edt.configure(state=db)
def mdlogin(): #登录（链接模拟扫码）
    try:
        url4='https://api.bilibili.com/x/web-interface/nav?'
    except Exception as e:
        er=str(e)
    page4=requests.get(url4,headers=headers)
    soup4=page4.json()
    code4=soup4['code']
    if code4==0:
        data4=soup4['data']
        uid=str(data4['mid'])
        names=data4['uname']
        infol=[
            f'您已经登录，无需重复操作。如需退出登录，重新打开程序即可。\n用户昵称：{names}\n用户UID：{uid}',
            f'Since you have logged, repeated operation is not in need. If you need to log out, just restart this program.\nUser nickname: {names}\nUser ID: {uid}',
            f'您已經登錄，無需重複操作。 如需退出登錄，重新打開程式即可。\n用戶昵稱：{names}\n用戶UID：{uid}',
            f'ログを記録しているので、繰り返し操作は必要ありません。ログアウトする必要がある場合は、このプログラムを再起動してください。\nユーザーのニックネーム: {names}\nユーザーID: {uid}',
            f'Da Sie sich angemeldet haben, ist ein wiederholter Vorgang nicht erforderlich. Wenn Sie sich abmelden müssen, starten Sie dieses Programm einfach neu.\nSpitzname des Benutzers: {names}\nBenutzer-ID: {uid}',
            f'Puisque vous vous êtes connecté, une opération répétée n’est pas nécessaire. Si vous avez besoin de vous déconnecter, il vous suffit de redémarrer ce programme.\nSurnom de l’utilisateur : {names}\nIdentifiant: {uid}',
            f'เนื่องจากคุณได้เข้าสู่ระบบการดําเนินการซ้ํา ๆ จึงไม่จําเป็น หากคุณต้องการออกจากระบบเพียงรีสตาร์ทโปรแกรมนี้\nชื่อเล่นของผู้ใช้: {names}\nID ผู้ใช้: {uid}',
            f'기록했기 때문에 반복 작업이 필요하지 않습니다. 로그아웃해야 하는 경우 이 프로그램을 다시 시작하기만 하면 됩니다.\n사용자 닉네임: {names}\n사용자 ID: {uid}',
            f'Так как вы вошли в систему, повторная операция не требуется. Если вам нужно выйти из системы, просто перезапустите эту программу.\nНикнейм пользователя: {names}\nИдентификатор пользователя: {uid}',
            f'Vì bạn đã đăng nhập, hoạt động lặp đi lặp lại là không cần thiết. Nếu bạn cần đăng xuất, chỉ cần khởi động lại chương trình này.\nBiệt danh người dùng: {names}\nID người dùng: {uid}'
        ]
        info(title=ttl,message=infol[lang])
    else:
        url='https://passport.bilibili.com/x/passport-login/web/qrcode/generate?'
        page=requests.get(url,headers=headers)
        soup=page.json()
        code=soup['code']
        if code!=0:
            msge=soup['message']
            if lang!=0:
                msge=foreign.lang1[code][lang-1]
            warnl=[
                f'发生错误：{msge}({code})',
                f'An error has occurred: {msge}({code})',
                f'發生錯誤：{msge}({code})',
                f'エラーが発生しました: {msge}({code})',
                f'Ein Fehler ist aufgetreten: {msge}({code})',
                f'Une erreur s’est produite : {msge}({code})',
                f'เกิดข้อผิดพลาด: {msge}({code})',
                f'오류가 발생했습니다: {msge}({code})',
                f'Произошла ошибка: {msge}({code})',
                f'Đã xảy ra lỗi: {msge}({code})'
            ]
            warn(title=ttl,message=warnl[lang])
        else:
            qrcdurl=soup['data']['url']
            qrcdk=soup['data']['qrcode_key']
            url2='https://passport.bilibili.com/x/passport-login/web/qrcode/poll?qrcode_key='+qrcdk
            if lang==0:
                k=ipt(title=ttl,prompt='请求已发送，请将下面的链接复制到手机浏览器后唤起B站（需安装并登录），复制完后可关闭此窗口\n（注意：有效期180秒！！）',initialvalue=qrcdurl)
            elif lang==1:
                k=ipt(title=ttl,prompt='The respond has been sent. Please copy the following link to the phone browser and arouse Bilibili app (Require to be installed and logged), then close the window.\n(Warning: it has an 180-second expiration time!!!)',initialvalue=qrcdurl)
            elif lang==2:
                k=ipt(title=ttl,prompt='請求已發送，請將下面的鏈接複製到手機瀏覽器後喚起B站（需安裝並登錄），複製完后可關閉此視窗\n（注意：有效期180秒！！）',initialvalue=qrcdurl)
            elif lang==3:
                k=ipt(title=ttl,prompt='応答が送信されました。次のリンクを電話ブラウザにコピーして、Bilibiliアプリを起動し(インストールしてログインする必要があります)、ウィンドウを閉じてください。\n(警告:有効期限は180秒です!!)',initialvalue=qrcdurl)
            elif lang==4:
                k=ipt(title=ttl,prompt='Die Antwort wurde gesendet. Bitte kopieren Sie den folgenden Link in den Browser des Telefons und rufen Sie die Bilibili-App auf (Installation und Anmeldung erforderlich), dann schließen Sie das Fenster.\n(Warnung: Es hat eine Ablaufzeit von 180 Sekunden!!)',initialvalue=qrcdurl)
            elif lang==5:
                k=ipt(title=ttl,prompt='La réponse a été envoyée. Veuillez copier le lien suivant dans le navigateur du téléphone et activer l’application Bilibili (nécessite d’être installé et enregistré), puis fermez la fenêtre.\n(Attention : il a un délai d’expiration de 180 secondes !!)',initialvalue=qrcdurl)
            elif lang==6:
                k=ipt(title=ttl,prompt='ส่งการตอบกลับแล้ว โปรดคัดลอกลิงก์ต่อไปนี้ไปยังเบราว์เซอร์โทรศัพท์และกระตุ้นแอป Bilibili (จําเป็นต้องติดตั้งและเข้าสู่ระบบ) จากนั้นปิดหน้าต่าง\n(คําเตือน: มีเวลาหมดอายุ 180 วินาที!!)',initialvalue=qrcdurl)
            elif lang==7:
                k=ipt(title=ttl,prompt='응답이 전송되었습니다. 다음 링크를 휴대폰 브라우저에 복사하고 Bilibili 앱(설치 및 로그인 필요)을 실행한 다음 창을 닫으십시오.\n(경고: 만료 시간은 180초입니다!!)',initialvalue=qrcdurl)
            elif lang==8:
                k=ipt(title=ttl,prompt='Ответ отправлен. Пожалуйста, скопируйте следующую ссылку в браузер телефона и запустите приложение Bilibili (Требуется установка и вход в систему), затем закройте окно.\n(Внимание: срок действия составляет 180 секунд!!)',initialvalue=qrcdurl)
            elif lang==9:
                k=ipt(title=ttl,prompt='Phản hồi đã được gửi. Vui lòng sao chép liên kết sau vào trình duyệt điện thoại và khơi dậy ứng dụng Bilibili (Yêu cầu cài đặt và đăng nhập), sau đó đóng cửa sổ.\n(Cảnh báo: nó có thời gian hết hạn 180 giây!!)',initialvalue=qrcdurl)
            if k==None:
                return None
            page2=requests.get(url2,headers=headers)
            soup2=page2.json()
            code2=soup2['data']['code']
            shuax=True
            while code2!=0 and shuax and code2!=86038:
                msg2=soup2['data']['message']
                if lang==0:
                    shuax=askoc(title=ttl,message='点击确定刷新状态。\n当前状态：'+msg2+'('+str(code2)+')\n点击取消中止')
                elif lang!=0:
                    msg2=foreign.lang1[code2][lang-1]
                    if lang==1:
                        shuax=askoc(title=ttl,message='Click "OK" to refresh the status.\nCurrent status: '+msg2+'('+str(code2)+')\nClick "Cancel" to abort')
                    elif lang==2:
                        shuax=askoc(title=ttl,message='點擊確定刷新狀態。\n目前狀態：'+msg2+'('+str(code2)+')\n點擊取消中止')
                    elif lang==3:
                        shuax=askoc(title=ttl,message='「OK」をクリックしてステータスを更新します。\n現在の状況: '+msg2+'('+str(code2)+')\n「キャンセル」をクリックして中止します')
                    elif lang==4:
                        shuax=askoc(title=ttl,message='Klicken Sie auf "OK", um den Status zu aktualisieren\nAktueller Stand: '+msg2+'('+str(code2)+')\nKlicken Sie auf "Abbrechen", um den Vorgang abzubrechen')
                    elif lang==5:
                        shuax=askoc(title=ttl,message='Cliquez sur « OK » pour rafraîchir l’état\nSituation actuelle : '+msg2+'('+str(code2)+')\nCliquez sur « Annuler » pour abandonner')
                    elif lang==6:
                        shuax=askoc(title=ttl,message='คลิก "ตกลง" เพื่อรีเฟรชสถานะ\nสถานะปัจจุบัน: '+msg2+'('+str(code2)+')\nคลิก "ยกเลิก" เพื่อยกเลิก')
                    elif lang==7:
                        shuax=askoc(title=ttl,message='"확인"을 클릭하여 상태를 새로 고칩니다.\n현재 상태: '+msg2+'('+str(code2)+')\n"취소"를 클릭하여 중단합니다.')
                    elif lang==8:
                        shuax=askoc(title=ttl,message='Нажмите «ОК», чтобы обновить статус\nТекущее состояние: '+msg2+'('+str(code2)+')\nНажмите «Отмена», чтобы прервать игру.')
                    elif lang==9:
                        shuax=askoc(title=ttl,message='Nhấp vào "OK" để làm mới trạng thái\nTình trạng hiện tại: '+msg2+'('+str(code2)+')\nNhấp vào "Hủy" để hủy bỏ')
                page2=requests.get(url2,headers=headers)
                soup2=page2.json()
                code2=soup2['data']['code']
            else:
                if not shuax:
                    return None
                elif code2==86038:
                    err(title=ttl,message='链接已失效！请保证操作时间不超过三分钟！！！')
                else:
                    requests.get(soup2['data']['url'],headers=headers)
                    url4='https://api.bilibili.com/x/web-interface/nav?'
                    page4=requests.get(url4,headers=headers)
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
                        page2.cookies.items
def mdlogin2(): #登录（Cookies）
    global headers
    cookie=ipt(title=ttl,prompt='输入任何一个B站网页给出的Cookies中的“SESSDATA”字段（可通过F12的Application页面查找）')
    headers['Cookie']='SESSDATA='+cookie
    url4='https://api.bilibili.com/x/web-interface/nav?'
    page4=requests.get(url4,headers=headers)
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
        page2.cookies.items
def mdab(): #关于此程序
    outsmall()
    edt.insert(ist,aboutl[lang])
    edt.configure(state=db)
def mdlg(): #更新日志
    if logerr==0:
        dll=[dl0,dl1,dl2,dl3,dl4,dl5,dl6,dl7,dl8,dl9]
        outpt()
        if lang>=10:
            edt.insert(ist,dl0)
        else:
            edt.insert(ist,dll[lang])
        edt.configure(state=db)
    else:
        warn(title=ttl,message=foreign.logmissing[lang])
def mdlang(): #更改语言
    global lang,btl,mpl,ttl,fon
    bac=lang
    ld=foreign.chooselang[lang]+lang_desc
    lang=ipti(title=ttl,prompt=ld)
    if lang==None:
        lang=bac
        return None
    if lang in [i for i in range(15)]:
        pass
    else:
        lang=0
    for i in k:
        mpl=mpls[lang]
        btl[i].configure(text=mpl[i][0])
        fon=(foreign.fonts[lang][fnt],9)
        ttl=ttll[lang]
    loading.title(ttl)
def mdfont(): #更改字体
    global fnt,fon
    if pygl:
        bac=fnt
        fnt=ipti(title=ttl,prompt=foreign.choosefont[lang])
        if fnt==None:
            fnt=bac
            return None
        if fnt in [i for i in range(2)]:
            pass
        else:
            fnt=bac
        fon=(foreign.fonts[lang][fnt],9)
    else:
        warn(title=ttl,message=foreign.pyglet_missing[lang])
def mdcc(): #退出
    info(title=ttl,message=foreign.thank[lang])
    loading.destroy()
photo=tkinter.PhotoImage(file='Topic.png') #主题图片
il=tkinter.Label(loading,image=photo)
il.grid(row=0,column=1)
sl=label(loading,text='终结测试版（严禁泄露）'+version,font=('楷体',15),fg='blue')
sl.grid(row=1,column=1)
sl1=label(loading,text='Final Test version (Spreading is prohibited)',font=('楷体',10),fg='red')
sl1.grid(row=2,column=1)
u_year,u_month,u_day=2024,3,7 #更新日期
about=f'''程序开发：CQ-COMPLEX
开发者B站首页：https://space.bilibili.com/347752309
开发者QQ：2311804153
交流群：240742269
程序版本：{version}
更新时间：{u_year}年{u_month}月{u_day}日
目前此程序仍然处于开发阶段，若想关注后续更新，可关注开发者QQ
目前除简体中文 英语 繁体中文之外的语言全部依靠机械翻译,如有错误,欢迎指正!
若有部分功能失效，请及时告诉我，将会尽快尽力修复！
API提供鸣谢：SocialSisterYi
'''
about1=f'''Program Developing: CQ-COMPLEX
Developer's Bilibili home page: https://space.bilibili.com/347752309
Developer's QQ: 2311804153
Developer's QQ communicating group: 240742269
Program version:{version}
Update time: {u_month}.{u_day}.{u_year}
This program is still under development. To keep track of later update, you can pay attention to developer's QQ
At present, all languages except Chinese Simplified, English and Chinese Traditional rely on mechanical translation. If there is any error, welcome to correct it!
If some functions expire, please tell me in time so that I will try to get them fixed as soon as possible!
Acknowledgement of providing API: SocialSisterYi
'''
about2=f'''程序開發：CQ-COMPLEX
開發者B站首頁：https://space.bilibili.com/347752309
開發者QQ：2311804153
交流群：240742269
程式版本：{version}
更新時間：{u_year}年{u_month}月{u_day}日
目前此程式仍然處於開發階段，若想關注後續更新，可關注開發者QQ
目前除簡體中文 英語 繁體中文之外的語言全部依靠機械翻譯，如有錯誤，歡迎指正！
若有部分功能失效，請及時告訴我，將會儘快盡力修復！
API提供鳴謝：SocialSisterYi'''
about3=f'''番組開発: CQ-COMPLEX
開発者 Bilibiliホームページ: https://space.bilibili.com/347752309
開発者QQ:2311804153
コミュニケーショングループ:240742269
プログラムバージョン: {version}
更新日: {u_year}年{u_month}月{u_day}日
現在、このプログラムはまだ開発段階にあり、フォローアップの更新に注意を払いたい場合は、開発者QQに従うことができます
現在、簡体字中国語、英語、繁体字中国語を除くすべての言語は機械翻訳に依存しています。
一部の機能が失敗した場合は、時間内にお知らせください、できるだけ早く修正するために最善を尽くします!
API提供の謝辞:SocialSisterYi'''
about4=f'''Programmentwicklung: CQ-COMPLEX
Homepage des Entwicklers Bilibili: https://space.bilibili.com/347752309
QQ des Entwicklers: 2311804153
QQ-Kommunikationsgruppe des Entwicklers: 240742269
Programmversion:{version}
Aktualisierungszeitpunkt: {u_day}.{u_month}.{u_year}
Dieses Programm befindet sich noch in der Entwicklung. Um den Überblick über spätere Updates zu behalten, können Sie auf die QQ des Entwicklers achten
Derzeit basieren alle Sprachen außer Chinesisch, vereinfachtem Chinesisch, Englisch und traditionellem Chinesisch auf mechanischer Übersetzung. Wenn es einen Fehler gibt, können Sie ihn gerne korrigieren!
Wenn einige Funktionen ablaufen, teilen Sie mir dies bitte rechtzeitig mit, damit ich versuchen werde, sie so schnell wie möglich zu beheben!
Bestätigung der Bereitstellung der API: SocialSisterYi'''
about5=f'''Développement du programme : CQ-COMPLEX
Page d’accueil du développeur Bilibili : https://space.bilibili.com/347752309
QQ du développeur : 2311804153
Groupe de communication QQ du développeur : 240742269
Version du programme :{version}
Heure de mise à jour : {u_day}.{u_month}.{u_year}
Ce programme est encore en cours d’élaboration. Pour garder une trace des mises à jour ultérieures, vous pouvez prêter attention à la QQ du développeur
À l’heure actuelle, toutes les langues, à l’exception du chinois simplifié, de l’anglais et du chinois traditionnel, reposent sur la traduction mécanique. S’il y a une erreur, n’hésitez pas à la corriger !
Si certaines fonctions expirent, merci de m’en informer à temps afin que j’essaie de les corriger le plus rapidement possible !
Reconnaissance de la fourniture de l’API : SocialSisterYi'''
about6=f'''การพัฒนาโปรแกรม: CQ-COMPLEX
โฮมเพจ Bilibili ของนักพัฒนาซอฟต์แวร์: https://space.bilibili.com/347752309
QQ ของนักพัฒนาซอฟต์แวร์: 2311804153
กลุ่มการสื่อสาร QQ ของนักพัฒนา: 240742269
เวอร์ชันของโปรแกรม:{version}
เวลาอัพเดท: {u_month}.{u_day}.{u_year}
โปรแกรมนี้ยังอยู่ระหว่างการพัฒนา ในการติดตามการอัปเดตในภายหลังคุณสามารถใส่ใจกับ QQ ของนักพัฒนา
ในปัจจุบันทุกภาษายกเว้นภาษาจีนประยุกต์อังกฤษและจีนดั้งเดิมพึ่งพาการแปลเชิงกล หากมีข้อผิดพลาดใด ๆ ยินดีที่จะแก้ไข!
หากฟังก์ชั่นบางอย่างหมดอายุโปรดบอกฉันทันเวลาเพื่อที่ฉันจะพยายามแก้ไขโดยเร็วที่สุด!
รับทราบการให้บริการ API: SocialSisterYi'''
about7=f'''프로그램 개발: CQ-COMPLEX
개발자의 Bilibili 홈페이지: https://space.bilibili.com/347752309
개발자의 QQ: 2311804153
개발자의 QQ 커뮤니케이션 그룹: 240742269
프로그램 버전:{version}
업데이트 시간: {u_year}년 {u_month}월 {u_day}일
이 프로그램은 아직 개발 중입니다. 이후 업데이트를 추적하려면 개발자의 QQ에 주의를 기울일 수 있습니다
현재 중국어 간체, 영어 및 중국어 번체를 제외한 모든 언어는 기계 번역에 의존합니다. 오류가 있으면 수정을 환영합니다!
일부 기능이 만료되면 가능한 한 빨리 수정하도록 제 시간에 알려주십시오!
API 제공 승인: SocialSisterYi'''
about8=f'''Разработка программы: CQ-COMPLEX
Домашняя страница разработчика Bilibili: https://space.bilibili.com/347752309
QQ разработчика: 2311804153
Коммуникационная группа разработчика QQ: 240742269
Версия программы:{version}
Время обновления: {u_month}.{u_day}.{u_year}
Эта программа все еще находится в стадии разработки. Чтобы следить за последующими обновлениями, вы можете обратить внимание на QQ разработчика
В настоящее время все языки, кроме китайского упрощенного, английского и китайского традиционного, полагаются на механический перевод. Если есть какая-либо ошибка, добро пожаловать, чтобы исправить ее!
Если срок действия каких-то функций истекает, пожалуйста, сообщите мне об этом вовремя, чтобы я постарался исправить их как можно скорее!
Подтверждение предоставления API: SocialSisterYi'''
about9=f'''Phát triển chương trình: CQ-COMPLEX
Trang chủ Bilibili của nhà phát triển: https://space.bilibili.com/347752309
QQ của nhà phát triển: 2311804153
Nhóm giao tiếp QQ của chủ đầu tư: 240742269
Phiên bản chương trình:{version}
Thời gian cập nhật: {u_month}.{u_day}.{u_year}
Chương trình này vẫn đang được phát triển. Để theo dõi cập nhật sau này, bạn có thể chú ý đến QQ của nhà phát triển
Hiện tại, tất cả các ngôn ngữ ngoại trừ tiếng Trung giản thể, tiếng Anh và tiếng Trung phồn thể đều dựa vào bản dịch cơ học. Nếu có bất kỳ lỗi nào, chào mừng bạn đến sửa nó!
Nếu một số chức năng hết hạn, vui lòng cho tôi biết kịp thời để tôi sẽ cố gắng sửa chúng càng sớm càng tốt!
Xác nhận cung cấp API: SocialSisterYi'''
aboutl=[about,about1,about2,about3,about4,about5,about6,about7,about8,about9]
mpl0={1:('查询用户信息',md1),2:('查询昵称是否可用',md2),3:('查询视频信息',md3),4:('查询专栏信息',md4),5:('查询影视信息',md05),
        6:('AV号转BV号',md6),7:('BV号转AV号',md7),8:('获取APP开屏壁纸',md8),9:('查询视频评论',md9),10:('查询其他评论',md10),
        11:('搜索视频（请先登录）',md11),12:('搜索其他（请先登录）(D)',md12),13:('获取单视频推荐列表',md13),14:('查询音频信息',md14),
        15:('查询直播间信息（直播间ID）',md15),16:('查询用户对应直播间信息',md16),17:('获取最新视频排行榜(D)',md17),
        18:('获取入站必刷视频',md18),19:('查看用户粉丝实时变动数据',md19),
        'lu':('登录用户信息',mdlu),'login':('登录（链接模拟扫码）',mdlogin),
        'login2':('登录（Cookies）',mdlogin2),'ab':('关于此程序',mdab),'lg':('更新日志',mdlg),
        'lang':('更改语言',mdlang),'font':('更改字体',mdfont),'cc':('关闭程序',mdcc)}
mpl1={1:('Inquire info of a user',md1),2:('Check if nickname is available',md2),3:('Inquire info of a video',md3),
        4:('Inquire info of a column',md4),5:('Inquire info of a program',md05),
        6:('Convert AVID to BVID',md6),7:('Convert BVID to AVID',md7),8:('Get APP wallpapers of homesite',md8),
        9:('Inquire comments of a video',md9),10:('Inquire comments of other types',md10),
        11:('Search videos (Login-required)',md11),12:('Search other types (Login-required) (Developing)',md12),
        13:('Get recommendation list of a video',md13),14:('Inquire info of an audio',md14),
        15:('Inquire info of a live streaming room (Room ID)',md15),16:('Inquire the live streaming room of a user',md16),
        17:('Get the latest video rankings (Developing)',md17),
        18:('Get must-see videos',md18),19:('See the real-time fan quantity of an account',md19),
        'lu':('Logged user info',mdlu),'login':('Log in (Simulated QR code scanning by Link)',mdlogin),
        'login2':('Log in (Cookies)',mdlogin2),
        'ab':('About the program',mdab),
        'lg':('Update log',mdlg),
        'lang':('Change language',mdlang),'font':('Change fonts',mdfont),'cc':('Exit',mdcc)}
mpl2={1:('査詢用戶資訊',md1),2:('査詢昵稱可用性',md2),3:('査詢視頻資訊',md3),4:('査詢專欄資訊',md4),5:('査詢影視資訊',md05),
        6:('AV號轉換為BV號',md6),7:('BV號轉換為AV號',md7),8:('獲取手機版開屏畫面',md8),9:('査詢視頻評論',md9),10:('查詢其他評論',md10),
        11:('蒐索視頻（需要登入）',md11),12:('蒐索其他（需要登入）(D)',md12),13:('獲取視頻下推薦清單',md13),14:('査詢音訊資訊',md14),
        15:('査詢直播間資訊（直播間ID）',md15),16:('査詢用戶擁有的直播間資訊',md16),17:('獲取最新視頻排行(D)',md17),
        18:('獲取入站必見視頻',md18),19:('查看用戶實时粉絲數量',md19),
        'lu':('登入用戶資訊',mdlu),'login':('登入（連結類比掃碼）',mdlogin),
        'login2':('登入（Cookies）',mdlogin2),'ab':('關於這個程式',mdab),'lg':('更新日誌',mdlg),
        'lang':('變更語言',mdlang),'font':('變更字體',mdfont),'cc':('關閉程式',mdcc)}
mpl3={1:('ユーザーの情報の照会',md1),2:('ニックネームが利用可能かどうかを確認する',md2),3:('動画の情報照会',md3),4:('列の情報の照会',md4),5:('プログラム情報の照会',md05),
        6:('AVID から BVID への変換',md6),7:('BVID から AVID への変換',md7),8:('ホームサイトのAPP壁紙を取得する',md8),
        9:('動画のコメントを問い合わせる',md9),10:('他種のコメントを問い合わせる',md10),
        11:('動画の検索(ログインが必要)',md11),12:('他のタイプの検索 (ログインが必要) (開発中)',md12),13:('ビデオのレコメンデーションリストの取得',md13),14:('音声情報の問い合わせ',md14),
        15:('ライブ配信ルームのお問い合わせ(ルームID)',md15),16:('ユーザーのライブ配信ルームへの問い合わせ',md16),17:('最新の動画ランキングの取得(開発中)',md17),
        18:('必見の動画を入手する',md18),19:('アカウントのファン数をリアルタイムで確認する',md19),
        'lu':('ログに記録されたユーザー情報',mdlu),'login':('ログイン (リンクによるシミュレートされたコード スキャン)',mdlogin),
        'login2':('ログイン (Cookies)',mdlogin2),'ab':('プログラムについて',mdab),'lg':('更新ログ',mdlg),
        'lang':('言語の変更',mdlang),'font':('フォントの変更',mdfont),'cc':('出口',mdcc)}
mpl4={1:('Abfrage von Informationen eines Benutzers',md1),2:('Prüfen Sie, ob der Spitzname verfügbar ist',md2),3:('Abrufen von Informationen zu einem Video',md3),
        4:('Abfrage von Informationen zu einer Spalte',md4),5:('Informationen zu einem Programm abfragen',md05),
        6:('Konvertieren von AVID in BVID',md6),7:('Konvertieren von BVID in AVID',md7),8:('Abrufen von APP-Hintergrundbildern der Homesite',md8),
        9:('Abfrage von Kommentaren zu einem Video',md9),10:('Anfordern von Kommentaren anderer Art',md10),
        11:('Suchen von Videos (Anmeldung erforderlich)',md11),12:('Suche nach anderen Typen (Anmeldung erforderlich) (Entwicklung)',md12),
        13:('Abrufen der Empfehlungsliste eines Videos',md13),14:('Abrufen von Informationen zu einem Audio',md14),
        15:('Abfrage von Informationen zu einem Live-Streaming-Raum (Raum-ID)',md15),
        16:('Abfrage des Live-Streaming-Raums eines Benutzers',md16),17:('Abrufen der neuesten Video-Rankings (Entwicklung)',md17),
        18:('Sehenswerte Videos erhalten',md18),19:('Den Fan-Betrag eines Kontos in Echtzeit anzeigen',md19),
        'lu':('Protokollierte Benutzerinformationen',mdlu),'login':('Einloggen (Simuliertes Code-Scannen per Link)',mdlogin),
        'login2':('Einloggen (Cookies)',mdlogin2),'ab':('Über das Programm',mdab),'lg':('Aktualisierungsprotokoll',mdlg),
        'lang':('Ändern der Sprache',mdlang),'font':('Schriftarten ändern',mdfont),'cc':('Ausgang',mdcc)}
mpl5={1:('Demander des informations à un utilisateur',md1),2:('Vérifier si un pseudo est disponible',md2),3:('Demander des informations sur une vidéo',md3),
        4:('Demander des informations sur une colonne',md4),5:('Demander des informations sur un programme',md05),
        6:('Conversion d’AVID en BVID',md6),7:('Conversion d’BVID en AVID',md7),8:('Obtenir les fonds d’écran de l’application du site d’accueil',md8),
        9:('Demander des commentaires sur une vidéo',md9),10:('Solliciter des commentaires d’autres types',md10),
        11:('Recherche de vidéos (connexion requise)',md11),12:('Recherche d’autres types (connexion requise) (en cours de développement)',md12),
        13:('Obtenir la liste de recommandations d’une vidéo',md13),14:('Demander des informations sur un audio',md14),
        15:('Demander des informations sur une salle de diffusion en direct (ID de salle)',md15),
        16:('Demander la salle de diffusion en direct d’un utilisateur',md16),
        17:('Obtenir les derniers classements vidéo (en développement)',md17),
        18:('Obtenir des vidéos incontournables',md18),19:('Voir le nombre de fans en temps réel d’un compte',md19),
        'lu':('Informations sur l’utilisateur enregistré',mdlu),'login':('Connexion (simulation de lecture de code QR par lien)',mdlogin),
        'login2':('Connexion (Cookies)',mdlogin2),'ab':('À propos du programme',mdab),
        'lg':('Mettre à jour le journal',mdlg),
        'lang':('Changer de langue',mdlang),'font':('Modification des polices',mdfont),'cc':('Sortie',mdcc)}
mpl6={1:('การสอบถามข้อมูลของผู้ใช้',md1),2:('ตรวจสอบว่ามีชื่อเล่นหรือไม่',md2),
        3:('การสอบถามข้อมูลของวิดีโอ',md3),
        4:('การสอบถามข้อมูลของคอลัมน์',md4),5:('สอบถามข้อมูลของโปรแกรม',md05),
        6:('การแปลง AVID เป็น BVID',md6),7:('การแปลง BVID เป็น AVID',md7),
        8:('รับวอลเปเปอร์ APP ของโฮมไซต์',md8),
        9:('การสอบถามความคิดเห็นของวิดีโอ',md9),10:('สอบถามความคิดเห็นประเภทอื่น ๆ',md10),
        11:('การค้นหาวิดีโอ (ต้องเข้าสู่ระบบ)',md11),12:('การค้นหาประเภทอื่น (ต้องเข้าสู่ระบบ) (กําลังพัฒนา)',md12),
        13:('การรับรายการคําแนะนําของวิดีโอ',md13),14:('สอบถามข้อมูลของเสียง',md14),
        15:('สอบถามข้อมูลห้องสตรีมมิงแบบสด (รหัสห้อง)',md15),16:('สอบถามห้องสตรีมมิงแบบสดของผู้ใช้',md16),
        17:('รับการจัดอันดับวิดีโอล่าสุด (กําลังพัฒนา)',md17),
        18:('การรับวิดีโอที่ต้องดู',md18),19:('การดูจํานวนแฟนคลับแบบเรียลไทม์ของบัญชี',md19),
        'lu':('ข้อมูลผู้ใช้ที่บันทึกไว้',mdlu),'login':('การเข้าสู่ระบบ (การสแกนรหัส QR จําลองโดยลิงก์)',mdlogin),
        'login2':('การเข้าสู่ระบบ (Cookies)',mdlogin2),'ab':('เกี่ยวกับโปรแกรม',mdab),
        'lg':('บันทึกการอัปเดต',mdlg),
        'lang':('การเปลี่ยนภาษา',mdlang),'font':('การเปลี่ยนแบบอักษร',mdfont),'cc':('ทางออก',mdcc)}
mpl7={1:('사용자 정보 조회',md1),2:('닉네임을 사용할 수 있는지 확인',md2),3:('동영상 정보 조회하기',md3),
        4:('칼럼 정보 조회하기',md4),5:('프로그램 정보 조회',md05),
        6:('AVID를 BVID로 변환',md6),7:('BVID를 AVID로 변환',md7),8:('홈페이지의 APP 월페이퍼 가져오기',md8),
        9:('동영상에 대한 댓글 문의하기',md9),10:('다른 유형의 의견 조회',md10),
        11:('동영상 검색하기(로그인 필요)',md11),12:('다른 타입 검색하기(로그인 필요) (개발중)',md12),
        13:('동영상의 추천 목록 가져오기',md13),14:('오디오 정보 조회',md14),
        15:('라이브 스트리밍 룸 정보 조회하기(Room ID)',md15),16:('사용자의 라이브 스트리밍 룸 조회하기',md16),
        17:('최신 동영상 랭킹 조회(개발 중)',md17),
        18:('꼭 봐야 할 동영상 얻기',md18),19:('계정의 실시간 팬 금액 보기',md19),
        'lu':('기록된 사용자 정보',mdlu),'login':('로그인(링크로 시뮬레이션된 QR 코드 스캔)',mdlogin),
        'login2':('로그인(Cookies)',mdlogin2),'ab':('프로그램 소개',mdab),
        'lg':('업데이트 로그',mdlg),
        'lang':('언어 변경',mdlang),'font':('글꼴 변경',mdfont),'cc':('출구',mdcc)}
mpl8={1:('Запрос информации о пользователе',md1),2:('Проверьте, доступен ли никнейм',md2),3:('Запросить информацию о видео',md3),
        4:('Запрос информации о столбце',md4),5:('Запросить информацию о программе',md05),
        6:('Конвертация AVID в BVID',md6),7:('Конвертация BVID в AVID',md7),8:('Получить обои приложения для домашнего сайта',md8),
        9:('Запрос комментариев к видео',md9),10:('Запрос комментариев других типов',md10),
        11:('Поиск видео (требуется вход в систему)',md11),12:('Поиск по другим типам (Login-required) (Разработка)',md12),
        13:('Получить рекомендательный список видео',md13),14:('Запросить информацию об аудио',md14),
        15:('Запрос информации о комнате для прямых трансляций (идентификатор комнаты)',md15),
        16:('Запрос комнаты прямой трансляции пользователя',md16),
        17:('Получите последние рейтинги видео (в разработке)',md17),
        18:('Смотрите обязательные к просмотру видео',md18),
        19:('Просмотр количества поклонников учетной записи в режиме реального времени',md19),
        'lu':('Зарегистрированная информация о пользователе',mdlu),
        'login':('Авторизоваться (Имитация сканирования QR-кода по ссылке)',mdlogin),
        'login2':('Войти (Cookies)',mdlogin2),
        'ab':('О программе',mdab),
        'lg':('Журнал обновлений',mdlg),
        'lang':('Изменение языка',mdlang),'font':('Изменение шрифтов',mdfont),'cc':('Выход',mdcc)}
mpl9={1:('Hỏi thông tin của người dùng',md1),2:('Kiểm tra xem biệt hiệu có sẵn không',md2),3:('Hỏi thông tin của video',md3),
        4:('Yêu cầu thông tin của một cột',md4),5:('Hỏi thông tin của một chương trình',md05),
        6:('Chuyển đổi AVID sang BVID',md6),7:('Chuyển đổi BVID sang AVID',md7),8:('Lấy hình nền APP của trang chủ',md8),
        9:('Yêu cầu nhận xét của video',md9),10:('Hỏi ý kiến của các loại khác',md10),
        11:('Tìm kiếm video (Yêu cầu đăng nhập)',md11),12:('Tìm kiếm các loại khác (Yêu cầu đăng nhập) (Đang phát triển)',md12),
        13:('Nhận danh sách đề xuất của video',md13),14:('Hỏi thông tin về âm thanh',md14),
        15:('Hỏi thông tin về phòng phát trực tiếp (ID phòng)',md15),
        16:('Hỏi phòng phát trực tiếp của người dùng',md16),
        17:('Nhận thứ hạng video mới nhất (Đang phát triển)',md17),
        18:('Nhận video phải xem',md18),19:('Xem số lượng người hâm mộ theo thời gian thực của một tài khoản',md19),
        'lu':('Thông tin người dùng đã đăng nhập',mdlu),'login':('Đăng nhập (Mô phỏng quét mã QR bằng liên kết)',mdlogin),
        'login2':('Đăng nhập (Cookies)',mdlogin2),'ab':('Về chương trình',mdab),
        'lg':('Nhật ký cập nhật',mdlg),
        'lang':('Thay đổi ngôn ngữ',mdlang),'font':('Thay đổi phông chữ',mdfont),'cc':('Thoát',mdcc)}
mpls=[mpl0,mpl1,mpl2,mpl3,mpl4,mpl5,mpl6,mpl7,mpl8,mpl9]
mpl=mpls[lang]
loading.title(ttl)
lvid1=[str(i) for i in range(-2,10)]
if lang==0:
    info(title=ttl,message='欢迎使用'+ttl+'\n'+'开发者B站首页：https://space.bilibili.com/347752309')
elif lang==1:
    info(title=ttl,message='Welcome to use '+ttl+'\n'+'Developer\'s Bilibili space: https://space.bilibili.com/347752309')
elif lang==2:
    info(title=ttl,message='歡迎使用'+ttl+'\n'+'開發者B站首頁：https://space.bilibili.com/347752309')
elif lang==3:
    info(title=ttl,message=''+ttl+'の使用へようこそ\n'+'開発者のBilibiliスペース：https://space.bilibili.com/347752309')
elif lang==4:
    info(title=ttl,message='Willkommen bei der Nutzung '+ttl+'\n'+'Developer: https://space.bilibili.com/347752309')
elif lang==5:
    info(title=ttl,message='Bienvenue à utiliser '+ttl+'\n'+'Developer’s Bilibili : https://space.bilibili.com/347752309')
elif lang==6:
    info(title=ttl,message='ยินดีต้อนรับสู่การใช้งาน '+ttl+'\n'+'พื้นที่ Bilibili ของนักพัฒนา: https://space.bilibili.com/347752309')
elif lang==7:
    info(title=ttl,message=''+ttl+' 사용을 환영합니다\n'+'개발자의 Bilibili 공간: https://space.bilibili.com/347752309')
elif lang==8:
    info(title=ttl,message='Добро пожаловать в '+ttl+'\n'+'Пространство разработчика Bilibili: https://space.bilibili.com/347752309')
elif lang==9:
    info(title=ttl,message='Chào mừng bạn đến sử dụng '+ttl+'\n'+'Không gian Bilibili của nhà phát triển: https://space.bilibili.com/347752309')
btl={}
s=0
k=[i for i in mpl]
bto_count=3
bto_column=0
for i in mpl:
    bto=btn(loading,text=mpl[i][0],command=mpl[i][1])
    bto.grid(row=bto_count,column=bto_column,padx=20)
    if bto_count==11:
        bto_count=2
        bto_column+=1
    btl[k[s]]=bto
    s+=1
    bto_count+=1
btl[12].configure(state=db)
btl[17].configure(state=db)
loading.mainloop()
