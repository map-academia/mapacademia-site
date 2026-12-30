from pathlib import Path
from html import escape as E
import json
base=Path('.')
DOMAIN="https://mapacademia.com"
CARE="https://care.mapacademia.com"
links=[
  ("University of Southampton","https://www.southampton.ac.uk/people/5y2spz/doctor-charlotte-walton"),
  ("ORCID","https://orcid.org/0000-0003-2225-6368"),
  ("Google Scholar","https://scholar.google.com/citations?user=D5T_uEIAAAAJ&hl=en"),
  ("ResearchGate","https://www.researchgate.net/profile/Charlotte-Walton-9"),
  ("LinkedIn","https://www.linkedin.com/in/charlotte-walton-2371ab40/")]
paper=[
("2026 · Nature Mental Health","https://doi.org/10.1038/s44220-026-00765-8",
 ("Shared inflammation in depression and cardiovascular disease","抑郁与心血管疾病的共同炎症标志物","うつ病と心血管疾患に共通する炎症マーカー"),
 ("An umbrella review of 103 systematic reviews: candidate shared markers, not proof of causality or a diagnostic test.","综合103篇系统综述，筛选潜在共同炎症标志物；不代表因果关系或可用于诊断。","103件の系統的レビューを統合し、共通マーカー候補を検討。因果関係や診断への応用を確立するものではありません。")),
("2026 · npj Digital Medicine","https://www.nature.com/articles/s41746-026-03316-8",
 ("Biopsychosocial risk and future health","生物－心理－社会风险与未来健康","生物・心理・社会的リスクと将来の健康"),
 ("A collaborative study examining 85 biopsychosocial measures, with testing in a held-out UK Biobank sample; not a clinical calculator.","合作研究考察85项生物、心理和社会指标，并在英国生物样本库的留出样本中测试；不是临床风险计算器。","85の生物・心理・社会的指標を検討し、UK Biobankのホールドアウトサンプルで検証した共同研究。臨床用計算ツールではありません。")),
("2025 · Nature Communications","https://www.nature.com/articles/s41467-025-65055-w",
 ("Neural, genetic and environmental dimensions of multimorbidity","多病共存的神经、遗传与环境维度","多疾患併存の神経・遺伝・環境的側面"),
 ("Investigating how brain, genetic and environmental characteristics relate to multimorbidity.","探索脑、遗传和环境特征与多病共存的关系。","脳・遺伝・環境の特性と多疾患併存との関連を探る研究。")),
("2026 · Child Psychiatry & Human Development","https://link.springer.com/article/10.1007/s10578-026-02142-z",
 ("Parenting, decision-making and depressive symptoms","教养方式、决策与抑郁症状","養育、意思決定、抑うつ症状"),
 ("Longitudinal analysis of 1,713 ALSPAC participants examining parenting and later depressive symptoms.","基于ALSPAC队列1713名参与者的纵向研究，探索教养与后续抑郁症状。","ALSPAC参加者1,713名を対象に、養育と後の抑うつ症状を検討した縦断研究。")),
("2026 · Communications Biology","https://doi.org/10.1038/s42003-025-09400-1",
 ("Stress-sensitive brain networks","对压力敏感的脑网络","ストレスに敏感な脳ネットワーク"),
 ("Characterising a default mode network deficit across major psychiatric disorders.","研究主要精神障碍中对压力敏感的默认模式网络异常。","主要な精神疾患に共通するストレス感受性のデフォルトモードネットワークの特徴を検討。")),
("2026 · Science Advances","https://doi.org/10.1126/sciadv.aed0772",
 ("Prediction of adolescent depression risk","青少年抑郁风险预测","思春期の抑うつリスク予測"),
 ("Collaborative research using deep learning to investigate adolescent depression risk.","应用深度学习研究青少年抑郁风险的合作研究。","深層学習を用いた思春期の抑うつリスクに関する共同研究。")),
("2026 · npj Digital Medicine","https://www.nature.com/articles/s41746-026-03289-8",
 ("AI-assisted ADHD diagnosis: evidence synthesis","AI辅助ADHD诊断：证据综合","AIを活用したADHD診断：エビデンス統合"),
 ("Evaluating research on AI-assisted diagnosis; evidence does not establish clinical readiness.","评估AI辅助诊断的研究证据，尚不代表可投入临床应用。","AIを活用した診断の研究を評価。臨床導入の準備が整ったことを示すものではありません。")),
("2024 · Journal of Affective Disorders","https://doi.org/10.1016/j.jad.2024.05.132",
 ("Personality profiles in eating disorders","进食障碍中的人格特征","摂食障害におけるパーソナリティ特性"),
 ("Investigating differences in personality profiles in eating disorders.","探索进食障碍中的人格特征差异。","摂食障害におけるパーソナリティ特性の違いを検討。")),
("2023 · World Psychiatry","https://doi.org/10.1002/wps.21097",
 ("A developmental perspective on shared psychiatric vulnerability","精神障碍共同易感性的发育视角","精神疾患に共通する脆弱性の発達的視点"),
 ("Foundational collaborative work on a transdiagnostic developmental factor.","跨诊断发展因子的奠基性合作研究。","診断横断的な発達因子に関する基盤的共同研究。"))]
translations=[
dict(code="en",lang="en",name="Dr Charlotte Walton",title="Understanding health as a whole person",role="Lecturer in Psychology · University of Southampton",sub="MaP Academia · Research, education and practice",desc="Exploring how early experience, the brain, the body and our surroundings shape lifelong health, and how we can understand vulnerability and support recovery.",hero="Research, education and practice",read="Explore research",visit="Visit MaP Personalised Mental Health Centre",research="Research",media="Media",education="Education",about="About",care="Mental health centre",question="Research questions",questionlead="What makes mental and physical health problems cluster, and what can help people recover and adapt?",themes=[("Shared vulnerability","Why do mental and physical illnesses often develop together? What biological, psychological and social processes might connect them?"),("Development and adversity","How do early experiences and development shape later health? Longitudinal cohorts, brain imaging and genetics help investigate these questions."),("Stress and recovery","A developing research direction: how do people recover after stress, and how might environmental conditions influence that recovery?")],selected="Selected publications",selectedlead="Recent collaborative research and a foundational study. Full publication records are available via the academic profiles.",paperlink="Read the paper ↗",mediahead="Research in the media",mediatitle="Why depression and cardiovascular disease may share inflammatory pathways",mediatext="In December 2026, Charlotte Walton spoke to Medical Xpress reporter Ingrid Fadelli about the team's umbrella review. The study identifies shared associations, not a clinical test or proof of causation.",medialabel="11 DEC 2026 · MEDICAL XPRESS",mediacta="Read the interview ↗",pathhead="Knowledge into practice",pathlead="Three ways to engage with the work.",paths=[("Independent service","MaP Personalised Mental Health Centre","Our separate mental health and consultation site, available in Chinese, English and Japanese. Independent of the university.","Visit the centre ↗",CARE),("Knowledge exchange","Teaching & education","Explore the Ecology of Mental Health and academic resources on development and clinical thinking.","Explore education","/en/courses.html"),("In development","Health self-portrait","A future reflective tool for mental, physical and social health. Not a diagnostic or clinical risk tool; not yet available.","About future tools","/en/tools.html")],biohead="About MaP",bio="MaP Academia connects research, education and psychological understanding across languages. Charlotte's academic work draws on developmental psychopathology and mental–physical multimorbidity; she teaches clinical psychology and supervises postgraduate research. This is her independent academic platform.",footer="Independent academic and knowledge-exchange website. University affiliation is biographical and does not imply endorsement of independent services.",other="More resources",essay="Essays",tools="Tools",contact="Contact",figure="Three connected dimensions of health",labels=["MENTAL","PHYSICAL","SOCIAL"],center="WHOLE PERSON"),
dict(code="zh",lang="zh-CN",name="张羽宁 博士",title="理解整个人的健康",role="英国南安普顿大学心理学讲师",sub="心图 MaP · 科研、教育与实践",desc="探索早期经历、大脑、身体与生活环境如何共同塑造一生的健康，理解易感性，并思考如何促进恢复与适应。",hero="科研、教育与实践",read="了解研究",visit="访问 MaP 个性化心理健康中心",research="研究",media="媒体",education="教育",about="关于",care="个性化心理健康中心",question="研究问题",questionlead="为什么心理与躯体健康问题常常相伴而生？我们如何促进一个人的恢复与适应？",themes=[("共同易感性","心理疾病与躯体疾病为何常常共同发生？它们可能通过哪些生物、心理与社会过程相互关联？"),("发展与早期逆境","早期经历与发展如何塑造未来健康？通过纵向队列、脑影像与遗传学研究探索这些问题。"),("压力与恢复","正在发展的研究方向：一个人如何从压力中恢复，环境条件又可能如何影响恢复过程？")],selected="代表性研究",selectedlead="近年来的合作研究与一项奠基性研究。完整的论文目录可通过学术主页查阅。",paperlink="阅读原文 ↗",mediahead="媒体关注",mediatitle="抑郁与心血管疾病为何可能存在共同的炎症通路",mediatext="2026年12月，张羽宁接受 Medical Xpress 记者 Ingrid Fadelli 采访，介绍团队的伞式综述。研究发现的是共同关联，不是诊断工具，也不能证实因果。",medialabel="2026年12月11日 · MEDICAL XPRESS",mediacta="阅读英文采访 ↗",pathhead="从知识走向实践",pathlead="三个连接研究与生活的入口。",paths=[("独立服务","MaP 个性化心理健康中心","独立于大学的心理健康与咨询网站，提供中文、英文、日文页面。","访问中心 ↗",CARE),("知识转化","教学与教育","了解心理健康生态学、心理发展及临床思考相关课程与学术资源。","浏览教育专题","/zh/education/"),("开发中","身心社会健康自画像","未来的自我理解工具，探索心理、身体与社会健康。尚未开放，不用于诊断或临床风险评估。","了解未来工具","/zh/tools/")],biohead="关于心图 MaP",bio="心图 MaP 是连接科研、教育与心理理解的多语言知识平台。张羽宁的学术研究聚焦发展心理病理学与身心共病，同时承担临床心理学教学和研究生指导。本网站是她独立运营的学术平台。",footer="独立学术及知识交流网站。大学 affiliation 仅用于说明学术身份，不代表大学为独立服务背书。".replace(" affiliation","任职信息"),other="更多资源",essay="长文",tools="工具",contact="联系",figure="健康的三个相互关联的维度",labels=["心理健康","身体健康","社会健康"],center="完整的人"),
dict(code="ja",lang="ja",name="Charlotte Walton 博士",title="人をまるごと捉える健康研究",role="サウサンプトン大学 心理学講師",sub="MaP Academia · 研究・教育・実践",desc="幼少期の経験、脳、身体、生活環境が生涯の健康をどのように形づくるかを探り、脆弱性への理解と回復・適応への支援を考えます。",hero="研究・教育・実践",read="研究を見る",visit="MaP パーソナル心理相談室へ",research="研究",media="メディア",education="教育",about="概要",care="パーソナル心理相談室",question="研究の問い",questionlead="なぜ心理的な問題と身体疾患は併存しやすいのか。回復と適応をどのように支えられるのか。",themes=[("共通する脆弱性","心理的な問題と身体疾患はなぜ共に生じるのでしょうか。どのような生物・心理・社会的プロセスが関連するのでしょうか。"),("発達と逆境体験","幼少期の経験や発達はその後の健康にどう関わるのでしょうか。縦断コホート、脳画像、遺伝学から探ります。"),("ストレスと回復","今後の研究テーマ：人はストレスからどのように回復し、環境条件はその回復にどう関わるのでしょうか。")],selected="主な研究論文",selectedlead="近年の共同研究と基盤となる研究。業績一覧は各学術プロフィールをご覧ください。",paperlink="論文を読む ↗",mediahead="メディア掲載",mediatitle="うつ病と心血管疾患に共通する炎症経路の可能性",mediatext="2026年12月、Charlotte WaltonはMedical Xpressの記者Ingrid Fadelliの取材を受け、研究チームのアンブレラレビューを紹介しました。示されたのは共通する関連であり、因果関係や診断法ではありません。",medialabel="2026年12月11日 · MEDICAL XPRESS",mediacta="英語の記事を読む ↗",pathhead="知識から実践へ",pathlead="研究を身近な生活に結びつける三つの入口。",paths=[("独立サービス","MaP パーソナル心理相談室","大学とは独立した心理相談・メンタルヘルスのウェブサイト。中国語、英語、日本語に対応。","相談室へ ↗",CARE),("知識の共有","教育・研修","メンタルヘルスの生態学、発達や臨床的思考に関する講義・教育資料をご紹介します。","教育ページへ","/ja/courses.html"),("開発中","健康のセルフポートレート","心理・身体・社会的健康を振り返るためのツールを構想中です。未公開であり、診断や臨床リスク判定には使用できません。","今後のツール","/ja/tools.html")],biohead="MaPについて",bio="MaP Academiaは、研究・教育・心理的理解を多言語でつなぐ独立した学術サイトです。Charlotteの研究は発達精神病理学と心身の多疾患併存を中心とし、大学では臨床心理学の教育・大学院生の研究指導を行っています。",footer="独立した学術・知識交流サイトです。所属大学の記載は経歴の説明であり、独立したサービスを大学が推奨するものではありません。",other="その他の資料",essay="エッセイ",tools="ツール",contact="お問い合わせ",figure="健康の相互に関わる三つの側面",labels=["心理的健康","身体的健康","社会的健康"],center="人全体")]
def a(url,label,cls=""):
 return f'<a href="{E(url,quote=True)}"'+(f' class="{cls}"' if cls else '')+f'>{E(label)}</a>'
def svg(t):
 l=t["labels"]
 return f'''<figure class="visual" aria-label="{t["figure"]}"><svg viewBox="0 0 460 405" role="img" aria-labelledby="figtitle"><title id="figtitle">{t["figure"]}</title>
 <g fill="none" stroke="#7a9379" opacity=".55"><circle cx="230" cy="195" r="179"/><circle cx="230" cy="195" r="168" stroke-dasharray="2 7"/><path d="M230 16V374M51 195H409"/></g>
 <g fill-opacity=".32" stroke-width="1.5"><circle cx="230" cy="136" r="96" fill="#759779" stroke="#466b53"/><circle cx="174" cy="237" r="96" fill="#d7b097" stroke="#9c6954"/><circle cx="286" cy="237" r="96" fill="#acbd92" stroke="#70865c"/></g>
 <g fill="#294938" font-family="system-ui,sans-serif" text-anchor="middle" font-size="12" font-weight="650"><text x="230" y="108">{l[0]}</text><text x="138" y="268">{l[1]}</text><text x="321" y="268">{l[2]}</text></g>
 <circle cx="230" cy="202" r="45" fill="#f8f5ed" stroke="#587b62"/><text x="230" y="206" fill="#294938" font-family="system-ui,sans-serif" text-anchor="middle" font-weight="700" font-size="10">{t["center"]}</text></svg><figcaption>{t["figure"]}</figcaption></figure>'''
def page(t,root=False):
 i=translations.index(t);code=t["code"];p="/" if root else f"/{code}/"
 language=''.join(f'<a href="/{c}/" lang="{lang}" hreflang="{lang}"'+(' aria-current="page"' if c==code and not root else '')+f'>{name}</a>' for c,lang,name in [('zh','zh-CN','中文'),('en','en','EN'),('ja','ja','日本語')])
 hreflang=''.join(f'<link rel="alternate" hreflang="{x["lang"]}" href="{DOMAIN}/{x["code"]}/">\n' for x in translations)+f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}/">'
 theme=''.join(f'<article class="theme"><div class="number">0{n}</div><h3>{E(h)}</h3><p>{E(d)}</p></article>' for n,(h,d) in enumerate(t["themes"],1))
 papers=''.join(f'<article class="paper"><p class="citation">{E(j)}</p><h3>{E(title[i])}</h3><p>{E(desc[i])}</p>{a(url,t["paperlink"])}</article>' for j,url,title,desc in paper)
 profiles=''.join(a(u,n) for n,u in links)
 paths=''.join(f'<article class="path{" care" if n==0 else ""}"><span class="tag">{E(tag)}</span><h3>{E(h)}</h3><p>{E(d)}</p>{a(u,label)}</article>' for n,(tag,h,d,label,u) in enumerate(t["paths"]))
 langcards='<div class="lang-grid" aria-label="Choose language">'+''.join(f'<a href="/{c}/" lang="{lang}"><strong>{name}</strong><span>{label} →</span></a>' for c,lang,name,label in [('zh','zh-CN','中文','进入中文主站'),('en','en','English','Enter English site'),('ja','ja','日本語','日本語サイトへ')])+'</div>' if root else ""
 title=t['name']+" | MaP Academia – "+t['hero']
 schema={"@context":"https://schema.org","@type":"WebPage","name":title,"url":DOMAIN+p,"description":t["desc"],"inLanguage":t["lang"],"about":{"@type":"Person","name":t["name"].replace("Dr ","").replace(" 博士",""),"jobTitle":t["role"],"sameAs":[u for _,u in links]}}
 return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(t["desc"],quote=True)}">
<link rel="canonical" href="{DOMAIN}{p}">
{hreflang}
<meta property="og:type" content="website"><meta property="og:title" content="{E(title,quote=True)}"><meta property="og:description" content="{E(t["desc"],quote=True)}"><meta property="og:url" content="{DOMAIN}{p}"><meta property="og:image" content="{DOMAIN}/assets/map-logo-nobg.png">
<meta name="twitter:card" content="summary">
<link rel="icon" href="/assets/map-logo-nobg.png"><link rel="stylesheet" href="/assets/portfolio.css">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False).replace("<","\\u003c")}</script>
</head><body>
<a class="skip" href="#main">{"跳至正文" if code=="zh" else ("本文へ移動" if code=="ja" else "Skip to content")}</a>
<div class="wrap">
<header class="site-nav"><a class="brand" href="/{code}/"><img src="/assets/map-logo-nobg.png" alt="" width="46" height="46"><span><strong>MaP Academia</strong><small>{"心图 · 研究室" if code=="zh" else "Research · Education · Practice"}</small></span></a>
<nav class="primary" aria-label="{t["hero"]}">{a("#research",t["research"])}{a("#media",t["media"])}{a("#education",t["education"])}{a("#about",t["about"])}{a(CARE,t["care"])}</nav>
<nav class="langs" aria-label="Language">{language}</nav></header>
<main id="main">
<section class="hero">
<div><p class="overline">{t["sub"]}</p><h1>{t["title"]}</h1><p class="lead">{t["desc"]}</p><p class="name"><strong>{t["name"]}</strong>{t["role"]}</p><div class="actions">{a("#research",t["read"]+" ↓","btn")}{a(CARE,t["visit"]+" ↗","btn secondary")}</div></div>
{svg(t)}
</section>{langcards}
<section class="block" id="research"><div class="section-head"><div><p class="overline">01 / {t["research"]}</p><h2>{t["question"]}</h2></div><p>{t["questionlead"]}</p></div><div class="themes">{theme}</div></section>
<section class="block" id="publications"><div class="section-head"><div><p class="overline">02 / {t["research"]}</p><h2>{t["selected"]}</h2></div><p>{t["selectedlead"]}</p></div><div class="papers">{papers}</div><nav class="profiles" aria-label="{t["research"]}">{profiles}</nav></section>
<section class="block" id="media"><div class="feature"><div><p class="overline">{t["mediahead"]}</p><h2>{t["mediatitle"]}</h2><p>{t["mediatext"]}</p></div><div class="aside"><p><strong>{t["medialabel"]}</strong></p>{a("https://medicalxpress.com/news/2026-12-inflammation-depression-cardiovascular-disease.html",t["mediacta"],"btn")}</div></div></section>
<section class="block" id="education"><div class="section-head"><div><p class="overline">03 / {t["education"]}</p><h2>{t["pathhead"]}</h2></div><p>{t["pathlead"]}</p></div><div class="paths">{paths}</div></section>
<section class="block" id="about"><div class="section-head"><div><p class="overline">04 / {t["about"]}</p><h2>{t["biohead"]}</h2></div><p>{t["bio"]}</p></div><nav class="profiles" aria-label="{t["other"]}">{profiles}{a(f"/{code}/essays.html",t["essay"])}{a(f"/{code}/contact.html",t["contact"])}</nav></section>
</main>
<footer class="footer"><p>© MaP Academia · {t["footer"]}</p><nav aria-label="Language"><a href="/">MaP</a>{language}</nav></footer>
</div></body></html>'''
for t in translations:
 (base/t["code"]/"index.html").write_text(page(t),encoding="utf-8")
(base/"index.html").write_text(page(translations[0],True),encoding="utf-8")
(base/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://mapacademia.com/sitemap.xml\n")
urls=['/','/en/','/zh/','/ja/','/zh/education/','/zh/education/neurobiology-of-early-adversity.html']
(base/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f"  <url><loc>{DOMAIN}{u}</loc></url>\n" for u in urls)+'</urlset>\n')
