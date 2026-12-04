"""Build the English homepage, its legacy alias and the Chinese edition."""
import base64
from functools import lru_cache
from html import escape
import json
from pathlib import Path

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
SITE = 'https://astar123.github.io/'
SCHOLAR = 'https://scholar.google.com/citations?user=wUzKxvsAAAAJ'
GITHUB = 'https://github.com/ASTAR123'
PAPERS = json.loads((SRC / 'papers.json').read_text())
MOTTO = '世界正在我眼前自行展开，我觉得我能去任何地方，做任何事情，成为任何人。'
INSTITUTIONS = json.loads((SRC / 'institutions.json').read_text())

@lru_cache
def asset(name):
    path = ROOT / 'assets' / name
    mime = {'.jpg':'image/jpeg','.webp':'image/webp','.png':'image/png','.ttf':'font/ttf'}[path.suffix]
    return f'data:{mime};base64,' + base64.b64encode(path.read_bytes()).decode()

def link(url, label):
    return f'<a href="{escape(url, quote=True)}">{label}</a>'

def authors(paper, zh):
    names = []
    for name in paper['authors']:
        label = escape(name)
        if name == 'Yaxing Lyu':
            label = f'<strong>{label}</strong>'
        marks = []
        if name in paper['equal_first']:
            marks.append(('*', '共同第一作者' if zh else 'Co-first author'))
        if name in paper['corresponding']:
            marks.append(('✉', '通讯作者' if zh else 'Corresponding author'))
        symbols = ''.join(f'<sup class="{"mail-mark" if symbol == "✉" else "star"}" aria-label="{role}" title="{role}">{symbol}</sup>' for symbol,role in marks)
        names.append(f'<span class="author">{label}{symbols}</span>')
    return ', '.join(names)

def publication(p, zh):
    key = p['key']
    thumb = ''
    if 'figure_page' in p:
        pdf = p['url'].replace('/abs/', '/pdf/') + '#page=' + str(p['figure_page'])
        caption = p.get('figure_caption', {}).get('zh' if zh else 'en', '')
        label = caption or ('论文配图' if zh else 'Paper figure')
        caption_html = f'<span class="figure-caption">{escape(caption)}</span>' if caption else ''
        thumb = f'<a class="figure" href="{pdf}" aria-label="{escape(p["title"])} — {escape(label)}"><img loading="lazy" alt="" src="{asset(f"papers/{key}.webp")}">{caption_html}</a>'
    code = {'model':'DS-VLA','kc':'KC-Bench'}.get(key)
    links = [link(p['url'], '论文原文' if zh else 'Paper')]
    if code:
        links.append(link(f'{GITHUB}/{code}', '代码' if zh else 'Code'))
    if key == 'r3dp':
        links.append(link('https://dazazh.github.io/r3dp-project-page/', '项目主页' if zh else 'Project'))
    return f"""<article class="paper" data-topics="{' '.join(p['tags'])}"><div class="paper-copy">
<div class="venue">{escape(p['venue'])}</div><h3>{link(p['url'],escape(p['title']))}</h3>
<p class="byline">{authors(p,zh)}</p><p class="summary" data-edit-id="summary-{key}">{escape(p['zh' if zh else 'en'])}</p>
<div class="paper-links">{' '.join(links)}</div></div>{thumb}</article>"""

def institution(item, zh):
    lang = 'zh' if zh else 'en'
    key = item['key']
    image = f'<img alt="" loading="lazy" src="{asset(f"institutions/{key}.webp")}">' if item.get('logo') else ''
    return f"""<article class="affiliation"><div class="org-mark mark-{key}">{image}</div><div>
<h4>{link(item['url'],escape(item[lang]))}</h4><p data-edit-id="org-{key}">{item['role_'+lang]}</p></div></article>"""

def build(zh):
    def tr(en, cn):
        return cn if zh else en
    lang = tr('en','zh-CN')
    advisor = link('https://yanchaoyang.github.io/', 'Yanchao Yang')
    han = link('https://scholar.google.com/citations?user=Ifkee-EAAAAJ', 'Han Wang')
    mu = link('https://yaomarkmu.github.io/', 'Yao (Mark) Mu')
    hku = link('https://www.hku.hk/',tr('The University of Hong Kong','香港大学'))
    xmu = link('https://www.xmu.edu.cn/',tr('Xiamen University','厦门大学'))
    intro = tr(f'I’m pursuing a direct-entry PhD in embodied intelligence and robotics at the School of Computing and Data Science, {hku}, supervised by Prof. {advisor}.',f'我在{hku}计算与数据科学学院直博，跟随 {advisor} 教授研究具身智能与机器人。')
    undergrad = tr(f'I studied artificial intelligence as an undergraduate at {xmu}. I work closely with Prof. {han} and Prof. {mu}.',f'我本科就读于{xmu}人工智能专业，与 {han} 教授和 {mu} 教授保持紧密合作。')
    focus = tr('I study how robots perceive their surroundings, how language agents decide what to trust, and what both can learn from the brain. My long-term question is how to bring AI into the physical world to work alongside people.','我关心机器人如何感知周围的环境，语言智能体如何判断该相信哪些信息，以及我们能从大脑中学到什么。我希望让 AI 走进物理世界，与人一起生活和工作。')
    topics = {'all':tr('All','全部'),'embodied':tr('Embodied AI','具身智能'),'agents':tr('LLM agents','语言智能体'),'brain':tr('Brain & cognition','脑与认知')}
    buttons = ''.join(f'<button type="button" data-filter="{k}" aria-pressed="{str(k=="all").lower()}">{v}</button>' for k,v in topics.items())
    sections = {'about':tr('About','关于我'),'papers':tr('Publications','研究论文'),'journey':tr('Experience','学术经历'),'life':tr('Outside the lab','研究之外')}
    nav = ''.join(link('#'+k,v) for k,v in sections.items())
    life = [
        ('travel',tr('Games & travel','游戏与旅行'),tr('I like exploring a new place on foot, and I enjoy finding my way around a new map in VALORANT or League of Legends.','我喜欢步行探索陌生的地方，也很享受在《无畏契约》和《英雄联盟》里熟悉一张新地图的过程。')),
        ('debate',tr('Debate & competitions','辩论与竞赛'),tr('I competed and won awards in debate. I also took part and earned recognition in the Mathematical Contest in Modeling and the China International College Students’ Innovation Competition 2024.','我曾在辩论比赛中获奖，也在美国大学生数学建模竞赛和中国国际大学生创新大赛（2024）中取得过成绩。')),
        ('brand',tr('A campus design brand','校园文创'),tr('Some friends and I started a campus design brand. The venture eventually folded, but I still value what I learned from making something together and trying to find its audience.','我和伙伴们创办过校园文创品牌。品牌最终没能做下去，但我很珍惜和大家一起做出产品、寻找受众的经历。'))]
    notes=''.join(f'<div class="note"><h3>{head}</h3><p data-edit-id="life-{k}">{body}</p></div>' for k,head,body in life)
    title = tr('Yaxing Lyu | Embodied AI & Robotics','吕亚星 | 具身智能与机器人')
    quote = tr('The world is unfolding before my eyes. I feel I could go anywhere, do anything, be anyone.', MOTTO)
    url = SITE + ('zh.html' if zh else '')
    css = (SRC / 'style.css').read_text()
    for name,file in [('Instrument Serif','instrument-serif.ttf'),('Profile CJK','noto-sc-subset.ttf')]:
        css+=f"@font-face{{font-family:'{name}';src:url({asset(file)}) format('truetype');font-display:swap}}"
    css += (SRC/'vendor/html-runtime.css').read_text()
    runtime = (SRC/'vendor/html-runtime.js').read_text()
    legend = tr('<span>*</span> Co-first author <b>·</b> <span class="mail-mark">✉</span> Corresponding author','<span>*</span> 共同第一作者 <b>·</b> <span class="mail-mark">✉</span> 通讯作者')
    group_titles = {'education':tr('Education','教育背景'), 'other':tr('Research & other experience','研究及其他经历')}
    groups = []
    for category, items in INSTITUTIONS.items():
        cards = ''.join(institution(item,zh) for item in items)
        groups.append(f'<div class="experience-group"><h3>{escape(group_titles[category])}</h3><div class="affiliations">{cards}</div></div>')
    body=f"""<!doctype html>
<html lang="{lang}" data-edit-key="yaxing-harbour-{lang}" data-export-name="Yaxing-Lyu-{lang}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>
<meta name="description" content="{tr('Yaxing Lyu’s academic homepage. Embodied AI, robotics, LLM agents and brain-inspired intelligence at the University of Hong Kong.','吕亚星的学术主页。香港大学，具身智能、机器人、语言智能体与脑启发人工智能。')}"><meta name="theme-color" content="#fafbf9">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="en" href="{SITE}"><link rel="alternate" hreflang="zh-CN" href="{SITE}zh.html"><link rel="alternate" hreflang="x-default" href="{SITE}">
<link rel="icon" href="{asset('icon.png')}"><style>{css}</style></head>
<body id="top"><a class="skip" href="#main">{tr('Skip to content','跳至正文')}</a>
<header class="mast"><div class="wrap mast-inner"><a class="wordmark" href="#top">Yaxing Lyu <span lang="zh-CN">吕亚星</span></a>
<nav aria-label="{tr('Main navigation','主导航')}">{nav}</nav><a class="lang" href="{tr('zh.html','index.html')}" lang="{tr('zh-CN','en')}">{tr('中文','EN')}</a></div></header>
<div class="panorama"><img class="harbour" src="{asset('hong-kong-harbour.webp')}" alt="" fetchpriority="high"><div class="wrap scene">
<blockquote><p data-edit-id="motto">{quote}</p><cite>{tr('Mary Lawson, <i>Crow Lake</i> · from the Chinese translation','玛丽·劳森《乌鸦湖》')}</cite></blockquote>
</div></div>
<div class="wrap layout"><aside aria-label="{tr('Researcher profile','研究者简介')}"><div class="profile"><img class="portrait" src="{asset('yaxing-lyu.jpg')}" width="128" height="119" alt="{tr('Portrait of Yaxing Lyu','吕亚星的个人照片')}">
<div class="identity"><h1>Yaxing Lyu</h1><div class="chinese" lang="zh-CN">吕亚星</div><p>{tr('Embodied AI & Robotics','具身智能与机器人')}<br>{tr('The University of Hong Kong','香港大学')}</p></div>
<div class="contact">{link(SCHOLAR,'Google Scholar')}{link(GITHUB,'GitHub')}</div></div></aside>
<main id="main"><section id="about" class="about"><h2>{tr('About me','关于我')}</h2><p data-edit-id="intro">{intro}</p><p data-edit-id="undergrad">{undergrad}</p><p data-edit-id="research-focus">{focus}</p></section>
<section id="papers"><div class="section-head"><h2>{sections['papers']}</h2>{link(SCHOLAR,tr('Google Scholar','完整学术档案'))}</div>
<div class="filters" role="group" aria-label="{tr('Filter by research topic','按主题筛选')}" hidden>{buttons}</div><p class="legend">{legend}</p>
{''.join(publication(p,zh) for p in PAPERS)}</section>
<section id="journey"><h2>{sections['journey']}</h2>{''.join(groups)}</section>
<section id="life"><h2>{sections['life']}</h2>{notes}</section></main></div>
<footer><div class="wrap"><span>Yaxing Lyu · 吕亚星</span>{link('#top',tr('Back to top','回到顶部'))}</div></footer>
<!-- Editing runtime by powerycy, personal-homepage-skill. See src/vendor/LICENSE.txt. -->
<script>{(SRC/'site.js').read_text()}</script>
<script>if(location.protocol==='file:' || new URLSearchParams(location.search).has('edit') || document.documentElement.dataset.editVersion){{{runtime}}}</script></body></html>"""
    for name in (['zh.html'] if zh else ['index.html','en.html']):
        (ROOT/name).write_text(body)

if __name__=='__main__':
    build(False)
    build(True)
