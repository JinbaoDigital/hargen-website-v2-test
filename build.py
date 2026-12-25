from pathlib import Path
import os
os.chdir(Path(__file__).parent)

def t(s):
    return s.split('~')[-1 if en else 0]

def link(path, label, cls=''):
    page, sep, anchor = path.partition('#')
    return f'<a class="{cls}" href="{page}{suffix}.html{sep}{anchor}">{t(label)}</a>'

def section(title, body, id='', cls=''):
    return f'<section id="{id}" class="{cls}"><div class="wrap"><h2>{t(title)}</h2>{body}</div></section>'

def lines(items):
    return ''.join(link(p,l,'line') for p,l in items)

nav=[('science','科研~Research'),('products','产品~Products'),('care','照护~Care'),('about','关于~About'),('contact','联系我们~Contact')]
clinic=('contact#clinic','医疗机构合作~Clinical partnerships')
personal=('contact#personal','个人咨询与预约~Patient enquiries')
media=('contact#media','媒体与招聘~Press and careers')
flow=('care','治疗流程~Care pathway')
book=('contact#personal','预约评估~Book an assessment')
buy=('contact','马上购买~How to buy')
address='深圳市南山区高新南九道深圳湾科技生态园 6 栋 1101~1101, Building 6, Shenzhen Bay Eco-Tech Park, Gaoxin South 9th Road, Nanshan, Shenzhen'
email='<a href="mailto:info@hargenbio.com">info@hargenbio.com</a>'
phone='<a href="tel:+8615012729957">150 1272 9957</a>'
notice='本网站内容仅供医学信息参考，不构成诊疗建议。肠菌移植属医疗技术，须由执业医师评估后在医疗机构实施。~This website provides general medical information only. It does not offer personal medical advice. Faecal microbiota transplantation (FMT) requires assessment by a licensed physician and must take place in a medical institution.'
def footer():
    heads=nav[:4]+[('contact','联系~Contact')]
    groups=[
    [('science#methods','我们的方法~Methods'),('science#history','FMT 知识库~FMT history')],
    [('products#fmt','医用端~Clinical'),('products#market','市场端~Consumer'),('products#access','如何取得~Access')],
    [flow,('care#faq','常见问题~FAQ'),('index#space','和隽空间~Our space')],
    [('about#story','和而微变~Our story'),('about#values','理念~Principles'),('about#social','社会责任~Social responsibility')],
    [clinic,('contact#personal','个人咨询~Patient enquiries'),media]]
    columns=''.join('<div>'+link(*item)+''.join(link(*a) for a in group)+'</div>' for item,group in zip(heads,groups))
    legal=''.join(link('legal#'+k,v) for k,v in [('privacy','隐私政策~Privacy'),('terms','使用条款~Terms'),('medical','医疗信息声明~Medical disclaimer')])
    socials=''.join(f'<span>{t(a)}</span>' for a in ['关注我们~Follow us','小红书~Xiaohongshu','微信~WeChat','抖音~Douyin'])
    return f'''<footer><div class="wrap"><div class="brand"><a href="index{suffix}.html"><img src="assets/logofull-white.svg" alt="Hargen Biotech"></a><div>{t('和隽生物科技（深圳）有限公司~Hargen Biotech (Shenzhen) Co., Ltd.')}<br>{t(address)}<br>{phone}　<a href="tel:+8613902200289">139 0220 0289</a><br>{email}</div></div>
    <div class="columns">{columns}</div><div class="socials">{socials}</div>
    <div class="fine"><span>2026 Hargen Biotech Ltd.</span>{legal}<a href="https://beian.miit.gov.cn/">粤ICP备10214630号</a></div><div>{t(notice)}</div></div></footer>'''

def page(name,title,body,hero=0):
    title=t(title)
    lang='en' if en else 'zh-CN'
    alt=name+('' if en else '-en')+'.html'
    head=f'''<header><div class="wrap"><a href="index{suffix}.html"><img src="assets/logo-text-white.svg" alt="Hargen Biotech"></a>
    <button class="toggle" aria-expanded="false" aria-controls="nav" aria-label="{t('菜单~Menu')}"><i></i><i></i></button>
    <nav id="nav">{''.join(link(*a) for a in nav[:4])}<a class="lang" href="{alt}">{t('中　<span>EN</span>~<span>中</span>　EN')}</a>{link(*nav[4],'line')}</nav></div></header>'''
    if hero:
        body=f'<div class="hero hero{hero}"><picture><source media="(max-width:760px)" srcset="assets/hero{hero}-m.webp"><img src="assets/hero{hero}.webp" alt=""></picture><div class="wrap"><h1>{title}</h1></div></div>'+body
    Path(name+suffix+'.html').write_text(f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · HARGEN BIOTECH</title>
<link rel="icon" href="assets/mark.svg"><link rel="stylesheet" href="style.css"><script defer src="site.js"></script></head>
<body class="{name}">{head}<main>{body}</main>{footer()}</body></html>''')

steps=['评估~Assessment','方案~Planning','治疗~Treatment','随访~Follow-up']
def home():
    intro=''.join(f'<picture><source media="(max-aspect-ratio:4/5)" srcset="assets/intro{i}-m.webp"><img src="assets/intro{i}.webp" alt=""></picture>' for i in range(1,4))
    actions=lines([book,buy,clinic,flow])
    body=f'''<div class="sky"><div class="opening" aria-hidden="true">{intro}<div class="logo"><img class="he" src="assets/logo-he.svg" alt=""><img class="kou" src="assets/logo-kou.svg" alt=""><b></b></div></div>
    <div class="wrap"><div class="slogan"><h1>{t('和而微变~Change begins within')}</h1><p>{t('为您提供专业可靠的健康解决方案~Professional, reliable health solutions')}</p></div>
    <div class="lead"><div><h2>{t('医用级肠菌移植，在深圳制备~Medical-grade FMT, prepared in Shenzhen')}</h2><p>{t('菌液与活菌胶囊，供医疗机构使用。<br>供体经 268 项医学检查，<br>每批次测序质控，−80°C 冷链。~FMT liquid and capsules for medical institutions.<br>Each donor undergoes 268 medical checks.<br>We sequence every batch and maintain a −80°C cold chain.')}</p></div><div class="actions">{actions}</div></div></div></div>'''
    stats=[('268','项供体医学检查~donor checks'),('13','份供体评估问卷~questionnaires'),('7','项专利~patent applications'),('−80<span>°C</span>','储存与冷链~storage and transport'),('30','天治疗后复检~days to follow-up')]
    body+='<div class="stats"><div class="wrap">'+''.join(f'<div><strong>{v}</strong>{t(l)}</div>' for v,l in stats)+'</div></div>'
    nodes=[('健康供体~Healthy donors','268 项医学检查~268 medical checks'),('厌氧制备~Anaerobic preparation','离体即隔氧~Protected from oxygen on collection'),('批次质控~Quality checks','致病菌、细胞计数、16S~Pathogen testing, cell counts and 16S sequencing'),('−80°C 储存~−80°C storage','有效期 12 个月~12-month shelf life'),('干冰冷链~Dry ice transport','双人核对~Two-person check'),('临床使用~Clinical use','复温不超过 38°C~Warmed to no more than 38°C')]
    points=[(250,28),(425,128),(600,128),(775,428),(950,428),(1125,28)]
    chart='<svg class="plot" viewBox="0 0 1375 455" aria-hidden="true">'+''.join(f'<path class="{"edge" if y in (28,428) else "rule"}" d="M0 {y}H1375"/>' for y in range(28,429,100))+'<text class="axis" y="18">37°C</text><text class="axis" y="417">−80°C</text><polyline pathLength="1" points="'+' '.join(f'{x},{y}' for x,y in points)+'"/>'+''.join(f'<g style="--i:{i}"><circle cx="{x}" cy="{y}" r="14.5"/><text x="{x}" y="{y}">{i+1}</text></g>' for i,(x,y) in enumerate(points))+'</svg>'
    body+=section('活性路径 <span>从供体到临床</span>~Microbial viability <span>from donor to clinic</span>',chart+'<div class="nodes">'+''.join(f'<div><b>{i+1}</b><h3>{t(a)}</h3><small>{t(b)}</small></div>' for i,(a,b) in enumerate(nodes))+'</div>','path','path')
    notes=['量表、粪便测序、<br class="d">病史。~Questionnaires, stool sequencing and medical history.','临床团队决定疗程、<br class="d">剂量与途径。~The team determines the treatment schedule, dose and delivery route.','在医疗机构内由<br class="d">医师实施。~A physician carries out treatment at a medical institution.','30 天复检，<br class="d">制定巩固方案。~A check-up at 30 days guides further care.']
    body+=section('服务流程 <span>四个阶段</span>~Care <span>in four stages</span>',link('care','流程与常见问题~Care and FAQs','outline')+'<div class="steps">'+''.join(f'<div><img style="--h:{[6.15,5.48,5.07,4.81][i-1]}" src="assets/icon-0{i}.svg" alt=""><h3>{i} {t(a)}</h3><p>{t(b)}</p></div>' for i,(a,b) in enumerate(zip(steps,notes),1))+'</div>','service','teal')
    ranges=['医用端菌液套装~FMT liquid kits','医用端活菌胶囊~FMT capsules','市场端活菌胶囊~Consumer capsules']
    body+=section('和隽产品~Our products',link('products','了解更多~Learn more','outline')+'<div class="ranges">'+''.join(f'<picture><source media="(max-width:760px)" srcset="assets/range{i}-m.webp"><img src="assets/range{i}.webp" alt="{t(a)}"></picture>' for i,a in enumerate(ranges,1))+'</div><div class="tabs">'+''.join(f'<button aria-pressed="{str(i==0).lower()}"><i></i>{t(a)}</button>' for i,a in enumerate(ranges))+'</div>','range','range')
    gallery=''.join(f'<img width="{[2560,1803,2560,2560,2560,2560,1656][i-1]}" height="1440" loading="lazy" src="assets/space{i}.webp" alt="{t("和隽空间~Hargen Space")} {i}">' for i in range(1,8))
    body+=section('和隽空间 <span>深圳湾科技生态园</span>~Hargen Space <span>Shenzhen Bay Eco-Tech Park</span>',f'<p>{t("评估、方案说明与随访在这里进行。~Visit us for assessments, consultations and follow-up care.")}</p><div class="track"><div>{gallery}</div><div aria-hidden="true">{gallery}</div></div>','space','space')
    body+=section('联系我们~Contact us','<div class="pair">'+lines([clinic,personal])+'</div>','contact','water')
    page('index','和隽生物~Hargen Biotech',body)

def grid(items,cols=3):
    return f'<div class="grid c{cols}">'+''.join(f'<article id="{ident}"><h3>{t(a)}</h3><p>{t(b)}</p>{extra}</article>' for ident,a,b,extra in items)+'</div>'

def table(rows):
    return '<table>'+''.join('<tr>'+''.join('<td>'+t(cell)+'</td>' for cell in row)+'</tr>' for row in rows)+'</table>'

def science():
    methods=[
    ('供体筛选~Donor screening','268','项医学检查~medical checks','供体来自高校招募的健康志愿者，先经 13 份问卷初筛，再完成医学检查后入库，并定期复检。~Healthy volunteers recruited at universities complete 13 screening questionnaires. They undergo medical checks before joining the donor bank and return for regular screening.'),
    ('菌群分析~Microbiome analysis','16S','rRNA 测序~rRNA sequencing','以 16S rRNA 测序与免疫检测评估每位供体的菌群多样性与组成。患者治疗前后使用同一套方法比对。~We use 16S rRNA sequencing and immunological tests to assess the diversity and composition of each donor’s gut microbiome. We use the same methods to compare patient samples before and after treatment.'),
    ('厌氧制备~Anaerobic <br class="d">preparation','7','项专利，2 项已授权~patent applications, 2 granted','肠道菌群多为严格厌氧菌。样本离体后即进入隔氧环境，菌液与胶囊共用同一套制备标准。~Many gut bacteria cannot tolerate oxygen. We protect samples from oxygen immediately after collection and use the same preparation standards for liquids and capsules.'),
    ('批次质控~Batch quality <br class="d">control','3','项检测后放行~checks before release','每批次放行前完成致病菌检测、细胞计数与 16S 测序。通过后分区储存于 −80°C，效期 12 个月。~Each batch undergoes pathogen testing, cell counting and 16S sequencing before release. Approved batches are stored at −80°C for up to 12 months.'),
    ('冷链与随访~Cold chain and <br class="d">follow-up','30','天，治疗后二次留样~days to repeat sampling','双人核对出库，干冰冷链配送，水浴复温不超过 38°C。治疗后约 30 天二次留样测序，比对前后数据。~Two staff members check each shipment before it leaves on dry ice. The preparation is warmed in a water bath at no more than 38°C. About 30 days after treatment, we sequence a second sample and compare the results with the first.')]
    body='<section class="wrap methods" id="methods">'+''.join(f'<div><h2>{t(a)}</h2><strong>{v}</strong><h3>{t(l)}</h3>{t(b)}</div>' for a,v,l,b in methods)+'</section>'
    tech=[('益生菌~Probiotics','补充特定活菌株~Add selected live strains'),('益生元~Prebiotics','为原有菌群提供底物~Provide nutrients for existing gut microbes'),('食药同源~Dietary approaches','通过饮食成分调节~Modify the microbiome through diet'),('抗生素~Antibiotics','清除特定菌群~Eliminate specific microbes'),('肠菌移植 FMT~FMT','整体重建菌群生态~Rebuild the microbial ecosystem'),('噬菌体鸡尾酒疗法~Phage cocktails','靶向清除特定细菌~Target specific bacteria')]
    history=[('公元 4 世纪~4th century','葛洪《肘后备急方》记载以粪清治疗食物中毒与腹泻。~In his Handbook of Prescriptions for Emergencies, Ge Hong describes the use of filtered stool liquid for food poisoning and diarrhoea.'),('1590','李时珍《本草纲目》记载粪水或发酵粪便治疗二十余种适应症。~In the Compendium of Materia Medica, Li Shizhen describes liquid and fermented stool preparations for more than twenty conditions.'),('1958','Eiseman 等首次将粪菌灌肠用于重度伪膜性肠炎。~Eiseman and colleagues first report the use of faecal enemas for severe pseudomembranous colitis.'),('2013','FMT 写入美国复发性艰难梭菌感染治疗指南。~US guidelines include FMT for recurrent C. difficile infection.'),('2022','《菌群移植标准化方法学的建立与临床应用中国专家共识》发表。~Chinese experts publish a consensus on standardisation and clinical use.'),('2023','纳入《全国医疗服务项目技术规范》。~FMT is included in national medical service specifications in China.'),('2026','国务院第 818 号令施行，常规 FMT 按成熟医疗技术管理。~State Council Order No. 818 takes effect. Routine FMT is regulated as an established medical technology.')]
    body+=section('肠菌移植的由来~The history of FMT','<h3>'+t('调节肠道菌群的主要技术~Ways to modify the gut microbiome')+'</h3>'+table(tech)+'<h3>'+t('从古代医典到医疗技术规范~From early texts to clinical standards')+'</h3>'+table(history),'history')
    page('science','科研方法~Research',body,1)

def products():
    cards=''
    for i in range(1,8):
        name=t(['肠菌移植菌液套装~FMT liquid kit','肠菌移植活菌胶囊~FMT capsules','肠菌移植活菌胶囊~FMT capsules'][(i-1)//3])
        grade=t(['基础款~Basic','标准款~Standard','定制款~Custom'][(i-1)%3 if i<7 else 2])
        category=t('医用端~Clinical use' if i<7 else '市场端~Consumer')
        ident='id="market"' if i==7 else ''
        cards+=f'''<button {ident} class="product" aria-pressed="false"><span><img src="assets/product{i}-1.webp" alt=""><img src="assets/product{i}-2.webp" alt=""></span><small>{category}</small>{name}<i class="bar">{' · ' if en else '｜'}</i><br class="m">{grade}</button>'''
    body=section('FMT 产品~FMT products','<div class="catalog">'+cards+'</div>','fmt')
    body+=section('如何取得~How to obtain our products',grid([
    ('','医疗机构~Medical institutions','HG 系列仅供医疗机构采购，<br class="d">由执业医师开立与实施。~Only medical institutions can purchase the HG series. Licensed physicians prescribe and administer these products.',link(*clinic)),
    ('','个人~Individuals','预约和隽空间的临床评估，<br class="d">由医师说明方案与取得途径。~At your assessment at Hargen Space, a physician will explain your care plan and how to obtain the products.',link(*book)),
    ('','市场端产品~Consumer products','经授权渠道取得。~Available through authorised channels.',link(*nav[-1]))]),'access')
    page('products','和隽产品~Products',body,2)

def care():
    detail=['健康评估量表（IBS-QOL、SAS、SDS），<br class="d">粪便留样测序，临床病史。<br><br>约 30 分钟，一次留样。~Complete the IBS-QOL, SAS and SDS questionnaires, provide a stool sample for sequencing and review your medical history.<br><br>About 30 minutes, one sample.','微生态临床团队依据评估数据制定疗程、<br class="d">剂量与移植途径。<br><br>一次面谈。~The clinical team uses your assessment results to determine the treatment schedule, dose and delivery route.<br><br>One consultation.','在医疗机构内由医师实施；<br class="d">治疗前完成肠道准备。<br><br>按医嘱准备。~A physician administers treatment at a medical institution after bowel preparation.<br><br>Follow your physician’s instructions for bowel preparation.','治疗后约 30 天二次留样，<br class="d">比对前后数据，制定巩固方案。<br><br>一次留样，定期随访。~About 30 days after treatment, the team compares a second sample with the first to plan your ongoing care.<br><br>One sample and regular follow-up.']
    body=section('服务流程~Care pathway',grid([('',str(i+1)+' '+t(a),b,'') for i,(a,b) in enumerate(zip(steps,detail))],2),'process')
    # side, label, x and y of the point each leader line meets, as fractions of the 435.56 x 800.62 drawing
    routes=[('l','鼻空肠管注入~Nasojejunal tube',41,139.5),('l','口服胶囊~Oral capsules',13.5,200.5),('r','肠镜置管后注入~Tube placed by colonoscopy',289.5,437.5),('r','肠镜直接注入~Direct delivery by colonoscopy',313,577.5)]
    body+=section('肠菌移植途径~FMT delivery routes','<div class="bodymap"><img src="assets/icon-body-05.svg" alt="">'+''.join(f'<span class="{side}" style="--x:{x/435.56:.4f};--y:{y/8.0062:.2f}%"><em>{t(a)}</em></span>' for side,a,x,y in routes)+'</div>','routes')
    faq=[('肠菌移植适合哪些情况？~When is FMT considered?','适应症由医师依据指南与专家共识评估。目前证据最充分的是复发性艰难梭菌感染，其他情况需评估后决定。~A physician reviews your case using clinical guidelines and expert recommendations. Evidence is strongest for recurrent C. difficile infection. Other conditions require individual assessment.'),('哪些人不适合？~Who might not be eligible?','评估阶段的病史与检查用于排除禁忌症，是否适合由医师判断。~A physician reviews your history and test results to identify contraindications.'),('供体是谁？~Who are the donors?','供体是经 13 份问卷与 268 项医学检查筛选的健康志愿者，入库后定期复检。~Healthy volunteers complete 13 questionnaires and 268 medical checks, with regular reassessment.'),('需要多长时间？~How long does it take?','评估到首次治疗通常需要数周（含测序周期），治疗后约 30 天复检。疗程长度由医师决定。~It usually takes several weeks from assessment to first treatment, including sequencing. Your physician decides how long treatment lasts. Follow-up takes place about 30 days after treatment.'),('费用与所需文件？~What does it cost and what should I bring?','费用依方案与机构而异，面谈时书面说明。请携带既往检查报告与用药记录。~Fees vary by care plan and institution. You will receive a written breakdown at your consultation. Please bring previous test results and your medication history.')]
    body+=section('常见问题~Frequently asked questions',''.join(f'<details {"open class=on" if i==0 else ""}><summary>{t(a)}</summary><div class="answer"><p>{t(b)}</p></div></details>' for i,(a,b) in enumerate(faq)),'faq')
    body+=section('预约评估~Book an assessment',lines([personal]),'book','teal')
    page('care','照护流程~Our care',body,3)

def about():
    body=section('和隽生物成立于深圳，<br>专注肠道微生态与肠菌移植，<br>制备标准化、<br class="m">可追溯的医用级产品。<br><br>和而微变，<br>为您提供专业可靠的<br class="m">健康解决方案。~Founded in Shenzhen, Hargen Biotech specialises in the gut microbiome and faecal microbiota transplantation (FMT). We make standardised, traceable products for<br class="m"> clinical use.<br><br>Change begins within.<br>Professional, reliable<br class="m"> health solutions.','', 'story','grey')
    body+=section('理念~Our principles',grid([
    ('','按医疗技术规范制备~Clinical standards','制备、质控与储运按医疗技术规范<br class="d">执行，每批次有记录。~We follow clinical standards for preparation, quality control, storage and transport, and keep records for every batch.',''),
    ('','供体来自本土人群~Local donors','供体库在本土招募与筛选，<br class="d">菌群背景与受者更接近。~We recruit and screen local donors so that donors and recipients are more likely to have similar gut microbiomes.',''),
    ('','方案从数据开始~Individual plans','每份方案基于患者自己的量表与<br class="d">测序数据，并在随访中调整。~We use each patient’s questionnaire responses and sequencing results to plan care, then adjust the plan at follow-up.','')]),'values')
    body+=section('社会责任~Social responsibility','<h3>'+t('相信科学的力量，传递医学的温度。~We bring science and compassionate care to our community.')+'</h3>'+table([
    ('2025-10','内蒙古~Inner Mongolia','为自闭症儿童家庭开展肠道微生态科普与公益筛查。~Gut health education and free screening for families of autistic children.'),
    ('2024-10','广州~Guangzhou','联合医疗机构举办公益义诊。~Free consultations with partner institutions.'),
    ('2023-10','深圳~Shenzhen','设立公益援助名额，提供评估与长期随访。~Support for assessment and long-term follow-up.'),
    ('2023-10','深圳~Shenzhen','联动高校与科研团队开展公众教育。~Public education with universities and research teams.')]),'social')
    body+=section('合作与招聘~Partnerships and careers','<div class="pair">'+lines([clinic,media])+'</div>','jobs')
    page('about','关于和隽~About us',body,4)

def contact():
    body=grid([('clinic',clinic[1],'产品采购、临床合作、质控与供体库资料。~Product orders, clinical partnerships, quality control and information about our donor bank.',email),('personal',personal[1],'预约临床评估，咨询流程与费用。~Book a clinical assessment or ask about the process and fees.',phone),('media',media[1],'采访、合作与职位咨询。~Interviews, collaboration and open positions.',email)],2)
    body+=f'<a class="map" href="https://www.amap.com/search?query=深圳湾科技生态园6栋" target="_blank" rel="noopener"><img src="assets/map.jpg" alt="{t(address)}"></a>'
    page('contact','联系我们~Contact us','<section class="wrap">'+body+'</section>',5)
    body=section('隐私政策~Privacy','<p>'+t('本站不设在线咨询表单。电话和邮件咨询请勿发送未经要求的个人医疗资料。~This site has no online enquiry form. Please share personal medical information by phone or email only when requested.')+'</p>','privacy')
    body+=section('使用条款~Terms','<p>'+t('网站内容仅供信息参考。有关内容转载与授权，请联系和隽生物。~This site is for information only. For reproduction and licensing enquiries, contact Hargen Biotech.')+'</p>','terms')
    body+=section('医疗信息声明~Medical disclaimer','<p>'+t(notice)+'</p>','medical')
    page('legal','法律信息~Legal information',body,5)

for en in [False,True]:
    suffix='-en' if en else ''
    home()
    science()
    products()
    care()
    about()
    contact()

