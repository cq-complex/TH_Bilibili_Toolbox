import requests
print('此版本为首个版本（v0.0.0）')
print('1:查询用户昵称（仅此项有效，其他无效）')
print('2:查询直播间名称 - 用户')
print('3:查询视频名称')
print('4:查询专栏名称')
print('5:查询音频名称')
mode=int(input('输入模式序号->'))
while 5<mode or mode<1:
    print('请重新输入')
    print('1:查询用户昵称（仅此项有效，其他无效）')
    print('2:查询直播间名称 - 用户')
    print('3:查询视频名称')
    print('4:查询专栏名称')
    print('5:查询音频名称')
    mode=int(input('输入模式序号->'))
else:
    if mode==1:
        uid='347752309'
        while uid!='-1':
            uid=input('输入你的B站UID，输-1退出->')
            url='https://space.bilibili.com/'+uid
            res=requests.get(url)
            from bs4 import BeautifulSoup
            page=requests.get(url)
            soup=BeautifulSoup(page.content,'html.parser')
            title=soup.title.text
            if title[0:len(title)-35]=='出错啦' and uid!='2181444':
                print('<页面不存在>')
                uid=input('输入你的B站UID，输-1退出->')
            else:
                print(title[0:len(title)-35])
                uid=input('输入你的B站UID，输-1退出->')
        else:
            print()
