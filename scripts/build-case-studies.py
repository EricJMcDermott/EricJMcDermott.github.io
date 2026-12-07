"""Project briefs rendered by build-pages.py with its shared navigation and asset versions."""
from html import escape

projects = [
    dict(slug='applied-ai', label='DICONIUM / APPLIED AI', title='Applied AI<br><em>at diconium.</em>',
         intro='I lead a seven-person AI R&D team. I work with clients to decide where AI is useful, design the architecture, and stay involved through implementation and evaluation.',
         role='Principal Specialist AI', period='At diconium since February 2022', scope='AI architecture · Field engineering · Technical advisory',
         image='knowledge-map.svg', alt='Conceptual map of information connected through an AI system',
         problem='Dicobot began with a question from conversations with clients and colleagues. Could an assistant answer questions using the company’s own documents? Our R&D team built the first prototype. Backend and cloud engineers helped turn it into a hosted service, while frontend engineers worked on the experience of using it. I discussed that transition with my colleague Francesko Molla in our alpha interview.',
         steps=[
             ('Make enterprise search respect access rights.', 'For a financial-services client, I helped turn an existing search platform into an AI workspace. I combined Apache Solr with Google Cloud’s Vertex AI, kept document retrieval within each user’s permissions, and bounded the actions the assistant could take. We evaluated whether people found the relevant documents and how long their tasks took.'),
             ('Give a client something concrete to decide.', 'For Volkswagen Group, I authored an AI roadmap and developed a maturity model to guide investment, hiring, and portfolio priorities. On a separate data-platform engagement, I led a proof of concept for sourcing, storing, and querying labeled data. It supported the evaluation of a €10M+ commercial opportunity.'),
             ('Build the tools and the team to use them.', 'I founded an R&D team spanning data science, business analysis, UX, and product strategy. My own engineering work includes natural-language analytics, multimodal document search, and annotation workflows. I also helped ship diconium’s first internal AI data product, a synthetic-data pipeline.')
         ],
         results=[('65% → 90%', 'Relevant document retrieval across enterprise retrieval projects'),('30–50%', 'Reduction in task completion time across retrieval projects'),('80%', 'Reduction in time to insight in a separate natural-language analytics project')],
         outcome='These figures come from my CV and cover distinct engagements. The retrieval work spans five use cases in financial services, pharmaceuticals, and industry. The analytics interface reached 95% user satisfaction.',
         public_work='At the Enterprise AI Summit in Munich in March 2025, I used Dicobot to explain how customer support and internal knowledge search can share an AI architecture. I have also spoken at AI Days, organized and hosted Skill-Up Days, and presented an AI deep dive at diconium’s Co-Creation Day, where SWR interviewed me about my work.',
         publication='In section 2.3 of Bitkom’s 2026 white paper on e-commerce, I explain how embedding models can reveal gaps between the questions customers ask and the pages a retailer publishes. My diconium article explores the same idea in English.',
         sources=[
             ('https://special.diconium.com/en/dicobot-ai-chatbot/alpha', 'Building Dicobot with Francesko Molla · diconium interview'),
             ('https://www.linkedin.com/posts/diconium_aitransformation-machinelearning-enterpriseai-activity-7301155574660890624-MyUn', 'Enterprise AI Summit, Munich · diconium’s session announcement'),
             ('https://www.bitkom.org/sites/main/files/2026-04/bitkom-whitepaper-ki-trends-im-ecommerce.pdf', 'KI-Trends im E-Commerce · my chapter in the Bitkom white paper (§2.3)'),
             ('https://diconium.com/en/blog/the-superhero-and-his-sidekick-llms-and-embedding-models', 'The future of e-commerce SEO · my article for diconium'),
             ('https://medium.com/rewrite-tech/the-hybrid-way-of-working-life-how-to-become-a-digital-nomad-ca80f80bad5a', 'Drive Your Life · my interview about eight weeks of client work on the road')
         ], next='meuccitech', nextname='Meuccitech'),
    dict(slug='meuccitech', label='MEUCCITECH / VENTURE', title='An AI capability.<br><em>A working business.</em>',
         intro='As founder and Head of Product of Meuccitech, I took an AI audiobook platform from concept to commercial delivery and personally built across its product and engineering stack.',
         role='Founder & Head of Product', period='2023–present', scope='Voice AI · Production workflows · Commercial delivery', website='https://www.meucci.org/', website_label='meucci.org', image='audio-pipeline.svg', alt='Conceptual audio waveform representing the audiobook production workflow',
         problem='Generating a voice is one part of producing an audiobook. A commercial workflow also needs processing, review, quality assurance, and a dependable path from an uploaded book to finished audio.',
         steps=[('Turn the concept into a production platform.', 'Personally built across generative-AI workflows, backend services, frontend functionality, APIs and integrations, data infrastructure, and cloud deployment. Designed a pipeline combining voice AI, automated processing, human review, and quality assurance.'),('Own the commercial side as well as the product.', 'Led the venture from concept to production with commercial partners, including an agreement with SAGA and work with a high-volume self-publishing platform.'),('Deliver the finished work.', 'Operated a production workflow that has delivered more than 1,000 hours of commercial AI-generated audio. Delivery time is measured from upload to final completion.')],
         results=[('1,000+ h', 'Commercial AI-generated audio delivered'),('4.8 days', 'Average upload-to-final time for completed projects'),('92%', 'Completed within two weeks')],
         outcome='The delivery figures are reported in my CV and describe completed production projects. The work combines technical implementation, product ownership, partner relationships, and operational delivery.',
         sources=[('https://www.meucci.org', 'Meuccitech website')], next='rehality', nextname='Rehality'),
    dict(slug='rehality', label='REHALITY / NEUROSCIENCE & XR', title='From the nervous system<br><em>to an interactive system.</em>',
         intro='Post-stroke rehabilitation research at the intersection of neuroscience, extended reality, machine learning, and real-time biosignal feedback.',
         role='Project lead & co-founder', period='2017–2022', scope='Research translation · XR · Consortium leadership', image='rehality-loop.svg', alt='Conceptual biosignal and movement feedback loop',
         problem='Rehabilitation research connects several kinds of expertise: the clinical question, the person moving, the signals being measured, and the interface that responds. Rehality brought those disciplines together in adaptive prototypes and clinical study design.',
         steps=[('Connect signals to interactive prototypes.', 'Worked with XR, machine learning, EEG, EMG, and eye tracking to develop real-time biosensor feedback for post-stroke rehabilitation research.'),('Bring the disciplines together.', 'Led a four-partner consortium across academic, clinical, engineering, and industry expertise, and helped secure BMBF grant funding.'),('Keep research and application connected.', 'Combined adaptive prototyping with clinical study design. This work sat alongside my doctoral training in neural and behavioral sciences at the University of Tübingen and Max Planck Institute.')],
         results=[('4 partners', 'Academic, clinical, engineering, and industry collaboration'),('BMBF', 'Grant-funded research'),('XR + signals', 'Adaptive rehabilitation prototypes')],
         outcome='The contribution here is research translation, prototype development, and consortium leadership. These are not claims of established patient benefit or clinical efficacy.',
         sources=[('../../science/', 'Research papers and presentations'),('https://www.youtube.com/watch?v=8Jv4oByOR0g', 'Virtual Reality Based Neurorehabilitation — DGKN 2021')], next='babybaby', nextname='BabyBaby'),
    dict(slug='babybaby', label='BABYBABY / INDEPENDENT PRODUCT', title='Build for the person<br><em>on the other side.</em>',
         intro='A companion for new parents that brings daily care tracking, personalized insights, questions, and memory books into one connected experience.',
         role='Creator · Product, design & engineering', period='2026–present', scope='Product discovery · Full-stack development · AI', website='https://babybabyapp.com/', website_label='babybabyapp.com', image='babybaby-care.svg', alt='Conceptual care journal connecting daily care, questions, memories, and insights',
         problem='Daily care produces a stream of small observations: feeding, sleep, growth, milestones, and questions. BabyBaby brings that information together so parents can record the day, see patterns, and keep the moments they want to remember.',
         steps=[('Design the connected experience.', 'Designed a product spanning care tracking, personalized insights, evidence-grounded Q&A, and memory books. The live website shows the current product experience.'),('Own the build from end to end.', 'Responsible for product direction, UX, architecture, frontend, backend, AI features, deployment, and iteration. Used Codex and Claude Code as part of the development workflow.'),('Take it through launch and iteration.', 'Designed, built, and launched the product. This project demonstrates end-to-end ownership of a working application; adoption and retention figures are not yet included here.')],
         results=[('4 areas', 'Care, questions, memories, and insights'),('End to end', 'Product, UX, engineering, and deployment'),('Launched', 'Working product with ongoing iteration')],
         outcome='Explore the live BabyBaby website for the current experience. This project provides evidence of a shipped product and hands-on ownership rather than a claim about measured customer outcomes.',
         sources=[('https://babybabyapp.com/', 'BabyBaby live website')], next='applied-ai', nextname='Applied AI')
]

for p in projects:
    def e(value): return escape(value, quote=True)
    steps=''.join(f'<li><div><h3>{e(title)}</h3><p>{e(copy)}</p></div></li>' for title,copy in p['steps'])
    results=''.join(f'<div><strong>{e(value)}</strong><span>{e(label)}</span></div>' for value,label in p['results'])
    sources=''.join(f'<li><a href="{e(url)}">{e(label)} ↗</a></li>' for url,label in p['sources'])
    image='../../assets/work/'+p['image']
    cover=f'<img class="case-cover" src="{image}" alt="{e(p["alt"])}" width="900" height="600">'
    facts_class='case-facts case-facts-with-website' if p.get('website') else 'case-facts'
    website=f'<div><dt>WEBSITE</dt><dd><a href="{e(p["website"])}">{e(p["website_label"])} ↗</a></dd></div>' if p.get('website') else ''
    public_section = ''
    public_link = ''
    if 'public_work' in p:
        public_link = '<a href="#public-work">Talks &amp; writing</a>'
        public_section = f'''<section class="case-section" id="public-work"><h2>Talks, teaching &amp; writing</h2>
<p>{e(p['public_work'])}</p><p>{e(p['publication'])}</p></section>'''
    text=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#f3f0e8"><meta name="description" content="{e(p['intro'])}"><title>{e(p['label'].split(' / ')[0].title())} — Eric James McDermott</title><link rel="icon" href="../../assets/home/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="../../home.css"><link rel="stylesheet" href="../../site.css"><link rel="stylesheet" href="../../portfolio.css"><script src="../../site.js" defer></script></head>
<body class="case-page" id="top"><a class="skip-link" href="#overview">Skip to project</a><div class="reading-progress" aria-hidden="true"></div>{nav('../../')}
<main class="case-main"><section class="case-hero folio-pad"><nav class="case-breadcrumb" aria-label="Breadcrumb"><a href="../../#directory">Selected work</a> / {e(p['label'].split(' / ')[0].title())}</nav><p class="folio-label">{e(p['label'])}</p><h1>{p['title']}</h1><p class="case-lede">{e(p['intro'])}</p><dl class="{facts_class}"><div><dt>MY ROLE</dt><dd>{e(p['role'])}</dd></div><div><dt>PERIOD</dt><dd>{e(p['period'])}</dd></div><div><dt>SCOPE</dt><dd>{e(p['scope'])}</dd></div>{website}</dl></section>
<div class="folio-pad">{cover}</div>
<div class="case-body folio-pad"><nav class="case-aside" aria-label="In this project"><a href="#overview">01 / The context</a><a href="#contribution">02 / My contribution</a><a href="#outcomes">03 / Outcomes</a>{public_link}<a href="#evidence">04 / Evidence</a></nav><div><section class="case-section" id="overview"><p class="folio-label">THE CONTEXT</p><h2>The problem to work on.</h2><p>{e(p['problem'])}</p></section><section class="case-section" id="contribution"><p class="folio-label">MY CONTRIBUTION</p><h2>Where I took responsibility.</h2><ol class="case-steps">{steps}</ol></section><section class="case-section" id="outcomes"><p class="folio-label">WHAT CAME OUT OF IT</p><h2>From intention to evidence.</h2><div class="case-results">{results}</div><p>{e(p['outcome'])}</p></section>{public_section}<section class="case-sources" id="evidence"><p class="folio-label">SOURCES & FURTHER READING</p><p>This brief is based on my professional record. Roles and figures are reported in my CV.</p><ul><li><a href="../../science/EJM-CV.pdf">Curriculum vitae ↗</a></li>{sources}</ul></section></div></div>
<nav class="case-next folio-pad" aria-label="Next project"><span>KEEP EXPLORING</span><a href="../{p['next']}/">{p['nextname']} ↗</a></nav></main><footer class="folio-footer folio-pad"><a href="../../#directory">← All work</a><a href="mailto:EricJamesMcDermott@gmail.com">Let’s talk about what you’re building ↗</a></footer></body></html>'''
    destination=ROOT/'work'/p['slug']
    destination.mkdir(parents=True,exist_ok=True)
    (destination/'index.htm').write_text(version_assets(text)+'\n')
