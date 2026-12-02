"""Rebuild the two self-contained language editions with Python 3."""
import base64
from html import escape
import json
from pathlib import Path

src = Path(__file__).resolve().parent
root = src.parent
papers = json.loads((src / 'papers.json').read_text())
scholar = 'https://scholar.google.com/citations?user=wUzKxvsAAAAJ'
github = 'https://github.com/ASTAR123'
advisor = '<a href="https://yanchaoyang.github.io/">Yanchao Yang</a>'
han = '<a href="https://scholar.google.com/citations?user=Ifkee-EAAAAJ">Han Wang</a>'
mu = '<a href="https://yaomarkmu.github.io/">Yao (Mark) Mu</a>'
motto = '世界正在我眼前自行展开，我觉得我能去任何地方，做任何事情，成为任何人。'

def data_uri(file, mime):
    data = (root / 'assets' / file).read_bytes()
    return 'data:' + mime + ';base64,' + base64.b64encode(data).decode()

def build(english):
    def tr(zh, en):
        return en if english else zh
    lang = tr('zh-CN', 'en')
    def edition(label, file):
        return f'<link rel="alternate" hreflang="{label}" href="https://astar123.github.io/{file}">'
    bio = tr(f'我在香港大学计算与数据科学学院直博，跟随 {advisor} 教授研究具身智能与机器人。我想知道，AI 怎样才能走进物理世界，与人一起生活和工作。', f'My direct-entry PhD at the University of Hong Kong’s School of Computing and Data Science focuses on embodied AI and robotics with Prof. {advisor}. I want to understand how AI can act in the physical world and work alongside people.')
    research = tr('研究论文', 'Research papers')
    journey = tr('学术经历', 'Academic journey')
    life = tr('研究之外', 'Away from the lab')
    topics = {'all': tr('全部','All'), 'embodied': tr('具身智能','Embodied AI'), 'agents': tr('语言智能体','LLM agents'), 'brain': tr('脑与认知','Brain & cognition')}
    filters = ''.join(f'<button type="button" data-filter="{key}" aria-pressed="{str(key=="all").lower()}">{label}</button>' for key,label in topics.items())
    rows = []
    for p in papers:
        key = p['key']
        authors = ', '.join('<strong>Yaxing Lyu</strong>' if a=='Yaxing Lyu' else escape(a) for a in p['authors'])
        repo = {'model': 'DS-VLA','kc':'KC-Bench'}.get(key)
        code = f'<a href="{github}/{repo}">{tr("代码","Code")}</a>' if repo else ''
        rows.append(f"""<article class="paper" data-topics="{' '.join(p['tags'])}"><div class="pub-venue">{p['venue']}</div>
<div class="paper-main"><h3><a href="{p['url']}">{escape(p['title'])}</a></h3>
<p data-edit-id="summary-{key}">{escape(p[tr('zh','en')])}</p><details><summary>{tr('作者','Authors')} ({len(p['authors'])})</summary>{authors}</details></div>
<div class="paper-links"><a aria-label="{escape(p['title'])}" href="{p['url']}">{tr('论文','Paper')}</a>{code}</div></article>""")
    def entry(key, title, body):
        return f'<div class="entry"><h3>{title}</h3><p data-edit-id="{key}">{body}</p></div>'
    education = [
        entry('hku',tr('香港大学 · 直博','The University of Hong Kong · Direct-entry PhD'),tr(f'在计算与数据科学学院（CDS），我的博士研究聚焦具身智能与机器人，导师是 {advisor} 教授。',f'My doctoral research in the School of Computing and Data Science focuses on embodied intelligence and robotics under the supervision of Prof. {advisor}.')),
        entry('xmu',tr('厦门大学 · 人工智能本科','Xiamen University · Artificial Intelligence'),tr(f'本科就读于厦门大学马来西亚分校，专业为人工智能。厦门大学是「985 工程」「211 工程」和「双一流」建设高校。在研究中，我与 {han} 教授和 {mu} 教授保持紧密合作。',f'I studied artificial intelligence at Xiamen University Malaysia. Xiamen University is part of China’s Project 985, Project 211 and Double First-Class initiative. My research collaborations include Prof. {han} and Prof. {mu}.')),
        entry('ra',tr('研究助理与暑期学校','Research assistantships & summer school'),tr('我曾在清华大学、上海交通大学和香港理工大学参与研究助理工作，也参加过西湖大学的暑期学校。','I took on research assistantships at Tsinghua University, Shanghai Jiao Tong University and The Hong Kong Polytechnic University. I also attended summer school at Westlake University.')),
        entry('labs',tr('可信智能体与类脑研究','Trustworthy agents & brain-inspired AI'),tr('在上海人工智能实验室，我参与安全可信智能体研究。在广东省智能科学与技术研究院，我以研究助理身份探索脑启发人工智能。','At Shanghai AI Laboratory, I worked on agent safety and trustworthiness. As a research assistant at the Guangdong Institute of Intelligence Science and Technology, I explored brain-inspired AI.'))]
    notes = [
        entry('life-games',tr('在地图里，也在路上','In games and on the road'),tr('我喜欢旅行，也常玩《无畏契约》和《英雄联盟》。换一张地图，或走进一个陌生的地方，都是我很享受的事。','I like traveling, and I play VALORANT and League of Legends. I enjoy finding my bearings on a new map, in a game or on the road.')),
        entry('life-debate',tr('辩论、建模与创新竞赛','Debate, modeling and innovation'),tr('我参加过辩论比赛并获奖，也在美国大学生数学建模竞赛（美赛）和中国国际大学生创新大赛（2024）中取得过成绩。','I won awards in debate and earned results in the Mathematical Contest in Modeling and the China International College Students’ Innovation Competition 2024.')),
        entry('life-brand',tr('一次校园文创创业','A campus design venture'),tr('我和伙伴们创办过自己的校园文创品牌。品牌最终没能做下去，但和一群人把想法做成真实产品的经历，我一直珍惜。','I started a campus creative brand with friends. It eventually folded. I still value the experience of turning an idea into something tangible together.'))]
    title = tr('吕亚星 Yaxing Lyu · 个人主页','Yaxing Lyu · Research & Field Notes')
    css = (src/'style.css').read_text()
    css = "@font-face{font-family:'Instrument Serif';src:url("+data_uri('instrument-serif.ttf','font/ttf')+") format('truetype');font-display:swap} :root{--terrain:url("+data_uri('terrain.webp','image/webp')+")}"+css
    css += "@font-face{font-family:'Field Notes CJK';src:url("+data_uri('noto-sc-subset.ttf','font/ttf')+") format('truetype');font-display:swap}"
    css += (src/'vendor/html-runtime.css').read_text()
    runtime=(src/'vendor/html-runtime.js').read_text()
    cover = data_uri('yaxing-lyu.jpg','image/jpeg')
    nav = f'<a href="#papers">{tr("论文","Papers")}</a><a href="#journey">{tr("经历","Journey")}</a><a href="#life">{tr("生活","Life")}</a>'
    def chapter(kicker,heading):
        return f'<div class="chapter"><span class="section-kicker">{kicker}</span><h2>{heading}</h2></div>'
    body = f"""<!doctype html>
<html lang="{lang}" data-edit-key="yaxing-field-notes-{lang}" data-export-name="Yaxing-Lyu-{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#f6f5ed">
<title>{title}</title><meta name="description" content="{tr('吕亚星，具身智能、语言智能体与脑启发人工智能研究。论文、学术经历和研究之外的生活。','Yaxing Lyu studies embodied intelligence, LLM agents and brain-inspired AI. Explore research papers, academic experience and life beyond the lab.')}">
{edition('zh-CN','')}{edition('en','en.html')}
<link rel="icon" href="{data_uri('icon.png','image/png')}"><style>{css}</style></head><body id="top">
<a href="#main" class="skip">{tr('跳至正文','Skip to content')}</a>
<header><div class="wrap bar"><a href="#top" class="brand" aria-label="Yaxing Lyu"><span aria-hidden="true" class="compass"></span><span>Y. Lyu</span></a><nav aria-label="{tr('主导航','Main navigation')}">{nav}<a class="lang" lang="{tr('en','zh-CN')}" href="{tr('en.html','index.html')}">{tr('EN','中文')}</a></nav></div></header>
<main id="main"><section class="wrap hero" aria-label="{tr('个人简介','Introduction')}"><div>
<div class="meta">HKU · COMPUTING &amp; DATA SCIENCE</div>
<h1 aria-label="Yaxing Lyu 吕亚星"><span>Yaxing</span><span class="name-row"><span>Lyu<span class="period">.</span></span><span class="name-cn" lang="zh-CN">吕亚星</span></span></h1>
<p class="hero-bio" data-edit-id="intro">{bio}</p>
<div class="links"><a class="primary" href="#papers">{tr('查看研究论文','Explore my research')}</a><a href="{scholar}">Google Scholar</a><a href="{github}">GitHub</a></div></div>
<div><div class="plate"><span class="plate-label">FIELD NOTES / Y.L.</span><figure class="snapshot"><img src="{cover}" width="128" height="119" alt="{tr('吕亚星的 Google Scholar 头像','Yaxing Lyu’s Google Scholar portrait')}"><figcaption>Yaxing Lyu</figcaption></figure><span class="plate-foot">22.28° N · 114.14° E</span></div><div class="caption"><span>{tr('研究手记','Research field notes')}</span><span>Hong Kong / 香港</span></div></div></section>
<section id="papers" class="section"><div class="wrap"><div class="section-title"><div><span class="section-kicker">PUBLICATIONS</span><h2>{research}</h2></div><a href="{scholar}">{tr('完整学术档案','Scholar profile')}</a></div>
<div class="filters" role="group" aria-label="{tr('按研究主题筛选','Filter by research topic')}" hidden>{filters}</div>
<div id="paper-list">{''.join(rows)}</div></div></section>
<section id="journey" class="section wrap chapters">{chapter('BACKGROUND',journey)}<div>{''.join(education)}</div></section>
<div class="life" id="life"><section class="wrap section"><div class="chapters">{chapter('PERSONAL NOTES',life)}<div>{''.join(notes)}</div></div>
<div class="quote"><span class="quote-mark" aria-hidden="true">“</span><blockquote><p lang="zh-CN" data-edit-id="motto">{motto}</p><cite>{tr('玛丽·劳森《乌鸦湖》','Mary Lawson, Crow Lake · Chinese translation')}</cite></blockquote></div></section></div></main>
<footer class="wrap footer-inner"><span class="signature">YAXING LYU / 吕亚星</span><div><a href="{github}">GitHub</a><a href="{scholar}">Google Scholar</a><a href="#top">{tr('回到顶部','Back to top')}</a></div></footer>
<!-- Editing runtime by powerycy, personal-homepage-skill. See src/vendor/LICENSE.txt. -->
<script>{(src/'site.js').read_text()}</script>
<script>if(location.protocol==='file:' || new URLSearchParams(location.search).has('edit') || document.documentElement.dataset.editVersion){{{runtime}}}</script>
</body></html>"""
    (root/tr('index.html','en.html')).write_text(body)
if __name__ == '__main__':
    for english in (False,True):
        build(english)
