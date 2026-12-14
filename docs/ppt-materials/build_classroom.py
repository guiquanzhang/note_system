from pathlib import Path
from pptx import Presentation
from pptx.util import Inches as I, Pt
from pptx.dml.color import RGBColor as C
from pptx.enum.shapes import MSO_CONNECTOR
from pptx.enum.text import MSO_ANCHOR
from pptx.oxml.xmlchemy import OxmlElement
D=Path(__file__).parent
p=Presentation(); p.slide_width=I(13.333); p.slide_height=I(7.5)
blue='1554A1'; navy='142F50'; pale='EAF2FB'; grey='486078'
def box(x,y,w,h,t,size=20,b=False,col=navy,bg=None):
 a=s.shapes.add_textbox(I(x),I(y),I(w),I(h)); f=a.text_frame;f.word_wrap=True;f.vertical_anchor=MSO_ANCHOR.MIDDLE
 if bg:a.fill.solid();a.fill.fore_color.rgb=C.from_string(bg)
 f.text=t
 for par in f.paragraphs:
  for r in par.runs:
   r.font.name='Microsoft YaHei';r.font.size=Pt(size);r.font.bold=b;r.font.color.rgb=C.from_string(col);ea=OxmlElement('a:ea');ea.set('typeface','微软雅黑');r._r.get_or_add_rPr().append(ea)
 return a
def line(x,y,X,Y):
 a=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,I(x),I(y),I(X),I(Y));a.line.color.rgb=C.from_string('89A9CD');a.line.width=Pt(1.6)
def page(k,title,note):
 global s
 s=p.slides.add_slide(p.slide_layouts[6]);i=len(p.slides);box(.6,.32,10,.35,'CLOUDNOTE    /    '+k,14,True,blue);box(.6,.88,12.1,.85,title,33,True);line(.7,1.9,12.6,1.9);box(11.45,6.99,1.25,.32,f'{i:02}  /  14',12,False,grey);s.notes_slide.notes_text_frame.text=note

def cols(items):
 for i,(h,t) in enumerate(items):
  x=.7+i*4.1;box(x,2.55,3.8,.65,f'0{i+1}',22,True,blue);line(x,3.35,x+3.65,3.35);box(x,3.6,3.8,.75,h,25,True);box(x,4.55,3.75,1.4,t,20,False,grey)
def rows(items):
 for i,(h,t) in enumerate(items):
  y=2.3+i*1.04;box(.7,y,3.05,.82,h,20,True,blue,pale);box(4,y,8.35,.82,t,20)
def takeaway(t):box(.7,6.38,11.85,.45,t,16,True,blue)
page('本科课堂汇报','前后端分离云笔记系统','约25秒。大家好。想象一下，期末要找某门课的一段笔记，却只记得正文里的一句话。今天用这篇笔记串起界面、接口和数据库，看看系统如何保存它、找回它。');box(.7,2.55,11.9,1.45,'一篇课堂笔记，\n从写下到找回',43,True,blue);box(.75,5.25,11,.7,'Vue 3  ×  Spring Boot  ×  MySQL',24);takeaway('课程项目展示   /   2026.12.15')
page('背景与简介','记下来了，复习时怎么找？','约35秒。以数据库课为例，同一堂课可能包含范式和索引两个知识点。只建文件夹能按课程收纳，却不方便跨课程查同一主题。这正是系统同时保留分类、标签和正文检索的原因。');cols([('课后记录','把课堂例题和自己的理解写在同一篇笔记里。'),('按课归档','用课程做分类，用“索引”等知识点做标签。'),('考前检索','忘了标题也没关系，输入正文关键词就能查找。')])
page('功能需求','从学生的操作反推系统需求','约40秒。围绕一篇数据库课笔记提三个验收问题：能不能保存和修改？能不能靠关键词找回来？删错能不能撤销？这些能力都以登录用户为边界，不能把他人的笔记混进结果。');rows([('身份','注册和登录；笔记归属当前用户。'),('记录','新建、修改笔记，选一个分类，添加多个标签。'),('查找','在标题或正文中搜索，分页查看结果。'),('纠错','先移入回收站，再决定恢复或永久删除。')])
page('技术选型','前端管交互，后端管业务规则','约40秒。Vue 管理组件和页面，Pinia 保存共享状态。Axios 是两端的接口边界。服务层处理保存笔记的事务，映射层负责访问数据库，因此换一种列表布局不需要改写入规则。');rows([('界面与状态','Vue 3 · Element Plus · Pinia：表单、列表与共享状态'),('请求与构建','Axios 发送 HTTP 请求；Vite 构建前端应用。'),('接口与业务','Spring Boot 2.7.18：参数校验、鉴权与事务管理。'),('数据访问','MyBatis-Plus 3.5.3.1 + MySQL：查询、分页和持久化。')])
page('系统架构','一次保存跨过哪几层？','约65秒。从左到右读图。浏览器不知道数据库怎么组织，只提交数据。拦截器识别用户，Controller 接收请求，Service 决定先写笔记还是先处理标签，Mapper 最后执行 SQL。接口响应沿反方向回到页面。这条边界让权限判断不依赖浏览器。');
for i,(a,b) in enumerate([('浏览器','Vue 页面\nPinia / Axios'),('接口入口','JWT 拦截器\nController'),('业务层','NoteService\n事务与归属校验'),('持久层','Mapper\nMySQL 数据库')]):
 x=.7+i*3.13;box(x,2.85,2.65,.72,a,22,True,'FFFFFF',blue);box(x,3.57,2.65,1.55,b,19,False,navy,pale)
 if i<3:box(x+2.67,3.48,.46,.56,'→',19,True,blue)
takeaway('浏览器与服务端通过 HTTP / JSON 通信；数据库只由服务端访问。')
page('数据库设计','ER 图：笔记属于谁，又如何归类？','约60秒。图中每条线从一端指向多端。用户拥有笔记和分类；笔记可以不选分类，删除分类不会删除笔记。标签不同于分类，两个标签可以描述同一篇文章，一个标签也可以被多篇文章复用，所以有中间表。为保证可读性，图聚焦笔记核心，评论表不展开。');
for x,y,X,Y in [(2.8,3.57,5,2.75),(2.8,3.75,5,4.55),(6.35,3.12,6.35,4.18),(7.7,4.55,9.85,4.55),(11.2,3.12,11.2,4.18)]:line(x,y,X,Y)
for x,y,w,t in [(.65,3.25,2.15,'user 用户'),(5,2.38,2.7,'category 分类'),(5,4.18,2.7,'note 笔记'),(9.85,2.38,2.7,'tag 标签'),(9.85,4.18,2.7,'note_tag 关联')]:box(x,y,w,.74,t,18,True,blue,pale)
for x,y,t in [(3.3,2.7,'1 : N'),(3.35,4.16,'1 : N'),(6.48,3.44,'0..1 : N'),(8.15,3.97,'1 : N'),(11.28,3.42,'1 : N')]:box(x,y,1.5,.42,t,15,True,blue)
box(.7,5.35,12,.75,'一个用户可拥有多个标签；笔记与标签通过 note_tag 构成多对多关系。',18);takeaway('核心逻辑模型。基础 schema.sql 未包含 tag、note_tag 的建表语句。')
page('前后端交互','登录之后，服务端如何认出我？','约45秒。密码校验和后续请求鉴权是两个阶段。登录成功拿到令牌后，浏览器访问笔记接口时携带它。服务端从令牌提取用户身份，再决定哪些笔记可以访问，而不是相信表单传来的用户编号。');rows([('① 浏览器 → 服务端','发送登录信息，服务端校验密码。'),('② 服务端 → 浏览器','校验成功，签发 JWT。'),('③ 浏览器 → 笔记接口','请求头携带 Authorization: Bearer 令牌。'),('④ 接口 → 浏览器','拦截器验证令牌，按用户查询并返回结果。')])
page('核心实现  /  写入','保存时，笔记和标签一起提交','约55秒。假设输入两个相同的“索引”标签。后端先写入绑定当前用户的笔记，再拆分标签、去空去重，查询当前用户是否已有同名标签。最后建立关联。这些写操作在同一事务中进行，避免笔记写好了，标签关系却只写了一半。');cols([('写入笔记','保存标题和正文，写入当前用户 ID，标记为未删除。'),('整理标签','对输入去空、去重；按用户查找标签，没有才新建。'),('建立关联','把笔记 ID 和标签 ID 写入 note_tag。')]);takeaway('事务范围：写笔记 → 处理标签 → 写关联。')
page('核心实现  /  检索与恢复','为什么删除后搜不到，却还能恢复？','约50秒。普通查询有两个前置条件：属于当前用户且未删除。搜索再加上标题或正文 LIKE。删除只是改变状态，回收站使用单独的查询，恢复后重新符合普通列表条件。永久删除与移入回收站是两种不同操作。');cols([('正常笔记','列表只查本人未删除的笔记，按更新时间倒序排列。'),('移入回收站','软删除改变状态。普通搜索排除它，回收站仍能查到。'),('恢复或彻底删除','恢复后回到普通列表；永久删除会清理关联和笔记。')]);takeaway('搜索规则：当前用户 AND 未删除 AND（标题包含关键词 OR 正文包含关键词）。')
for title,file,head,body,note in [('登录页：从账户进入个人空间','login','看入口','这是项目构建出的登录表单。身份校验发生在服务端，而不在页面上。','约30秒。指向真实表单即可，不需要现场输入密码。这里展示的是页面如何呈现，而非登录接口已经联通的证明。'),('笔记列表：让保存的内容重新可见','notes','看结果','三条演示笔记用于观察列表布局。复习时从列表选择笔记，再回到正文。','约40秒。把视线放在笔记列表上。与前面的架构图对应，这里是浏览器拿到数据后呈现的结果。本页数据来自离线演示，不代表已经完成数据库联调。')]:
 page('运行界面',title,note);s.shapes.add_picture(str(D/'screens'/f'{file}-offline-demo.png'),I(.7),I(2.12),I(8.3),I(4.669));box(9.25,2.7,3.35,.65,head,26,True,blue);box(9.25,3.6,3.25,1.9,body,19);box(9.25,5.8,3.35,.85,'真实前端构建截图\n离线演示数据',15,False,grey)
page('功能测试','哪些结论有测试证据？','约55秒。第一行是实际运行结果，测试的是 AI 供应商适配，不应外推到全部笔记功能。第二行已核对用例，但本次没有执行。第三行是项目提供的接口集合；要证明端到端通过，还需要连真实测试库执行并保存报告。');
t=s.shapes.add_table(4,3,I(.72),I(2.4),I(11.9),I(3.3)).table
for c,w in zip(t.columns,[2.8,5.85,3.25]):c.width=I(w)
for j,row in enumerate([['验证层级','覆盖范围','证据状态'],['前端单测','供应商配置、回复解析、协议选择','本次运行：4 / 4 通过'],['注册接口','10 个 MockMvc 用例，含重复用户名与输入边界','已核对用例，未运行'],['接口流程','Postman 7 个请求：注册、登录、分类、笔记、搜索','已有集合，未联调']]):
 for i,v in enumerate(row):
  c=t.cell(j,i);c.text=v;c.vertical_anchor=MSO_ANCHOR.MIDDLE;c.fill.solid();c.fill.fore_color.rgb=C.from_string(blue if j==0 else pale if j%2 else 'FFFFFF');r=c.text_frame.paragraphs[0].runs[0];r.font.name='Microsoft YaHei';r.font.size=Pt(17);r.font.color.rgb=C.from_string('FFFFFF' if j==0 else navy)
takeaway('下一轮优先验证：新建 → 可搜到 → 移入回收站 → 搜不到 → 恢复后可见。')
page('项目复盘','离开开发环境，还缺哪两项验证？','约40秒。先准备空库，从建表到写一篇带标签笔记完整走一遍，确保部署文档不依赖开发者本机。再准备独立测试账户，把创建、删除、恢复串成可重复的验收流程，记录响应和页面变化。');rows([('部署可复现','补齐标签两表的迁移脚本，用空数据库验证初始化。'),('业务可验收','在独立测试库执行笔记完整流程，保存响应与结果截图。'),('判断标准','换一台机器，另一位同学也能按步骤重现同样结果。')])
page('总结  /  Q&A','一篇笔记，串起前后端分工','约30秒。回到开头的问题：用户可以按关键词找回笔记，因为页面、接口和数据模型各承担了明确职责。这个项目最有价值的收获不是用了几个框架，而是能解释一次点击为什么会得到这个结果。谢谢大家，欢迎提问。');cols([('页面','让用户写得下、找得到，也能撤销误删。'),('服务','识别用户身份，处理笔记和标签的事务。'),('数据','用分类表达归属，用关联表复用标签。')]);takeaway('谢谢聆听，欢迎提问。')
out=D/'CloudNote-本科课堂汇报.pptx';p.save(out);q=Presentation(out);assert len(q.slides)==14 and all(s.notes_slide.notes_text_frame.text for s in q.slides);assert all(any(sh.shape_type==13 for sh in q.slides[i].shapes) for i in [9,10]);print(out,len(q.slides),'slides, notes and screenshots verified')