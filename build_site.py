"""Build the English and Portuguese portfolio pages from one set of content."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
TCC = 'https://bdta.abcd.usp.br/directbitstream/b8545e28-1621-4d46-9c6d-a14f0fc04395/Lahr_Brian_Nicholas_Alves_Rondon.pdf'
SOBRAC = 'https://www.even3.com.br/anais/xxxi-encontro-da-sociedade-brasileira-de-acustica-sobrac-2026-704195/1543385-augmented-auditory-reality-for-noise-reduction-in-hearing-aids/'
ZVA40_DL = 'https://github.com/BrianLahr/ZVA40-Controller-releases/releases/latest'
ZVA40_SRC = 'https://github.com/BrianLahr/ZVA40-Controller'
LINKEDIN = 'https://www.linkedin.com/in/brian-nicholas-alves-rondon-lahr/?locale=en_US'
JAES_AAR_DEMO = 'https://joaocolombari.github.io/jaes-aar/'

TEXT = {
 'en': {
  'nav':['Home','Research','Projects','Publications','About'], 'lang':'Português', 'skip':'Skip to content',
  'home':{
   'eyebrow':'Brian Lahr · Electrical engineer · MSc researcher at EESC-USP',
   'title':'Engineering for sound, sensing and the real world.',
   'lead':'I study signal processing and machine learning for hearing technology, with an eye on communication, latency and hardware constraints. My work also spans microwave sensors, scientific computing and research tools.',
   'cta':'Explore my research', 'second':'See projects',
   'focus':'Current focus', 'focus_intro':'Distributed binaural speech enhancement for hearing devices.',
   'focus_body':'My MSc research compares what two devices should exchange when interaural bandwidth is limited, while evaluating speech quality and spatial information together.',
   'focus_link':'Read the research overview',
   'selected':'Selected work', 'selected_intro':'Research, published results and working demonstrations.',
   'work':[
    ('01 / HEARING TECHNOLOGY','Directional listening','An interactive companion to research on augmented auditory reality and causal binaural separation.','Explore the project','projects.html#directional'),
    ('02 / AUDIO SOFTWARE','Spectra','A live browser instrument for pitch, harmonics and time-frequency analysis. Microphone audio stays on your device.','Launch Spectra','spectra/'),
    ('03 / MICROWAVE SENSING','Bachelor’s thesis','A fabricated hairpin resonator tested for quantifying urea and KCl in water.','Read the thesis',TCC),
   ],
   'next':'Let’s connect', 'next_body':'Interested in audio, sensing or research engineering? I am open to thoughtful collaborations.', 'email':'Email me'
  },
  'research':{
   'eyebrow':'Research / current direction', 'title':'Binaural intelligence within real constraints.',
   'lead':'At EESC-USP, I research distributed speech enhancement for hearing devices. The key question is what information two devices need to exchange to improve speech while preserving spatial cues.',
   'heading':'MSc research', 'paragraphs':[
    'I compare low-rate interaural messages, including audio, hand-designed features and learned representations, under shared communication budgets and receiver architectures.',
    'The evaluation considers enhancement, spatial fidelity and transmission rate together. Causal processing, memory and latency matter because these methods are meant to inform practical hearing technology.',
    'This research is in progress. The public demonstrations below communicate the direction of the work; they do not stand in for a finished clinical or perceptual evaluation.'
   ],
   'demos':'Research demonstrations',
   'items':[
    ('Directional listening','Compare causal binaural separators and explore the attention pattern, gain and reinforcement delay in a synthetic two-speaker scene. Use headphones.','Open listening demo',JAES_AAR_DEMO),
    ('HeadTrack','A phone controls a binaural scene while a local Python companion runs a causal TCN on a PC. The web page also offers a standalone sensor preview.','Open HeadTrack','headtrack/'),
    ('Tiresias','An open-source hearing-aid development platform at USP that connects research with real-time, hardware-aware experiments.','Read the AES paper','https://aes2.org/publications/elibrary-page/?id=22897')
   ],
   'earlier':'Earlier research', 'earlier_body':'Before my current audio work, I developed physics-informed neural networks for pressure-field estimation from flow measurements, and worked on experimental sensing and research software.',
   'earlier_link':'See publications'
  },
  'projects':{
   'eyebrow':'Projects / research & engineering', 'title':'From models to measurements.',
   'lead':'A selection of public demos, research software and experimental work. Some research code and data are still under active development.',
   'cards':[
    ('directional','AUDIO RESEARCH · 2026','Directional listening','An interactive listening companion for augmented auditory reality. Compare six causal separators in a fixed scene and inspect predictions and figures from the study. Public examples use synthetic voices and MIT KEMAR responses.','Listening demo',JAES_AAR_DEMO,'Binaural audio|Web Audio|Causal inference'),
    ('headtrack','BINAURAL DSP · 2026','HeadTrack','Use a phone’s orientation to steer a two-speaker binaural scene. A local PC companion runs the trained causal network; the public page can also preview the sensor and manual yaw without that companion.','Open demo','headtrack/','Head tracking|Python|Real-time audio'),
    ('spectra','AUDIO TOOL · 2026','Spectra','A browser-based live vocal instrument with spectrogram, YIN pitch tracking, tuning in cents and harmonic analysis. Audio is processed locally in the browser.','Launch app','spectra/','STFT|YIN|Web Audio'),
    ('thesis','BACHELOR’S THESIS · 2026','Microwave fertilizer sensor','Optimized and fabricated a microstrip hairpin resonator to quantify urea and KCl in water. HFSS simulations guided the geometry; vector network analyzer measurements tested the prototype across 6.25–200 ppm. The thesis discusses repeatability and sample-positioning limits.','Read full thesis',TCC,'HFSS|VNA|Experimental sensing'),
    ('pinn','SCIENTIFIC MACHINE LEARNING','Pressure-field estimation with PINNs','Used physics-informed neural networks to estimate pressure fields from experimental velocity data in a single-phase tube-bundle flow. The work led to a peer-reviewed Physics of Fluids article.','Read article','https://doi.org/10.1063/5.0247810','PINNs|Fluid mechanics|Scientific ML'),
    ('software','RESEARCH SOFTWARE','Research data and automation','Built Python and Streamlit workflows for experimental data, cloud storage, spreadsheets and machine-learning tasks during research and development at CSense Tecnologia.','Read about the experience','about.html#experience','Python|Streamlit|Data workflows'),
    ('zva40','INSTRUMENT SOFTWARE · 2026','ZVA40 Controller','Open-source Windows application that drives a Rohde & Schwarz ZVA40 vector network analyzer in long measurements of a microwave ice sensor. It reads S11 and S21 from the same sweep, speeds up automatically when the resonance moves, logs temperature from an Arduino and replays recorded sessions with animated curves. Ships with an installer and automatic updates.','Download for Windows',ZVA40_DL,'Python|PySide6|VNA automation',[('Source code',ZVA40_SRC)]),
    ('s21','OPEN-SOURCE SOFTWARE','S21 Analyzer','A public code project for analyzing S-parameter measurements, connected to my experimental microwave-sensing work.','View repository','https://github.com/BrianLahr/s21_analyzer','Python|S-parameters|Measurements')
   ]
  },
  'publications':{
   'eyebrow':'Publications / selected writing', 'title':'Published work and thesis.',
   'lead':'Peer-reviewed articles, conference work and the complete bachelor’s thesis. Links lead to the publisher or university source.',
   'journal':'Journal articles', 'conference':'Conference work', 'thesis':'Thesis', 'media':'Research in the news',
   'items':[
    ('journal','2026 · IEEE Sensors Journal','A Microwave-Based Sensing Platform for Microplastic Detection and Quantification: A Machine Learning-Assisted Approach','Co-author · microwave sensing and machine learning for microplastics in water.','Publisher article','https://doi.org/10.1109/JSEN.2026.3666661'),
    ('journal','2025 · Physics of Fluids','Pressure field estimation of single-phase flows across a tube bundle using physics-informed neural networks','Co-author · pressure reconstruction from velocity measurements using PINNs.','Publisher article','https://doi.org/10.1063/5.0247810'),
    ('conference','2026 · SOBRAC','Augmented Auditory Reality for Noise Reduction in Hearing Aids','Co-author · head-orientation-driven hearing assistance on the Tiresias platform.','Conference paper',SOBRAC),
    ('thesis','2026 · EESC-USP','Otimização e prototipagem de um sensor de micro-ondas para quantificação de fertilizantes em água','Bachelor’s thesis · design, fabrication and experimental validation of a microwave sensor for urea and KCl in water.','Full thesis (PDF)',TCC),
    ('media','USP São Carlos','CSense and EESC-USP research collaboration','University coverage of a FAPESP-supported project on fresh-concrete sensing.','Read the article','https://saocarlos.usp.br/laboratorio-da-eesc-inicia-cooperacao-com-startup-e-iniciativa-privada-em-projeto-que-desenvolve-ferramenta-capaz-de-otimizar-o-consumo-de-cimento-nas-construcoes/')
   ]
  },
  'about':{
   'eyebrow':'About / background', 'title':'Engineer, researcher and builder.',
   'lead':'I am Brian Nicholas Alves Rondon Lahr, an electrical engineer pursuing an MSc at the University of São Paulo. I enjoy connecting mathematical models, working code and careful experiments.',
   'bio':'My current focus is speech enhancement for hearing technology. Earlier work in microwave sensing, physics-informed machine learning and research software gave me an experimental foundation across disciplines.',
   'experience':'Experience', 'education':'Education', 'contact':'Contact & profiles',
   'jobs':[
    ('2026–present','MSc researcher · EESC-USP','Distributed binaural speech enhancement, interaural communication and spatial fidelity.'),
    ('2024–2025','Researcher · CSense Tecnologia','Research software, experimental-data workflows and machine learning for a fresh-concrete sensing project.'),
    ('2022–2023','Undergraduate researcher · ICMC-USP','Physics-informed neural networks for estimating pressure fields from flow measurements.')
   ],
   'schools':[
    ('2026–present','MSc in Electrical Engineering · EESC-USP','Research in audio signal processing and hearing technology.'),
    ('2021–2026','BSc in Electrical Engineering, Electronics · EESC-USP','Bachelor’s thesis on a microwave sensor for fertilizers in water; Special Studies Certificate in Quantum Engineering.'),
    ('2024','Academic exchange · Hof University of Applied Sciences','Coursework in data science and applied deep learning in Germany.'),
    ('2018–2020','Technical degree in Industrial Automation · UNESP','Colégio Técnico Industrial de Guaratinguetá.')
   ]
  }
 },
 'pt': {
  'nav':['Início','Pesquisa','Projetos','Publicações','Sobre'], 'lang':'English', 'skip':'Pular para o conteúdo',
  'home':{
   'eyebrow':'Brian Lahr · Engenheiro eletricista · Mestrando na EESC-USP',
   'title':'Engenharia para som, sensores e o mundo real.',
   'lead':'Estudo processamento de sinais e aprendizado de máquina para tecnologias auditivas, considerando limites de comunicação, latência e hardware. Também atuo com sensores de micro-ondas, computação científica e ferramentas para pesquisa.',
   'cta':'Conheça minha pesquisa', 'second':'Veja os projetos',
   'focus':'Foco atual', 'focus_intro':'Realce distribuído de fala binaural para dispositivos auditivos.',
   'focus_body':'No mestrado, comparo o que dois dispositivos devem trocar quando a largura de banda interaural é limitada, avaliando conjuntamente a qualidade da fala e a informação espacial.',
   'focus_link':'Leia sobre a pesquisa',
   'selected':'Trabalhos em destaque', 'selected_intro':'Pesquisa, resultados publicados e demonstrações funcionais.',
   'work':[
    ('01 / TECNOLOGIA AUDITIVA','Escuta direcional','Uma demonstração interativa ligada à pesquisa em realidade auditiva aumentada e separação causal de fontes binaurais.','Explore o projeto','projects.html#directional'),
    ('02 / SOFTWARE DE ÁUDIO','Spectra','Instrumento no navegador para análise de pitch, harmônicos e tempo-frequência. O áudio do microfone fica no dispositivo.','Abrir Spectra','spectra/'),
    ('03 / SENSORES DE MICRO-ONDAS','TCC','Um ressonador hairpin fabricado e testado para quantificar ureia e KCl em água.','Leia o TCC',TCC),
   ],
   'next':'Vamos conversar', 'next_body':'Tem interesse em áudio, sensores ou engenharia de pesquisa? Estou aberto a colaborações.', 'email':'Enviar e-mail'
  },
  'research':{
   'eyebrow':'Pesquisa / direção atual', 'title':'Inteligência binaural sob restrições reais.',
   'lead':'Na EESC-USP, pesquiso o realce distribuído de fala para dispositivos auditivos. A pergunta central é quais informações dois dispositivos precisam trocar para melhorar a fala e preservar pistas espaciais.',
   'heading':'Pesquisa de mestrado', 'paragraphs':[
    'Comparo mensagens interaurais de baixa taxa, incluindo áudio, atributos projetados e representações aprendidas, sob os mesmos orçamentos de comunicação e arquiteturas de recepção.',
    'A avaliação considera realce, fidelidade espacial e taxa de transmissão em conjunto. Processamento causal, memória e latência importam para que os métodos possam informar tecnologias auditivas práticas.',
    'Esta pesquisa está em andamento. As demonstrações públicas abaixo mostram a direção do trabalho; elas não substituem uma avaliação clínica ou perceptual concluída.'
   ],
   'demos':'Demonstrações de pesquisa',
   'items':[
    ('Escuta direcional','Compare separadores binaurais causais e explore padrão de atenção, ganho e atraso de reforço em uma cena sintética com duas pessoas falando. Use fones.','Abrir demonstração',JAES_AAR_DEMO),
    ('HeadTrack','O celular controla uma cena binaural enquanto um programa local executa uma TCN causal no PC. A página também oferece uma prévia independente do sensor.','Abrir HeadTrack','headtrack/'),
    ('Tiresias','Plataforma aberta para desenvolvimento de aparelhos auditivos na USP, conectando pesquisa a experimentos em tempo real e com restrições de hardware.','Leia o artigo da AES','https://aes2.org/publications/elibrary-page/?id=22897')
   ],
   'earlier':'Pesquisa anterior', 'earlier_body':'Antes do trabalho atual com áudio, desenvolvi redes neurais informadas por física para estimar campos de pressão a partir de medições de escoamento e trabalhei com sensores experimentais e software de pesquisa.',
   'earlier_link':'Veja as publicações'
  },
  'projects':{
   'eyebrow':'Projetos / pesquisa e engenharia', 'title':'De modelos a medições.',
   'lead':'Uma seleção de demonstrações públicas, software de pesquisa e trabalho experimental. Parte do código e dos dados de pesquisa segue em desenvolvimento.',
   'cards':[
    ('directional','PESQUISA EM ÁUDIO · 2026','Escuta direcional','Demonstração interativa de realidade auditiva aumentada. Compare seis separadores causais em uma cena fixa e examine previsões e figuras do estudo. Os exemplos públicos usam vozes sintéticas e respostas MIT KEMAR.','Abrir demonstração',JAES_AAR_DEMO,'Áudio binaural|Web Audio|Inferência causal'),
    ('headtrack','DSP BINAURAL · 2026','HeadTrack','Use a orientação do celular para controlar uma cena binaural com duas fontes. Um programa local executa a rede causal no PC; a página pública também permite testar o sensor e o ângulo manualmente.','Abrir demonstração','headtrack/','Rastreamento de orientação|Python|Áudio em tempo real'),
    ('spectra','FERRAMENTA DE ÁUDIO · 2026','Spectra','Instrumento de voz no navegador com espectrograma, detecção de pitch por YIN, afinação em cents e análise harmônica. O áudio é processado localmente.','Abrir aplicativo','spectra/','STFT|YIN|Web Audio'),
    ('thesis','TCC · 2026','Sensor de micro-ondas para fertilizantes','Otimizei e fabriquei um ressonador hairpin em microfita para quantificar ureia e KCl em água. Simulações no HFSS orientaram a geometria; medições com analisador de redes testaram o protótipo entre 6,25 e 200 ppm. O TCC discute limitações de repetibilidade e posicionamento da amostra.','Leia o TCC completo',TCC,'HFSS|VNA|Sensoriamento experimental'),
    ('pinn','APRENDIZADO DE MÁQUINA CIENTÍFICO','Estimativa de pressão com PINNs','Usei redes neurais informadas por física para estimar campos de pressão a partir de dados experimentais de velocidade em escoamento por um feixe de tubos. O trabalho resultou em artigo na Physics of Fluids.','Leia o artigo','https://doi.org/10.1063/5.0247810','PINNs|Mecânica dos fluidos|ML científico'),
    ('software','SOFTWARE DE PESQUISA','Dados e automação para pesquisa','Desenvolvi fluxos em Python e Streamlit para dados experimentais, armazenamento em nuvem, planilhas e tarefas de aprendizado de máquina durante a atuação na CSense Tecnologia.','Veja a experiência','about.html#experience','Python|Streamlit|Fluxos de dados'),
    ('zva40','SOFTWARE DE INSTRUMENTAÇÃO · 2026','ZVA40 Controller','Programa de código aberto para Windows que controla o analisador de redes vetorial Rohde & Schwarz ZVA40 em medições longas de um sensor de gelo em micro-ondas. Lê S11 e S21 no mesmo sweep, acelera sozinho quando a ressonância se desloca, registra a temperatura de um Arduino e revê as sessões gravadas com animação das curvas. Tem instalador e atualização automática.','Baixar para Windows',ZVA40_DL,'Python|PySide6|Automação de VNA',[('Código-fonte',ZVA40_SRC)]),
    ('s21','SOFTWARE ABERTO','S21 Analyzer','Projeto público de código para analisar medições de parâmetros S, ligado ao meu trabalho experimental com sensores de micro-ondas.','Veja o repositório','https://github.com/BrianLahr/s21_analyzer','Python|Parâmetros S|Medições')
   ]
  },
  'publications':{
   'eyebrow':'Publicações / produção selecionada', 'title':'Trabalhos publicados e TCC.',
   'lead':'Artigos revisados por pares, trabalho em congresso e o TCC completo. Os links levam à editora ou à fonte universitária.',
   'journal':'Artigos em periódicos', 'conference':'Trabalho em congresso', 'thesis':'TCC', 'media':'Pesquisa na imprensa',
   'items':[
    ('journal','2026 · IEEE Sensors Journal','A Microwave-Based Sensing Platform for Microplastic Detection and Quantification: A Machine Learning-Assisted Approach','Coautor · sensores de micro-ondas e aprendizado de máquina para microplásticos em água.','Artigo da editora','https://doi.org/10.1109/JSEN.2026.3666661'),
    ('journal','2025 · Physics of Fluids','Pressure field estimation of single-phase flows across a tube bundle using physics-informed neural networks','Coautor · reconstrução de campos de pressão a partir de medições de velocidade com PINNs.','Artigo da editora','https://doi.org/10.1063/5.0247810'),
    ('conference','2026 · SOBRAC','Augmented Auditory Reality for Noise Reduction in Hearing Aids','Coautor · assistência auditiva guiada pela orientação da cabeça na plataforma Tiresias.','Trabalho no congresso',SOBRAC),
    ('thesis','2026 · EESC-USP','Otimização e prototipagem de um sensor de micro-ondas para quantificação de fertilizantes em água','TCC · projeto, fabricação e validação experimental de um sensor de micro-ondas para ureia e KCl em água.','TCC completo (PDF)',TCC),
    ('media','USP São Carlos','Colaboração de pesquisa CSense e EESC-USP','Notícia da universidade sobre projeto apoiado pela FAPESP para sensoriamento de concreto fresco.','Leia a notícia','https://saocarlos.usp.br/laboratorio-da-eesc-inicia-cooperacao-com-startup-e-iniciativa-privada-em-projeto-que-desenvolve-ferramenta-capaz-de-otimizar-o-consumo-de-cimento-nas-construcoes/')
   ]
  },
  'about':{
   'eyebrow':'Sobre / trajetória', 'title':'Engenheiro, pesquisador e criador.',
   'lead':'Sou Brian Nicholas Alves Rondon Lahr, engenheiro eletricista e mestrando na Universidade de São Paulo. Gosto de conectar modelos matemáticos, código funcional e experimentos cuidadosos.',
   'bio':'Meu foco atual é realce de fala para tecnologia auditiva. Trabalhos anteriores com sensores de micro-ondas, aprendizado de máquina informado por física e software de pesquisa me deram uma base experimental multidisciplinar.',
   'experience':'Experiência', 'education':'Formação', 'contact':'Contato e perfis',
   'jobs':[
    ('2026–atual','Mestrando pesquisador · EESC-USP','Realce distribuído de fala binaural, comunicação interaural e fidelidade espacial.'),
    ('2024–2025','Pesquisador · CSense Tecnologia','Software de pesquisa, fluxos de dados experimentais e aprendizado de máquina para um projeto de sensoriamento de concreto fresco.'),
    ('2022–2023','Pesquisador de iniciação científica · ICMC-USP','Redes neurais informadas por física para estimar campos de pressão a partir de medições de escoamento.')
   ],
   'schools':[
    ('2026–atual','Mestrado em Engenharia Elétrica · EESC-USP','Pesquisa em processamento de áudio e tecnologia auditiva.'),
    ('2021–2026','Graduação em Engenharia Elétrica, Eletrônica · EESC-USP','TCC sobre sensor de micro-ondas para fertilizantes em água; Certificado de Estudos Especiais em Engenharia Quântica.'),
    ('2024','Intercâmbio acadêmico · Hof University of Applied Sciences','Disciplinas de ciência de dados e aprendizado profundo aplicado na Alemanha.'),
    ('2018–2020','Curso técnico em Automação Industrial · UNESP','Colégio Técnico Industrial de Guaratinguetá.')
   ]
  }
 }
}

PAGES = ['home','research','projects','publications','about']
FILES = ['index.html','research.html','projects.html','publications.html','about.html']

def e(x): return escape(str(x), quote=True)
def url(href, lang):
    if href.startswith(('http:', 'https:', 'mailto:')): return href
    if lang == 'pt' and not href.startswith(('spectra/','headtrack/','jaes-aar/')):
        return href
    if lang == 'pt': return '../' + href
    return href
def link(label, href, lang, cls='text-link'):
    attrs = ' target="_blank" rel="noopener noreferrer"' if href.startswith('http') else ''
    return f'<a class="{cls}" href="{e(url(href,lang))}"{attrs}>{e(label)} <span aria-hidden="true">↗</span></a>'
def card(meta,title,body,label,href,lang,tags='',id='',extra=()):
    tag_html=''.join(f'<span class="tag">{e(t)}</span>' for t in tags.split('|') if t)
    links=link(label,href,lang)
    if extra:  # mais de um link (ex.: download + código-fonte)
        links='<div class="card-links">'+links+''.join(link(l,h,lang) for l,h in extra)+'</div>'
    return f'<article class="card" id="{e(id)}"><p class="meta">{e(meta)}</p><h3>{e(title)}</h3><p>{e(body)}</p><div class="tags">{tag_html}</div>{links}</article>'
def row(meta,title,body,label,href,lang):
    return f'<article class="row"><div class="meta">{e(meta)}</div><div><h3>{e(title)}</h3><p>{e(body)}</p>{link(label,href,lang)}</div></article>'
def section(title,body,content):
    return f'<section class="section"><div class="section-head"><h2>{e(title)}</h2><p>{e(body)}</p></div>{content}</section>'
def render(page,lang):
    t=TEXT[lang]; d=t[page]; prefix='../' if lang=='pt' else ''; other=FILES[PAGES.index(page)] if lang=='pt' else 'pt/'+FILES[PAGES.index(page)]
    nav=''.join(f'<a href="{f}"'+(' aria-current="page"' if p==page else '')+f'>{e(label)}</a>' for p,f,label in zip(PAGES,FILES,t['nav']))
    header=f'<a class="skip" href="#main">{e(t["skip"])}</a><header class="site-header"><nav class="wrap nav" aria-label="Main navigation"><a class="brand" href="index.html">Brian Lahr<span>.</span></a><button class="menu" type="button" aria-expanded="false" aria-controls="nav-links">Menu</button><div class="links" id="nav-links">{nav}</div><a class="lang" href="{other}" lang="{"en" if lang=="pt" else "pt-BR"}" hreflang="{"en" if lang=="pt" else "pt-BR"}">{e(t["lang"])}</a></nav></header>'
    hero=f'<section class="hero"><p class="eyebrow">{e(d["eyebrow"])}</p><h1>{e(d["title"])}</h1><p class="lead">{e(d["lead"])}</p>'
    if page=='home': hero+=f'<div class="actions">{link(d["cta"],"research.html",lang,"button")}{link(d["second"],"projects.html",lang,"button secondary")}</div>'
    hero+='</section>'
    content=''
    if page=='home':
        content+=section(d['focus'],d['focus_intro'],f'<div class="feature"><div><p class="lead">{e(d["focus_body"])}</p>{link(d["focus_link"],"research.html",lang,"button secondary")}</div><img class="portrait" src="{prefix}assets/profile.png" alt="Brian Lahr" loading="lazy"></div>')
        content+=section(d['selected'],d['selected_intro'],'<div class="grid three">'+''.join(card(*item[:3],item[3],item[4],lang) for item in d['work'])+'</div>')
        content+=section(d['next'],d['next_body'],link(d['email'],'mailto:brian.lahr@usp.br',lang,'button'))
    elif page=='research':
        content+=section(d['heading'],'',''.join(f'<p class="lead">{e(p)}</p>' for p in d['paragraphs']))
        content+=section(d['demos'],'','<div class="grid three">'+''.join(card('',*item[:2],item[2],item[3],lang) for item in d['items'])+'</div>')
        content+=section(d['earlier'],d['earlier_body'],link(d['earlier_link'],'publications.html',lang,'button secondary'))
    elif page=='projects':
        content+='<section class="section"><div class="grid">'+''.join(card(x[1],x[2],x[3],x[4],x[5],lang,x[6],x[0],x[7] if len(x)>7 else ()) for x in d['cards'])+'</div></section>'
    elif page=='publications':
        for kind in ['journal','conference','thesis','media']:
            content+=section(d[kind],'','<div class="list">'+''.join(row(*x[1:],lang) for x in d['items'] if x[0]==kind)+'</div>')
    elif page=='about':
        content+=f'<section class="section feature"><div><h2>{e(d["title"])}</h2><p class="lead">{e(d["bio"])}</p></div><img class="portrait" src="{prefix}assets/profile.png" alt="Brian Lahr" loading="lazy"></section>'
        for heading,key,id in [(d['experience'],'jobs','experience'),(d['education'],'schools','education')]:
            content+=f'<section class="section" id="{id}"><h2>{e(heading)}</h2><div class="list">'+''.join(f'<article class="row"><div class="meta">{e(a)}</div><div><h3>{e(b)}</h3><p>{e(c)}</p></div></article>' for a,b,c in d[key])+'</div></section>'
        content+=section(d['contact'],'','<div class="actions">'+link('Email','mailto:brian.lahr@usp.br',lang,'button')+link('GitHub','https://github.com/BrianLahr',lang,'button secondary')+link('LinkedIn',LINKEDIN,lang,'button secondary')+link('ORCID','https://orcid.org/0000-0002-1399-6949',lang,'button secondary')+'</div>')
    footer=f'<footer class="site-footer"><div class="wrap footer-inner"><span>© 2026 Brian Lahr · São Carlos, Brazil</span><div><a href="mailto:brian.lahr@usp.br">Email</a><a href="https://github.com/BrianLahr">GitHub</a><a href="{LINKEDIN}">LinkedIn</a></div></div></footer>'
    title=f'{d["title"]} | Brian Lahr'
    desc=d['lead']
    canonical='https://brianlahr.netlify.app/'+('pt/' if lang=='pt' else '')+FILES[PAGES.index(page)]
    return f'''<!doctype html><html lang="{'pt-BR' if lang=='pt' else 'en'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(desc)}"><meta name="author" content="Brian Nicholas Alves Rondon Lahr"><meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><link rel="canonical" href="{canonical}"><link rel="alternate" hreflang="en" href="https://brianlahr.netlify.app/{FILES[PAGES.index(page)]}"><link rel="alternate" hreflang="pt-BR" href="https://brianlahr.netlify.app/pt/{FILES[PAGES.index(page)]}"><title>{e(title)}</title><link rel="stylesheet" href="{prefix}site.css"><script src="{prefix}site.js" defer></script></head><body>{header}<main class="wrap" id="main">{hero}{content}</main>{footer}</body></html>'''

for lang in TEXT:
    dest=ROOT if lang=='en' else ROOT/'pt'
    dest.mkdir(exist_ok=True)
    for page, filename in zip(PAGES,FILES):
        (dest/filename).write_text(render(page,lang),encoding='utf-8')
