from html import escape
from pathlib import Path
from urllib.parse import quote
import json

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'dist'
catalog = json.loads((ROOT / 'src/catalog.json').read_text())
services = catalog['services']
products = catalog['products']
photos = {'maritimos':'vessel','submarinos':'rov','pocos':'wells','integridade':'integrity','epc':'epc','instalacoes':'facility','valvulas':'valves','tubagens':'steel','ferramentas':'tooling','rovs':'rov'}
en_services = dict(zip([s['slug'] for s in services], ['marine','subsea','well-intervention','asset-integrity','construction-epc','facilities']))
icons = {
 'chevron':'<path d="m9 5 7 7-7 7"/>','down':'<path d="m6 9 6 6 6-6"/>',
 'globe':'<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/>',
 'pin':'<path d="M19 10c0 5-7 11-7 11S5 15 5 10a7 7 0 1 1 14 0Z"/><circle cx="12" cy="10" r="2.2"/>',
 'services':'<rect x="3.5" y="3.5" width="6" height="6" rx=".6"/><rect x="14.5" y="3.5" width="6" height="6" rx=".6"/><rect x="3.5" y="14.5" width="6" height="6" rx=".6"/><rect x="14.5" y="14.5" width="6" height="6" rx=".6"/>',
 'menu':'<path d="M3 6h18M3 12h18M3 18h18"/>',
 'close':'<path d="m5 5 14 14m0-14L5 19"/>',
 'phone':'<path d="M6 3h3l2 5-2 2a14 14 0 0 0 5 5l2-2 5 2v3a2 2 0 0 1-2 2C10 20 4 14 3 5a2 2 0 0 1 3-2Z"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
 'compass':'<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2.1 4.9-4.9 2.1 2.1-4.9Z"/>',
 'plus':'<path d="M5 12h14m-7-7v14"/>',
 'maritimos':'<path d="M3 14l9-3 9 3-2 5M5 19l-2-5m4-1.4V7h10v5.6M10 7V4h4v3M2 20q2 2 4 0 2 2 4 0 2 2 4 0 2 2 4 0 2 2 4 0"/>',
 'submarinos':'<path d="M7 12h10l2 4H5l2-4ZM12 12V6m-4-2h8M4 18c3 2 5-2 8 0s5-2 8 0M4 21c3 2 5-2 8 0s5-2 8 0"/>',
 'pocos':'<path d="m6 20 4-15h4l4 15M8 13h8M7 16h10M4 20h16M9 8h6m-6 4 6-3m-6 7 7-3"/>',
 'integridade':'<path d="m12 3 8 3v5c0 5-4 8-8 10-4-2-8-5-8-10V6l8-3Z"/><path d="m8 12 3 3 5-6"/>',
 'epc':'<path d="M2 20h20M5 20V8l8-5 8 5H5m4-2v14m0-8 4-4m3 0v7l2 1 2-2"/>',
 'instalacoes':'<path d="M3 20V9l7 4V8l7 4V4h3l1 16H3Zm3-3h2m4 0h2m3 0h2"/>'
}
def icon(name, size=20):
 return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">{icons[name]}</svg>'
def txt(pt,en): return pt if lang=='pt' else en
def url(page='', locale=None):
 l=locale or lang
 if l=='pt': return '/' + (page+'/' if page else '')
 root='/en/'
 seg={'empresa':'company','servicos':'services','equipamentos':'equipment','contactos':'contact'}
 if not page: return root
 parts=page.split('/')
 path=seg[parts[0]]
 if len(parts)>1:path+='/'+en_services[parts[1]]
 return root+path+'/'
def photo(name, css='', eager=False, alt=''):
 return f'<img class="{css}" src="/assets/{name}.webp" alt="{escape(alt)}" loading="{"eager" if eager else "lazy"}" decoding="async">'
def kicker(label): return f'<div class="kicker"><i></i>{label}</div>'
def button(href,label,theme='ink',glyph=''):
 return f'<a href="{href}" class="button {theme}">{icon(glyph,17) if glyph else ""}{label}</a>'
def header(page):
 this=page.split('/')[0]
 nav=[('',txt('Início','Home')),('empresa',txt('Empresa','Company')),('servicos',txt('Serviços','Services')),('equipamentos',txt('Equipamentos','Equipment')),('#sectores',txt('Sectores','Industries'))]
 def navitem(p,n):
  active=' aria-current="page"' if p==this else ''
  href=(url()+p) if p.startswith('#') else url(p)
  return f'<a href="{href}"{active}>{n}</a>'
 links=''.join(navitem(p,n) for p,n in nav)
 langlinks=''.join(f'<a href="{url(page,l)}" lang="{l}" hreflang="{l}"' + (' aria-current="true"' if l==lang else '') + f'>{n}</a>' for l,n in [('pt','Português'),('en','English')])
 contact=button(url('contactos'),txt('Contactos','Contact us'))
 return f'''<a class="skip" href="#conteudo">{txt('Saltar para o conteúdo','Skip to content')}</a>
 <header class="head"><div class="shell head-in"><a class="brand" href="{url()}" aria-label="PAPAOC — {txt('Início','Home')}">{photo('logo',eager=True,alt='PAPAOC Investiment')}</a>
 <nav class="desktop-nav" aria-label="{txt('Navegação principal','Main navigation')}">{links}</nav>
 <div class="nav-actions"><details class="language"><summary aria-label="{txt('Idioma, português','Language, English')}">{icon('globe',17)} <span>{lang.upper()}</span>{icon('down',12)}</summary><div class="lang-list">{langlinks}</div></details>{contact}
 <details class="mob-nav"><summary aria-label="Menu">{icon('menu',24)}</summary><nav aria-label="{txt('Menu móvel','Mobile menu')}">{links}{navitem('contactos',txt('Contactos','Contact us'))}</nav></details></div></div></header>'''
def footer():
 cols=''.join(f'<a href="{url(p)}">{n}</a>' for p,n in [('empresa',txt('Empresa','Company')),('servicos',txt('Serviços','Services')),('equipamentos',txt('Equipamentos','Equipment')),('contactos',txt('Contactos','Contact us'))])
 return f'''<footer><div class="shell foot-top"><a href="{url()}" class="brand">{photo('logo-white',alt='PAPAOC Investiment')}</a><nav aria-label="{txt('Rodapé','Footer')}">{cols}</nav><span class="place">{icon('pin',16)} Luanda, Angola</span></div><div class="shell foot-bottom"><span>© 2026 PAPAOC Investimentos – Prestação de Serviços</span><span>NIF 5000636865</span></div></footer>'''
def page_out(page,title,desc,body,home=False):
 p=url(page).strip('/')
 folder=OUT/p
 folder.mkdir(parents=True,exist_ok=True)
 alternates=''.join(f'<link rel="alternate" hreflang="{l}" href="https://papaoc.ao{url(page,l)}">' for l in ['pt','en'])
 preload='<link rel="preload" as="image" href="/assets/hero.webp">' if home else ''
 head=f'''<!doctype html><html lang="{txt('pt-AO','en')}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#09232c"><title>{escape(title)} | PAPAOC Investimentos</title><meta name="description" content="{escape(desc)}"><link rel="canonical" href="https://papaoc.ao{url(page)}">{alternates}<link rel="icon" href="/assets/favicon.png"><link rel="stylesheet" href="/assets/site.css">{preload}<script src="/assets/site.js" defer></script></head>'''
 (folder/'index.html').write_text(head+f'<body>{header(page)}<main id="conteudo">{body}</main>{footer()}</body></html>')
def service_card(s):
 data=s[lang];sl=s['slug']
 return f'''<a class="service-card" href="{url('servicos/'+sl)}"><div class="card-image">{photo(photos[sl])}</div><div class="card-info"><div class="service-icon">{icon(sl,25)}</div><h3>{data['title']}</h3><p>{data['summary']}</p><span class="read">{txt('Conhecer o serviço','Explore service')}</span></div></a>'''
def contact_band():
 return f'''<section class="contact-band"><div class="shell band-in"><div>{kicker(txt('FALE CONNOSCO','CONTACT OUR TEAM'))}<h2>{txt('Que projecto tem em mãos?','What are you working on?')}</h2></div>{button(url('contactos'),txt('Contactar a equipa','Contact our team'),'ink','mail')}</div></section>'''
def homepage():
 slides=[
 ('hero',txt('Energia e indústria','Energy and industry'),txt('Soluções integradas<br>em terra e no mar.','Integrated solutions<br>on land and at sea.'),txt('Engenharia, operações marítimas e serviços submarinos para a indústria de energia em Angola.','Engineering, marine operations and subsea services for the energy industry in Angola.'),('#servicos',txt('Explorar serviços','Explore services'),'services'),(url('empresa'),txt('A nossa empresa','Our company'))),
 ('rov',txt('Operações submarinas','Subsea operations'),txt('Intervenção abaixo<br>da superfície.','Working beneath<br>the surface.'),txt('Inspecção, reparação e manutenção de equipamentos submarinos ao longo da vida do campo.','Inspection, repair and maintenance of subsea equipment throughout the life of the field.'),(url('servicos/submarinos'),txt('Serviços submarinos','Subsea services'),'submarinos'),(url('contactos'),txt('Falar com a equipa','Talk to our team'))),
 ('epc',txt('Engenharia industrial','Industrial engineering'),txt('Da engenharia<br>à construção.','From engineering<br>to construction.'),txt('Engenharia, aprovisionamento e construção a partir dos requisitos de cada projecto industrial.','Engineering, procurement and construction built around each industrial project’s requirements.'),(url('servicos/epc'),txt('Construção e EPC','Construction and EPC'),'epc'),(url('equipamentos'),txt('Ver equipamentos','View equipment')))
 ]
 frames=''
 for idx,(im,k,h,p,main,second) in enumerate(slides):
  tag='h1' if idx==0 else 'h2'
  frames+=f'''<div class="hero-frame" data-slide="{idx}"{"" if idx==0 else " hidden"}>{photo(im,'hero-img',idx==0)}<div class="shade"></div><div class="shell hero-content">{kicker(k)}<{tag}>{h}</{tag}><p>{p}</p><div class="button-row">{button(main[0],main[1],'gold',main[2])}{button(second[0],second[1],'glass')}</div></div></div>'''
 hero=f'''<section class="hero" aria-label="{txt('Destaques','Highlights')}">{frames}<div class="hero-bottom shell"><span class="place">{icon('pin',16)} Luanda, Angola</span><div class="slider-nav"><span class="slide-n" aria-live="polite">01</span><span class="slide-track"><i></i></span><span class="slide-total">03</span><button class="circle prev" aria-label="{txt('Destaque anterior','Previous highlight')}">{icon('chevron',18)}</button><button class="circle next" aria-label="{txt('Destaque seguinte','Next highlight')}">{icon('chevron',18)}</button></div></div></section>'''
 cards=''.join(service_card(s) for s in services[:3])
 offer=f'''<section class="section shell" id="servicos"><div class="section-header"><div>{kicker(txt('O que fazemos','What we do'))}<h2>{txt('Áreas de actuação','Our services')}</h2></div><a class="text-link" href="{url('servicos')}">{txt('Ver todos os serviços','View all services')} {icon('services',15)}</a></div><div class="cards">{cards}</div></section>'''
 equip=f'''<section class="equip-feature"><div class="equip-image">{photo('steel')}</div><div class="equip-copy">{kicker(txt('Equipamentos industriais','Industrial equipment'))}<h2>{txt('Materiais à medida<br>do projecto.','Materials for your<br>project.')}</h2><p>{txt('Válvulas, tubagens, ferramentas e ROVs. Seleccionamos os equipamentos a partir das especificações técnicas da sua operação.','Valves, piping, tooling and ROVs. We source equipment against the technical specifications of your operation.')}</p>{button(url('equipamentos'),txt('Explorar equipamentos','Explore equipment'),'gold')}</div></section>'''
 return hero+offer+equip+sector_section()+contact_band()
def sector_section():
 data=[
  (txt('Petróleo e gás','Oil and gas'),'wells',txt('Apoio marítimo, intervenção em poços e manutenção de activos em terra e no mar.','Marine support, well intervention and asset maintenance onshore and offshore.')),
  (txt('Química e petroquímica','Chemical and petrochemical'),'chemical',txt('Válvulas, tubagens e acessórios para redes de processo e manutenção de instalações.','Valves, piping and fittings for process systems and plant maintenance.')),
  (txt('Energia','Energy'),'energy',txt('Aprovisionamento industrial e apoio à manutenção de instalações de energia.','Industrial procurement and maintenance support for energy facilities.')),
  (txt('Aeroespacial','Aerospace'),'aerospace',txt('Fornecimento de materiais e ferramentas segundo as especificações de cada instalação.','Materials and tooling sourced to the specifications of each facility.')),
  (txt('Pasta e papel','Pulp and paper'),'facility',txt('Tubagens, válvulas e componentes para linhas de processo e utilidades industriais.','Piping, valves and components for process lines and industrial utilities.'))]
 rows='';panels=''
 for i,(title,im,desc) in enumerate(data):
  rows+=f'<button type="button" class="sector-btn" id="tab-{i}" role="tab" aria-selected="{str(i==0).lower()}" aria-controls="sector-{i}" tabindex="{0 if i==0 else -1}">{title}{icon("chevron",18)}</button>'
  panels+=f'<div role="tabpanel" aria-labelledby="tab-{i}" id="sector-{i}" class="sector-visual" tabindex="0"{"" if i==0 else " hidden"}>{photo(im)}<div class="sector-caption"><h3>{title}</h3><p>{desc}</p></div></div>'
 return f'''<section class="section shell industries" id="sectores"><div>{kicker(txt('Sectores','Industries'))}<h2>{txt('Indústrias que servimos','Industries we serve')}</h2><div role="tablist" aria-orientation="vertical" aria-label="{txt('Sectores','Industries')}" class="sector-list">{rows}</div></div><div>{panels}</div></section>'''
def inner_head(k,title,desc,im=None):
 return f'''<section class="inner-head{' illustrated' if im else ''}">{(photo(im,'inner-img',True)+'<div class="inner-shade"></div>') if im else ''}<div class="shell inner-copy">{kicker(k)}<h1>{title}</h1><p>{desc}</p></div></section>'''
def all_services():
 title=txt('Serviços','Services')
 desc=txt('Do afretamento de embarcações à manutenção de instalações, consulte o âmbito técnico de cada serviço.','From vessel chartering to facilities maintenance, explore the technical scope of each service.')
 return inner_head(txt('O que fazemos','What we do'),txt('Os nossos serviços','Our services'),desc,'hero')+'<section class="section shell"><div class="cards">'+''.join(service_card(s) for s in services)+'</div></section>'+contact_band()
def service_detail(s):
 d=s[lang]; sl=s['slug']
 inn=inner_head(txt('Serviços','Services'),d['title'],d['summary'],photos[sl])
 details=''.join(f'<article><h3>{i["title"]}</h3><p>{i["text"]}</p></article>' for i in d['items'])
 link=button(url('contactos')+'?area='+sl,txt('Consultar a equipa','Contact the team'),'ink','mail')
 other=''.join(f'<a href="{url("servicos/"+v["slug"])}">{v[lang]["title"]}{icon("chevron",15)}</a>' for v in services if v!=s)
 return inn+f'''<div class="section shell detail-layout"><section>{kicker(txt('Âmbito técnico','Technical scope'))}<h2>{txt('O que fazemos','What we do')}</h2><p class="lead">{d['intro']}</p><div class="scope">{details}</div>{link}</section><aside><h3>{txt('Outros serviços','Other services')}</h3>{other}</aside></div>'''
def equipment():
 desc=txt('Consulte as famílias de produtos e os dados técnicos que pode partilhar com a nossa equipa para pedir uma proposta.','Explore the product families and the technical information to share with our team when requesting a quotation.')
 inn=inner_head(txt('Fornecimento industrial','Industrial supply'),txt('Produtos e equipamentos','Products and equipment'),desc,'steel')
 families=''
 for v in products:
  d=v[lang];sl=v['slug'];listing=''.join(f'<li>{i}</li>' for i in d['items'])
  h=txt('Dados para consulta','Information for enquiries') if sl in ['ferramentas','rovs'] else txt('Gama de fornecimento','Product range')
  families+=f'''<article class="family" id="{sl}"><div class="family-img {sl}">{photo(photos[sl])}</div><div><h2>{d['title']}</h2><p>{d['summary']}</p><h3>{h}</h3><ul>{listing}</ul><a class="text-link" href="{url('contactos')}?area={sl}">{txt('Pedir uma proposta','Request a quotation')} {icon('mail',16)}</a></div></article>'''
 return inn+f'<section class="section shell families">{families}</section>'
def partner_section():
 partners=[('parlym','Parlym'),('oceaneering','Oceaneering'),('penguin','Penguin'),('norwep','Norwegian Energy Partners'),('buhlmann','Buhlmann'),('vortex','Vortex Offshore'),('icarus','Icarus')]
 images=''.join(f'<li>{photo("partner-"+asset,alt=name)}</li>' for asset,name in partners)
 return f'<section class="section shell partners"><h2>{txt("Os nossos parceiros","Our partners")}</h2><ul>{images}</ul></section>'
def company():
 description=txt('Fundada em 2020, a PAPAOC Investimentos – Prestação de Serviços é uma empresa angolana com sede na Ingombota, em Luanda.','Founded in 2020, PAPAOC Investimentos – Prestação de Serviços is an Angolan company based in Ingombota, Luanda.')
 inn=inner_head(txt('A nossa empresa','Our company'),txt('A PAPAOC','About PAPAOC'),description,'luanda')
 values=[(txt('O cliente','Our customers'),txt('O sucesso do nosso trabalho mede-se pelas expectativas de quem nos confia uma operação.','We measure our work against the expectations of the people who entrust an operation to us.')),
 (txt('Aprendizagem','Learning'),txt('Aprendemos com a experiência e adaptamos os métodos à exigência do projecto.','We learn from experience and adapt our methods to the demands of each project.')),
 (txt('Liderança','Leadership'),txt('Desenvolvemos pessoas para assumir responsabilidades e orientar equipas.','We develop people to take responsibility and lead teams.')),
 (txt('Resultados','Results'),txt('Acompanhamos a execução até à entrega acordada com o cliente.','We follow the work through to the delivery agreed with the client.'))]
 entries=''.join(f'<article><h3>{a}</h3><p>{b}</p></article>' for a,b in values)
 return inn+f'''<section class="section shell two-col"><div>{kicker(txt('Missão','Mission'))}<h2>{txt('Tecnologia para a energia africana','Technology for African energy')}</h2></div><div><p class="lead">{txt('A nossa missão é equipar a indústria africana de energia com tecnologia adequada aos desafios de cada operação. Reunimos engenharia, meios marítimos e aprovisionamento industrial para apoiar os nossos clientes em terra e no mar.','Our mission is to equip the African energy industry with technology suited to each operation. We bring together engineering, marine services and industrial procurement to support clients onshore and offshore.')}</p><h3>{txt('Visão','Vision')}</h3><p>{txt('Ser uma referência em serviços industriais e de energia em Angola e em África, investindo em equipamentos e tecnologia.','To become a leading industrial and energy services provider in Angola and Africa by investing in equipment and technology.')}</p></div></section><section class="muted"><div class="section shell"><h2>{txt('Os nossos valores','Our values')}</h2><div class="values">{entries}</div></div></section>'''+partner_section()+contact_band()
def contact():
 desc=txt('A equipa em Luanda recebe consultas técnicas, pedidos de cotação e propostas de colaboração.','Our Luanda team handles technical enquiries, quotation requests and partnership proposals.')
 options=''.join(f'<option value="{s["slug"]}">{s[lang]["title"]}</option>' for s in services+products)
 return inner_head('PAPAOC Investimentos',txt('Contactos','Contact us'),desc)+f'''<section class="section shell contact-layout"><div><h2>{txt('Fale connosco','Get in touch')}</h2><div class="contact-line">{icon('mail',22)}<div><h3>Email</h3><a href="mailto:geral@papaoc.ao">geral@papaoc.ao</a></div></div><div class="contact-line">{icon('mail',22)}<div><h3>{txt('Vendas','Sales')}</h3><a href="mailto:sales@papaoc.ao">sales@papaoc.ao</a></div></div><div class="contact-line">{icon('phone',22)}<div><h3>{txt('Telefone','Telephone')}</h3><a href="tel:+244923766720">+244 923 766 720</a></div></div><div class="contact-line">{icon('pin',22)}<div><h3>{txt('Sede','Head office')}</h3><address>Avenida 1.º Congresso do MPLA,<br>{txt('Edifício 82, 1.º andar, apartamento 2,','Building 82, 1st floor, apartment 2,')}<br>Ingombota, Luanda, Angola</address></div></div></div><form class="enquiry"><h2>{txt('Prepare a sua consulta','Prepare your enquiry')}</h2><p>{txt('Escolha o assunto e abra o pedido na sua aplicação de email para o rever e enviar.','Choose a subject and open the request in your email app to review and send it.')}</p><label for="area">{txt('Assunto','Subject')}</label><select id="area"><option value="geral">{txt('Consulta geral','General enquiry')}</option>{options}</select><label for="mensagem">{txt('Mensagem','Message')}</label><textarea id="mensagem" required rows="4" placeholder="{txt('Descreva o seu projecto ou os equipamentos de que precisa.','Describe your project or the equipment you need.')}"></textarea><button class="button ink" type="submit">{icon('mail',17)}{txt('Abrir no email','Open in email')}</button><p class="form-state" role="status" hidden></p></form></section>'''
for lang in ['pt','en']:
 page_out('',txt('Energia e serviços industriais em Angola','Energy and industrial services in Angola'),txt('Operações marítimas, engenharia, serviços submarinos e equipamentos industriais da PAPAOC em Angola.','Marine operations, engineering, subsea services and industrial equipment from PAPAOC in Angola.'),homepage(),True)
 for pg,title,fn in [('empresa',txt('Empresa','Company'),company),('servicos',txt('Serviços','Services'),all_services),('equipamentos',txt('Equipamentos','Equipment'),equipment),('contactos',txt('Contactos','Contact us'),contact)]:
  page_out(pg,title,title+' · PAPAOC Investimentos · Luanda, Angola',fn())
 for s in services: page_out('servicos/'+s['slug'],s[lang]['title'],s[lang]['summary'],service_detail(s))
