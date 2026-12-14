from pathlib import Path
from pptx import Presentation
from pptx.util import Inches as I, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR
from pptx.oxml.xmlchemy import OxmlElement
D=Path(__file__).resolve().parent
p=Presentation(D/'CloudNote-本科课堂汇报.pptx'); ids=p.slides._sldIdLst
for n in [13,9,8,3]:
 e=ids[n-1];p.part.drop_rel(e.rId);ids.remove(e)
from pptx.opc.packuri import PackURI
for idx,slide in enumerate(p.slides):
 slide.part.partname=PackURI(f'/ppt/slides/slide{100+idx}.xml')
modules=[
('我的笔记','点击保存，哪些数据要一起写入？','新建《第五周实验》，正文写下：给查询字段建立索引。', [('编辑','用富文本编辑器写标题和正文；分类可空，标签可多选。'),('保存','后端绑定当前用户，在同一事务内写入笔记并建立标签关联。'),('回看','列表按更新时间倒序展示未删除笔记；修改前先校验归属。')], '为什么用事务？避免正文保存了，标签关系却只写了一半。','先请大家记住这篇笔记的标题：《第五周实验》。标题没有“索引”，这个词只出现在正文里，稍后搜索时会用到。用户只点了一次保存，后台却至少涉及正文和标签关联两类写入。如果中间出错，事务让这些操作一起回滚。再次打开列表，最新修改的笔记排在前面。现在笔记有了，该把它放在哪门课下面？'),
('分类管理','课程改名，要不要逐篇改笔记？','给这篇笔记选「数据库原理」，后来把课程简称为「数据库」。',[('建立分类','从管理页新建，也可点侧栏「分类 +」输入名称。'),('归档','笔记保存分类 ID；点侧栏分类，携带该 ID 进入笔记列表。'),('改名或删除','改名更新分类记录；删除分类将笔记的分类置空，不删正文。')],'一个分类可以收纳多篇笔记，一篇笔记最多归入一个分类。','截图底部的“暂无分类”不是另一个功能，而是用户还没有创建分类时的空状态。可以从加号开始建第一门课。这里存的是分类编号而不是把课程名复制进每一篇笔记，所以课程改名不用逐篇改。如果误删分类，笔记变成未分类，和删除笔记是两件不同的事。但一篇笔记可能涉及不止一个知识点，这就需要标签。'),
('标签管理','一个知识点怎样连接不同课程？','给《第五周实验》加「索引」「性能优化」；另一门课也可以用「索引」。',[('选择或新建','编辑笔记时可多选已有标签，也可输入名称并回车添加。'),('复用标签','后端去空、去重，按用户和名称找标签；没有才新建。'),('连接与统计','note_tag 保存笔记与标签的配对；管理页可查标签和使用次数。')],'分类回答“属于哪门课”，标签回答“涉及哪些知识点”。','可以把一条标签关联想成一张只有两个编号的小纸条：哪篇笔记，用了哪个标签。如果有第二篇笔记也讲索引，只需多一条关联，不必再建一个同名标签。编辑笔记时，服务端会移除旧关联，再按当前选择重新建立。一篇笔记就能有多个主题，标签页则能看到使用次数。下一步，假设我连课程和标题都忘了。'),
('搜索笔记','标题里没有“索引”，为什么也能找到？','输入「索引」并回车。命中的是《第五周实验》的正文，不是标题。',[('输入','前端去掉首尾空格；空关键词提示用户，不发送查询。'),('匹配','限定本人、未删除，再判断标题或正文是否包含关键词。'),('返回','后端按更新时间倒序分页；页面展示命中笔记和结果数量。')],'用同一关键词对比：正文含“索引”能命中；移入回收站后不再命中。','请看这三个条件的顺序：先限定当前用户，再排除已删除笔记，最后看标题或正文。前两个必须同时成立，最后两个只要中一个即可。这解释了为什么同学写了同名笔记也不会出现在我的结果中。这里做的是数据库 LIKE 匹配，不是语义搜索；换成不同说法不一定能搜到。要解释知识点时，我会切到 AI 助手。'),
('AI 助手','连续追问时，模型能看到什么？','先问“什么是数据库索引？”，再问“为什么写入可能变慢？”。',[('准备问题','选择供应商，配置 API Key 和模型；可以输入或点快捷问题。'),('组织请求','固定系统指令 + 最近最多 6 条消息（含本次提问），按供应商发送。'),('展示回复','解析文本后加入对话；空回复或请求失败则提示错误。')],'助手只接收本次对话上下文，不会自动读取笔记库，也不会自动把回答存成笔记。','这里故意把第二个问题说得很短，因为模型可以从最近的消息知道我们在谈索引。注意是六条消息，不是六轮问答。Groq、智谱和硅基流动走项目后端的 /ai/chat，其他已配置的直连供应商由浏览器发请求。适配层把不同格式的回复取成文本，页面才可以用同一种方式显示。如果想让助手解释笔记里的某段话，需要自己把内容放进问题，不会把整本笔记自动上传。'),
('回收站','同一篇笔记怎样消失，又怎样回来？','误删《第五周实验》，再搜索「索引」：它消失了，但正文还在。',[('移入','先校验笔记归属，再做软删除；普通列表和搜索都排除它。'),('恢复','回收站单独查询本人已删除记录；恢复状态后重新可见。'),('永久删除','若对单篇选择永久删除，后端清理标签关联并删除笔记记录。')],'删分类 ≠ 删笔记；移入回收站 ≠ 永久删除。','这页可以问同学：如果数据库里还有这条记录，为什么刚才搜不到？答案是查询条件变了，而不是数据库丢了内容。恢复也不是复制一篇新笔记，只是让原记录重新符合普通查询条件。相反，单篇永久删除会清理关联和笔记本身，不能再靠回收站恢复。这时回到开头的关键词再搜一次，就能演示一个完整的业务闭环。')]
def text(s,x,y,w,h,v,size,color='193958',bold=False,bg=None):
 a=s.shapes.add_textbox(I(x),I(y),I(w),I(h)); f=a.text_frame;f.word_wrap=True;f.vertical_anchor=MSO_ANCHOR.MIDDLE;f.text=v
 if bg:a.fill.solid();a.fill.fore_color.rgb=RGBColor.from_string(bg)
 for q in f.paragraphs:
  for r in q.runs:
   r.font.name='Microsoft YaHei';r.font.size=Pt(size);r.font.bold=bold;r.font.color.rgb=RGBColor.from_string(color);ea=OxmlElement('a:ea');ea.set('typeface','微软雅黑');r._r.get_or_add_rPr().append(ea)
for j,(name,title,scene,steps,key,note) in enumerate(modules):
 s=p.slides.add_slide(p.slide_layouts[6]);text(s,.65,.35,12,.45,f'CLOUDNOTE     /     模块 {j+1:02}     /     {name}',16,'1554A1',True);text(s,.65,1,12,.72,title,32,bold=True);text(s,.72,2.0,11.9,.79,scene,19,'1554A1',True,'EAF2FB')
 for k,(h,b) in enumerate(steps):
  x=.75+4.06*k;text(s,x,3.2,3.8,.66,f'{k+1:02}   {h}',22,'1554A1',True);text(s,x,4.0,3.65,1.65,b,19)
 text(s,.72,6.02,11.9,.78,key,18,'FFFFFF',True,'1554A1');text(s,11.45,6.99,1.25,.32,f'{7+j:02}  /  16',12);s.notes_slide.notes_text_frame.text='约45秒。'+note;e=ids[-1];ids.remove(e);ids.insert(6+j,e)
for i,s in enumerate(p.slides):
 for sh in s.shapes:
  if sh.has_text_frame and sh.text.endswith('  /  14'):sh.text_frame.paragraphs[0].runs[0].text=f'{i+1:02}  /  16'
out=D/'CloudNote-六大模块课堂详讲版.pptx';p.save(out);q=Presentation(out);assert len(q.slides)==16 and all(s.notes_slide.notes_text_frame.text.strip() for s in q.slides);assert all(name in q.slides[6+i].shapes[0].text for i,(name,*_) in enumerate(modules));assert all(any(sh.shape_type==13 for sh in q.slides[i].shapes) for i in (12,13));print('16 slides; six dedicated module pages 7-12; notes and two screenshots verified')
