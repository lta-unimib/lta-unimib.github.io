"""Generates the static pages of the LTA website.

Edit the content below and run:  python3 build.py
The generated .html files are the website served by GitHub Pages.
"""
from html import escape

NAV = [("index.html", "Home"), ("people.html", "People"), ("projects.html", "Projects"),
       ("tools.html", "Tools"), ("publications.html", "Publications")]


CUR = ' aria-current="page"'


def page(filename, title, description, body):
    nav = "".join(
        f'<li><a href="{href}"{CUR if href == filename else ""}>{label}</a></li>'
        for href, label in NAV)
    full_title = "LTA – Laboratory of Software Testing and Analysis" if filename == "index.html" \
        else f"{title} – LTA, University of Milano-Bicocca"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full_title)}</title>
<meta name="description" content="{escape(description)}">
<meta property="og:title" content="{escape(full_title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:type" content="website">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container">
    <a class="brand" href="index.html">
      <img src="assets/logo-mark.svg" alt="">
      <span class="brand-text"><strong>LTA</strong><span>Laboratory of Software Testing and Analysis</span></span>
    </a>
    <input type="checkbox" id="nav-toggle" class="nav-toggle">
    <label for="nav-toggle" class="nav-toggle-label" aria-label="Open menu"><span></span></label>
    <nav class="site-nav" aria-label="Main"><ul>{nav}</ul></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="container">
    <div>
      <a class="brand" href="index.html">
        <img src="assets/logo-mark-white.svg" alt="">
        <span class="brand-text"><strong>LTA</strong><span>Laboratory of Software Testing and Analysis</span></span>
      </a>
    </div>
    <div>
      <p><strong style="color:#fff">Department of Informatics, Systems and Communication (DISCo)</strong></p>
      <p>University of Milano-Bicocca</p>
      <p>Viale Sarca 336, Building U14, 20126 Milano, Italy</p>
    </div>
    <div>
      <p><a href="https://www.disco.unimib.it/">DISCo website</a></p>
      <p><a href="https://www.unimib.it/">University of Milano-Bicocca</a></p>
      <p><a href="https://boa.unimib.it/">BOA – Institutional repository</a></p>
    </div>
    <p class="copy">© 2026 LTA – Laboratory of Software Testing and Analysis, University of Milano-Bicocca.</p>
  </div>
</footer>
</body>
</html>
"""


def page_hero(title, intro):
    return f'<div class="page-hero"><div class="container"><h1>{title}</h1><p>{intro}</p></div></div>'


# ---------------------------------------------------------------- Home
AREAS = [
    ("01", "AI for software engineering",
     "LLM-based code generation, multi-agent systems that implement requirements and refactor code, and the trustworthiness of AI-generated code."),
    ("02", "Automated software testing",
     "Unit and integration test generation with symbolic execution, search-based techniques, and LLMs; testability; test suite reduction and prioritization."),
    ("03", "Testing AI-enabled systems",
     "Testing, mutation testing, and fuzzing of conversational agents and chatbots, and simulation-based testing of autonomous driving systems."),
    ("04", "Failure prediction and resolution",
     "Anomaly detection and failure prediction for complex and cyber-physical systems, and RAG-based assistance for troubleshooting."),
]

HIGHLIGHTS = [
    ("Dataset", "PR4Code and STORY2DIFF", "Real-world pull requests and user stories linked to code changes, for evaluating AI code generation.", "tools.html"),
    ("Dataset", "TOFU-R, BRASATO, TOFU-D and COD", "Snapshots and curated datasets of task-based chatbots for research on conversational AI quality.", "tools.html"),
    ("Industry", "ATOS with Fincantieri", "AI-assisted troubleshooting of onboard ship systems, from failure prediction to resolution.", "projects.html"),
]

home = f"""
<section class="hero">
  <div class="container">
    <p class="eyebrow">DISCo · University of Milano-Bicocca · since 2001</p>
    <h1>Laboratory of Software Testing and Analysis</h1>
    <p class="lead">We make software reliable, from automated testing and program analysis to the engineering of AI-based systems and the use of LLM agents in software development.</p>
    <div class="btn-row">
      <a class="btn btn-primary" href="projects.html">Research projects</a>
      <a class="btn btn-ghost" href="publications.html">Publications</a>
    </div>
  </div>
</section>

<section>
  <div class="container" style="padding-top:72px">
    <h2>Research areas</h2>
    <p class="section-intro">Founded by Mauro Pezzè in 2001, LTA studies the analysis, testing, and engineering of software systems. Today, a large part of our work explores how Large Language Models and AI agents are changing software development: how far we can trust the code they produce, how to test the systems that embed them, and how to use them to build, test, and maintain software.</p>
    <div class="grid grid-2">
      {''.join(f'<div class="card"><div class="icon">{i}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in AREAS)}
    </div>
  </div>
</section>

<section>
  <div class="container">
    <h2>Recent highlights</h2>
    <p class="section-intro">Tools, datasets, and collaborations from our latest research.</p>
    <div class="grid grid-3">
      {''.join(f'<a class="card" href="{h}" style="text-decoration:none;color:inherit"><span class="tag orange">{k}</span><h3 style="margin-top:12px">{t}</h3><p>{d}</p></a>' for k, t, d, h in HIGHLIGHTS)}
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="callout">
      <div>
        <h2 style="font-size:24px">Work with us</h2>
        <p>LTA collaborates with international research groups and industrial partners, and welcomes bachelor's, master's, and PhD students interested in software testing, program analysis, and AI for software engineering.</p>
      </div>
      <a class="btn btn-primary" href="people.html">Meet the team</a>
    </div>
  </div>
</section>
"""

# ---------------------------------------------------------------- People
PEOPLE = [
    ("Faculty", [("Mauro Pezzè", "https://www.inf.usi.ch/faculty/pezze/"), ("Leonardo Mariani", "https://www.unimib.it/leonardo-mariani"),
                 ("Giovanni Denaro", "https://www.unimib.it/giovanni-denaro"), ("Oliviero Riganelli", "https://oliviero.gitlab.io/"),
                 ("Pietro Braione", "https://www.unimib.it/pietro-braione")]),
    ("Researchers", [("Luca Guglielmo", "https://www.unimib.it/luca-guglielmo")]),
    ("Postdocs", [("Diego Clerissi", "https://www.unimib.it/diego-clerissi"), ("Elson Kurian", "https://www.unimib.it/elson-kurian")]),
    ("PhD students", [("Benedetta Donato", "https://www.unimib.it/benedetta-donato"), ("Jacopo Maltagliati", "https://www.unimib.it/jacopo-maltagliati"),
                      ("Elena Masserini", "https://www.unimib.it/elena-masserini"), ("Francesco Morano", "https://www.unimib.it/francesco-morano"),
                      ("Enea Raffaele Ilario Papaleo", "https://www.unimib.it/enea-raffaele-ilario-papaleo"), ("Francesco Refolli", "https://www.unimib.it/francesco-refolli"),
                      ("Bilal Hussain Shah", "https://en.unimib.it/bilal-hussain-shah"), ("Luca Perfetti", "https://en.unimib.it/luca-perfetti")]),
]
PAST = ["Qurban Ali", "Hervé Chang (2008–2009)", "Oscar Eduardo Cornejo Olivares", "Luca Gazzola", "Davide Ginelli",
        "Michell Guzman Cancimance", "Davide Lorenzoli", "Matteo Orrù", "Fabrizio Pastore", "Fabien Romeo (2008)",
        "Maria Teresa Rossi", "Saikat Saha", "Mauro Santoro", "Anas Shatnawi (2017–2018)", "Davide Tosi", "Alessandro Tundo"]


def initials(name):
    parts = name.split()
    return (parts[0][0] + parts[-1][0]).upper()


people_body = page_hero("People", "The faculty, researchers, and students of the Laboratory of Software Testing and Analysis.")
people_body += '<section><div class="container">'
for group, names in PEOPLE:
    people_body += f'<div class="people-group"><h2>{group}</h2><div class="person-grid">'
    people_body += "".join(f'<a class="person" href="{u}" target="_blank" rel="noopener"><span class="avatar" aria-hidden="true">{initials(n)}</span><span><strong>{n}</strong><span class="person-link">Personal page ↗</span></span></a>' for n, u in names)
    people_body += "</div></div>"
people_body += '<div class="people-group"><h2>Past members and collaborators</h2><ul class="past-list">'
people_body += "".join(f"<li>{n}</li>" for n in PAST)
people_body += "</ul></div></div></section>"

# ---------------------------------------------------------------- Projects
# (title, period, description, facts list, links list, ongoing)
PROJECTS = [
    ("Security Testing for Conversational Interfaces of IoT Systems", "2025–2027",
     "The project studies security testing techniques, such as fuzzing, for the conversational interfaces that users increasingly rely on to interact with IoT systems.",
     [("Funding", "University of Milano-Bicocca (FAQC 2025)"), ("Local contact", "Leonardo Mariani")], [], True),
    ("ReGAInS – (Re)ducing the (G)ap between (A)rtificial (In)telligence and (S)ociety", "2023–2027",
     "The project of the DISCo Department of Excellence carries out research, dissemination, and training on the development of ethical, reliable, and open Artificial Intelligence.",
     [("Funding", "MUR, Departments of Excellence 2023-2027")], [("Project website", "https://regains.disco.unimib.it")], True),
    ("Spoke 9 – Digital Society & Smart Cities", "2023–2026",
     "The spoke used digital twins, big data, artificial intelligence, and high-performance computing to model and predict the dynamics of cities.",
     [("Funding", "PNRR, National Centre for HPC, Big Data and Quantum Computing (ICSC, CN1)")],
     [("Project website", "https://www.supercomputing-icsc.it/spoke-9-digital-society-smart-cities/")], False),
    ("ATOS", "2024–2025",
     "ATOS improved the reliability and operational efficiency of Onboard Ship Systems by combining human-in-the-loop fault localization with computer-assisted troubleshooting, defining semi-automatic workflows that exploit documented procedures and domain knowledge.",
     [("Funding", "PNRR, ICSC CN1"), ("Industrial partner", "Fincantieri"), ("Local team", "Leonardo Mariani, Oliviero Riganelli, Maria Teresa Rossi")],
     [("Project website", "https://sites.google.com/unimib.it/atos/home")], False),
    ("SOP – Securing sOftware Platforms", "2024–2025",
     "Basic research on software and platform security within the SERICS extended partnership, Spoke 6 “Software and Platform Security”.",
     [("Funding", "PNRR, SERICS extended partnership (PE00000014)"), ("Local contact", "Giovanni Denaro")], [], False),
    ("COBOL – COmmunity-Based Organized Littering", "2023–2025",
     "COBOL defined a framework to manage illegal dumping and littering with the help of citizens, combining citizen reports, computer vision, executable business process models, digital twins, and gamification. Pilots with two municipalities assessed its effectiveness.",
     [("Funding", "PRIN 2022 PNRR (MUR, grant P20224K9EK)"), ("Coordinator", "University of Milano-Bicocca"),
      ("Partners", "Politecnico di Milano, Gran Sasso Science Institute"), ("Local contact", "Leonardo Mariani")],
     [("Project website", "https://prin-cobol.github.io")], False),
    ("Big Sistah – Quantifying the Wellbeing of Multilingual Remote Workers in Real-Time", "2023–2025",
     "The project studied how to measure, in real time, the wellbeing of remote workers who collaborate in multilingual environments.",
     [("Funding", "PRIN 2022 PNRR (MUR)"), ("Local contact", "Giovanni Denaro")], [], False),
    ("EMELIOT – Engineered MachinE Learning-intensive IoT systems", "2022–2025",
     "EMELIOT studied solutions for engineering highly dependable, machine learning-intensive IoT systems, in which sensors collect data from physical systems and actuators change their state.",
     [("Funding", "PRIN 2020 (MUR, grant 2020W3A5FY)"), ("Partners", "Politecnico di Milano, University of Salerno, University of L'Aquila"),
      ("Local contact", "Leonardo Mariani")], [("Project website", "https://swen.disim.univaq.it/projects/emeliot")], False),
    ("Practical Cloud-based Monitoring-as-a-Service", "2021–2023",
     "The project investigated monitoring solutions offered as a service for cloud-based systems.",
     [("Funding", "University of Milano-Bicocca (FAQC 2021)"), ("Local contact", "Leonardo Mariani")], [], False),
    ("AST – Automatic System Testing (ERC Proof of Concept)", "2019–2020",
     "AST developed a pre-commercial tool that automatically generates semantically relevant system test cases equipped with functional oracles.",
     [("Funding", "European Commission, H2020 ERC Proof of Concept (grant 824939)"), ("Local contact", "Leonardo Mariani")],
     [("CORDIS", "https://cordis.europa.eu/project/id/824939")], False),
    ("NGPaaS – Next Generation Platform as a Service", "2017–2019",
     "NGPaaS designed a build-to-order Platform-as-a-Service for 5G, based on a Dev-for-Operations model that brought together operators, vendors, and vertical industries.",
     [("Funding", "European Commission, H2020-ICT-2016-2017 (grant 761557)"), ("Local team", "Leonardo Mariani, Daniela Micucci, Oliviero Riganelli")],
     [("Project website", "http://ngpaas.eu")], False),
    ("GAUSS – Governing Adaptive and Unplanned Systems of Systems", "2017–2020",
     "GAUSS delivered methodological enablers and runtime technologies to identify, integrate, and manage emergent Systems of Systems, enriching lightweight initial designs with concrete aspects obtained from the execution context.",
     [("Funding", "PRIN 2015 (MIUR, grant 2015KWREMX)"), ("Coordinator", "University of Milano-Bicocca"),
      ("Partners", "University of Naples Federico II, CNR, Free University of Bozen-Bolzano, University of Bologna, University of L'Aquila, University of Sannio, Politecnico di Milano, Fondazione Bruno Kessler"),
      ("Local contact", "Leonardo Mariani")], [("Project website", "https://lta.disco.unimib.it/gauss/")], False),
    ("LEARN – Learning From Failing and Passing Executions At the Speed of Internet (ERC Consolidator Grant)", "2015–2019",
     "LEARN developed solutions that let software work around the problems introduced when end users modify their applications, learning from field executions across user sites and automatically generating and applying temporary fixes at Internet scale.",
     [("Funding", "European Research Council, ERC-2014-CoG (grant 646867)"), ("Principal Investigator", "Leonardo Mariani")],
     [("CORDIS", "https://cordis.europa.eu/project/id/646867")], False),
    ("IDEAS – Integrated Design and Evolution of Adaptive Systems", "2015",
     "IDEAS defined an integrated framework to design, test, and evolve self-adaptive systems across their whole lifecycle.",
     [("Funding", "PRIN 2012 (MIUR, grant 2012E47TM2)")], [], False),
    ("PINCETTE – Validating Changes and Upgrades in Networked Software", "2010–2013",
     "PINCETTE developed techniques to automatically detect, localize, and repair the bugs introduced by changes and upgrades in networked software.",
     [("Funding", "European Commission, FP7-ICT (grant 257647)")], [("CORDIS", "https://cordis.europa.eu/project/id/257647")], False),
    ("SHADOWS – Self-Healing Approach to Designing Complex Software Systems", "2006–2009",
     "SHADOWS introduced a model-based paradigm for developing self-healing software systems, improving reliability through the automatic detection, localization, and healing of faults.",
     [("Funding", "European Commission, FP6 STREP"), ("Coordinator", "IBM Haifa Research Lab"), ("Local contact", "Leonardo Mariani")], [], False),
]


def item(title, period, desc, facts, links, tag=None):
    f = " · ".join(f"<b>{escape(k)}:</b> {escape(v)}" for k, v in facts)
    l = "".join(f'<a href="{u}">{escape(t)}</a>' for t, u in links)
    t = f'<span class="tag green">{tag}</span>' if tag else ""
    return f"""<article class="item"><div class="item-meta"><span class="period">{period}</span>{t}</div>
<div><h3>{escape(title)}</h3><p>{escape(desc)}</p>{f'<p class="facts">{f}</p>' if f else ''}{f'<p class="links">{l}</p>' if l else ''}</div></article>"""


projects_body = page_hero("Projects", "LTA participates in national and international research projects, and collaborates with industrial partners to transfer its results into practice.")
projects_body += '<section><div class="container"><h2 style="margin-bottom:20px">Ongoing projects</h2>'
projects_body += "".join(item(t, p, d, f, l, "Ongoing") for t, p, d, f, l, on in PROJECTS if on)
projects_body += '</div></section><section><div class="container"><h2 style="margin-bottom:20px">Past projects</h2>'
projects_body += "".join(item(t, p, d, f, l) for t, p, d, f, l, on in PROJECTS if not on)
projects_body += "</div></section>"

# ---------------------------------------------------------------- Tools
TOOLS = [
    ("Recent tools and datasets", [
        ("PR4Code", "Dataset", "A dataset of 4,508 Java and 8,831 Python curated pull requests collected from GitHub, each enriched with metadata, commit histories, and detailed code changes, to evaluate AI code generation on realistic development tasks.",
         [("Paper (IEEE Access)", "https://doi.org/10.1109/ACCESS.2026.3713096")]),
        ("STORY2DIFF", "Dataset", "A dataset of 7,785 English user stories linked to the merged pull requests that implemented them, mined from 982 public Java and Python repositories, with issue, user story, pull request and commit metadata, and file-level diffs.",
         [("Paper (arXiv)", "https://arxiv.org/abs/2610.39872")]),
        ("TOFU-R and BRASATO", "Dataset", "TOFU-R is a snapshot of 5,271 Rasa task-based chatbots available on GitHub; BRASATO is a curated selection of 193 of them, chosen for dialogue complexity, functional complexity, and utility.",
         [("Paper (arXiv)", "https://arxiv.org/abs/2508.15496")]),
        ("TOFU-D and COD", "Dataset", "TOFU-D is a snapshot of 1,788 Dialogflow task-based chatbots from GitHub; COD is a curated subset of 185 validated chatbots.",
         [("Paper (arXiv)", "https://arxiv.org/abs/2601.19787")]),
        ("OpenCat", "Tool", "An open-source converter that transforms OpenDRIVE road scenarios into the Catmull-Rom spline format supported by many test generators for Autonomous Driving Systems.",
         [("Paper (arXiv)", "https://arxiv.org/abs/2502.07719")]),
        ("PREVENT and REACT", "Tool", "PREVENT predicts and localizes failures in distributed applications from anomalies in runtime metrics; REACT extends it with Retrieval-Augmented Generation to link anomalies to troubleshooting procedures.",
         [("PREVENT paper", "https://arxiv.org/abs/2208.11939"), ("Replication package", "https://zenodo.org/record/6034286"), ("REACT paper", "https://arxiv.org/abs/2508.15584")]),
    ]),
    ("Test generation and symbolic execution", [
        ("JBSE", "Tool", "The Java Bytecode Symbolic Executor: a special-purpose Java Virtual Machine that symbolically executes programs following the JVM specification. It is the engine behind SUSHI, TARDIS, and GASP.",
         [("Project page", "https://pietrobraione.github.io/jbse/")]),
        ("SUSHI", "Tool", "Symbolic Unit testing via Search of Heap Inputs: an automatic test generator for Java that computes path constraints with JBSE and solves them with EvoSuite, effective for programs with complex structured inputs.",
         [("GitHub", "https://github.com/pietrobraione/sushi")]),
        ("TARDIS", "Tool", "meTAheuRistically-driven DynamIc Symbolic execution: an automatic test generator for Java that alternates concolic execution with JBSE and search-based generation with EvoSuite.",
         [("GitHub", "https://github.com/pietrobraione/tardis")]),
        ("GASP", "Tool", "Genetic And Symbolic Performance analyzer: a Worst-Case Execution Time analyzer for Java that combines symbolic execution and memetic search to generate a test case that maximizes execution time.",
         [("GitHub", "https://github.com/pietrobraione/gasp")]),
    ]),
]
LEGACY = [("AutoBlackTest", "System-level test generation for GUI applications based on reinforcement learning."),
          ("LINK", "Test generation for GUI applications using Linked Data to produce semantically valid inputs."),
          ("KLFA", "Log file analysis that highlights anomalous event sequences in failing executions."),
          ("BCT", "Detection of anomalous events that likely caused a failure, with cause-effect views."),
          ("AVA", "User-understandable interpretations of software failures from detected anomalies."),
          ("RADAR", "Debugging of regression failures combining monitoring, model inference, and anomaly detection."),
          ("MASH", "An Eclipse plug-in to compose plug-in functionality by drawing workflows.")]

tools_body = page_hero("Tools and datasets", "LTA develops and releases tools and datasets that implement the results of its research. Most of them are open source.")
for section, tools in TOOLS:
    tools_body += f'<section><div class="container"><h2 style="margin-bottom:24px">{section}</h2><div class="grid grid-2">'
    for name, kind, desc, links in tools:
        l = "".join(f'<a href="{u}">{escape(t)}</a>' for t, u in links)
        cls = "orange" if kind == "Dataset" else ""
        tools_body += f'<div class="card"><span class="tag {cls}">{kind}</span><h3 style="margin-top:12px">{name}</h3><p>{escape(desc)}</p><p class="links" style="margin-top:14px">{l}</p></div>'
    tools_body += "</div></div></section>"
tools_body += '<section><div class="container"><h2>Legacy tools</h2><p class="section-intro">Tools from earlier research of the lab, no longer actively maintained.</p><div class="grid grid-3">'
tools_body += "".join(f'<div class="card"><h3>{n}</h3><p>{d}</p></div>' for n, d in LEGACY)
tools_body += "</div></div></section>"

# ---------------------------------------------------------------- Publications
# (authors, title, venue, [(label, url)])
PUBS = {
    2026: [
        ("Niccolò Puccinelli, Davide Molinelli, Noura El Moussa, Matteo Ciniselli, Mauro Pezzè", "Predicting Failures in Smart Human-Centric Ecosystems", "48th IEEE/ACM International Conference on Software Engineering (ICSE)", [("ICSE program", "https://conf.researchr.org/details/icse-2026/icse-2026-research-track/22/Predicting-Failures-in-Smart-Human-Centric-EcoSystems"), ("SE 2026 abstract", "https://doi.org/10.18420/se2026-34")]),
        ("Tim Menzies, Paris Avgeriou, Robert Feldt, Mauro Pezzè, Abhik Roychoudhury, Miroslaw Staron, Sebastian Uchitel, Thomas Zimmermann", "SE Journals in 2036: Looking Back at the Future We Need to Have", "48th IEEE/ACM International Conference on Software Engineering: Future of Software Engineering (ICSE-FoSE), pp. 70–75", [("DOI", "https://doi.org/10.1145/3793657.3793874")]),
        ("Mauro Pezzè", "A Journal for the Second Quarter of the Century", "IEEE Transactions on Software Engineering, 52(1), pp. 1–2", [("DOI", "https://doi.org/10.1109/TSE.2025.3645834")]),
        ("Francesca Arcelli Fontana, Mattia Milanese, Francesco Refolli, Catia Trubiani", "Impact of Refactoring Architectural Smells on Quality, Security, and Performance Metrics", "23rd IEEE International Conference on Software Architecture (ICSA), pp. 213–220", [("DOI", "https://doi.org/10.1109/ICSA66085.2026.00027")]),
        ("Jacopo Maltagliati, Alberto Leporati, Daniela Micucci", "WizRD: A Personalized Wayfinding Platform for Enhanced Urban Navigation", "Computational Science and Its Applications – ICCSA 2025 Workshops, pp. 181–196", [("DOI", "https://doi.org/10.1007/978-3-031-97657-5_11")]),
        ("Jacopo Maltagliati, Daniela Micucci", "SUMMITS: A Correlation-Aware Architectural Framework for Urban Micro-Ecosystems", "Italian Conference on ICT for Smart Cities and Communities (I-CiTies)", []),
        ("Jacopo Maltagliati, Salvatore De Simone, Giovanni Denaro", "Continuous On-Commit Certification Testing of Railway Control Software: An Experience Report", "41st IEEE/ACM International Conference on Automated Software Engineering (ASE), Industry Showcase, pp. 4456–4462", [("DOI", "https://doi.org/10.1145/3832783.3834532")]),
        ("Manuel Marceca, Maria Teresa Rossi, Leonardo Mariani", "Generation of Web Apps with Agentic IDEs: An Empirical Assessment", "41st IEEE/ACM International Conference on Automated Software Engineering (ASE), pp. 2665–2676", [("DOI", "https://doi.org/10.1145/3832783.3837506")]),
        ("Ketai Qiu, Luca Di Grazia, Leonardo Mariani, Mauro Pezzè", "E-Test: E\u2019er-Improving Test Suites", "48th IEEE/ACM International Conference on Software Engineering (ICSE)", [("DOI", "https://doi.org/10.1145/3744916.3773126"), ("arXiv", "https://arxiv.org/abs/2510.19860")]),
        ("Maria Teresa Rossi, Leonardo Mariani, Oliviero Riganelli, Giuseppe Filomeno, Danilo Giannone, Paolo Gavazzo", "\u201cWhere is My Troubleshooting Procedure?\u201d: Studying the Potential of RAG in Assisting Failure Resolution of Large Cyber-Physical System", "48th IEEE/ACM International Conference on Software Engineering: Software Engineering in Practice (ICSE-SEIP), pp. 486–496", [("DOI", "https://doi.org/10.1145/3786583.3786890"), ("arXiv", "https://arxiv.org/abs/2601.08706")]),
        ("Elena Masserini", "Multi-Level Testing of Conversational AI Systems", "48th IEEE/ACM International Conference on Software Engineering, Doctoral Symposium (ICSE-Companion)", [("DOI", "https://doi.org/10.1145/3774748.3787627"), ("arXiv", "https://arxiv.org/abs/2602.03311")]),
        ("Benedetta Donato, Noah Hagar-Dent, Aaron Worsnop, Leonardo Mariani, Valerio Terragni", "An Evaluation of Role-Based Multiagent Code Generation on Repository-Scale Problems", "IEEE Software, 43(5), pp. 56–64", [("DOI", "https://doi.org/10.1109/MS.2026.3701516"), ("arXiv", "https://arxiv.org/abs/2607.04212")]),
        ("Maria Teresa Rossi, Alessandro Tundo, Leonardo Mariani", "What You Model Is What You Get: A Model-Driven Dashboard Generation Approach", "Information and Software Technology, 197, article 108166", [("DOI", "https://doi.org/10.1016/j.infsof.2026.108166")]),
        ("Thi Dinh Tran, Maria Teresa Rossi, Davide Soldati, Mauro Sonzogni, Amleto Di Salle, Ludovico Iovino, Leonardo Mariani", "Structural-Semantic Clustering for Architectural Models", "Journal of Object Technology, 25(3), pp. 309–322 (presented at ECMFA 2026)", [("DOI", "https://doi.org/10.5381/jot.2026.25.3.a24")]),
        ("Qurban Ali, Andrea Stocco, Leonardo Mariani, Oliviero Riganelli", "Coverage-Guided Road Selection and Prioritization for Efficient Testing in Autonomous Driving Systems", "IEEE International Conference on Software Analysis, Evolution and Reengineering (SANER), pp. 310–321", [("DOI", "https://doi.org/10.1109/SANER67736.2026.00041")]),
        ("Elena Masserini, Diego Clerissi, Daniela Micucci, Leonardo Mariani", "Assessing Task-based Chatbots: Snapshot and Curated Datasets for Dialogflow", "23rd International Conference on Mining Software Repositories (MSR), pp. 682–686", [("DOI", "https://doi.org/10.1145/3793302.3793325"), ("arXiv", "https://arxiv.org/abs/2601.19787")]),
        ("Benedetta Donato, Leonardo Mariani, Daniela Micucci, Oliviero Riganelli", "PR4Code: A Pull Requests Dataset for AI Code Generation", "IEEE Access, 14, pp. 108479–108491", [("DOI", "https://doi.org/10.1109/ACCESS.2026.3713096")]),
        ("Alessia Membrini, Maria Teresa Rossi, Leonardo Mariani, Daniela Micucci", "Automatic AI-Based Extraction of Processes from Administrative Texts: The Case of Waste Management", "Business Process Management Forum (BPM Forum), pp. 398–414", [("DOI", "https://doi.org/10.1007/978-3-032-37877-4_23")]),
        ("Roberto Crotti, Giovanni Denaro, Zhiqiang Du, Ricardo Muñoz Martín", "Hylog: A Hybrid Approach to Logging Text Production in Non-Alphabetic Scripts", "IEEE Access, 14, pp. 117046–117067", [("DOI", "https://doi.org/10.1109/ACCESS.2026.3718565"), ("arXiv", "https://arxiv.org/abs/2601.17753")]),
        ("Arianna Fedeli, Amleto Di Salle, Daniela Micucci, Luciana Rebelo Dos Santos, Maria Teresa Rossi, Leonardo Mariani, Ludovico Iovino", "COmmunity-Based Organized Littering: Effectiveness and Obstacles for Adoption", "Italian Conference on ICT for Smart Cities and Communities (I-CiTies)", [("BOA", "https://boa.unimib.it/handle/10281/628058")]),
    ],
    2025: [
        ("Davide Molinelli, Luca Di Grazia, Alberto Martin-Lopez, Michael D. Ernst, Mauro Pezzè", "Do LLMs Generate Useful Test Oracles? An Empirical Study with an Unbiased Dataset", "40th IEEE/ACM International Conference on Automated Software Engineering (ASE), pp. 278–290", [("DOI", "https://doi.org/10.1109/ASE63991.2025.00031")]),
        ("Gaia Colombo, Leonardo Mariani, Daniela Micucci, Oliviero Riganelli", "On the Possibility of Breaking Copyleft Licenses When Reusing Code Generated by ChatGPT", "33rd IEEE/ACM International Conference on Program Comprehension (ICPC), pp. 500–511", [("DOI", "https://doi.org/10.1109/ICPC66645.2025.00060"), ("arXiv", "https://arxiv.org/abs/2502.05023")]),
        ("Benedetta Donato, Leonardo Mariani, Daniela Micucci, Oliviero Riganelli", "Studying How Configurations Impact Code Generation in LLMs: The Case of ChatGPT", "33rd IEEE/ACM International Conference on Program Comprehension (ICPC), pp. 442–453", [("DOI", "https://doi.org/10.1109/ICPC66645.2025.00055")]),
        ("Benedetta Donato", "Rethinking Software Development Considering Collaboration with AI Assistants", "47th IEEE/ACM International Conference on Software Engineering, Doctoral Symposium (ICSE-Companion), pp. 154–156", [("DOI", "https://doi.org/10.1109/ICSE-Companion66252.2025.00045")]),
        ("Silvia Abrahão, John Grundy, Mauro Pezzè, Margaret-Anne Storey, Damian A. Tamburri", "Software Engineering by and for Humans in an AI Era", "ACM Transactions on Software Engineering and Methodology, 34(5), article 129", [("DOI", "https://doi.org/10.1145/3715111")]),
        ("Iftekhar Ahmed, Aldeida Aleti, Haipeng Cai, Alexander Chatzigeorgiou, Pinjia He, Xing Hu, Mauro Pezzè, Denys Poshyvanyk, Xin Xia", "Artificial Intelligence for Software Engineering: The Journey So Far and the Road Ahead", "ACM Transactions on Software Engineering and Methodology, 34(5), article 119", [("DOI", "https://doi.org/10.1145/3719006")]),
        ("Mauro Pezzè, Silvia Abrahão, Birgit Penzenstadler, Denys Poshyvanyk, Abhik Roychoudhury, Tao Yue", "A 2030 Roadmap for Software Engineering", "ACM Transactions on Software Engineering and Methodology, 34(5)", [("DOI", "https://doi.org/10.1145/3731559")]),
        ("Bianca Trinkenreich, Fabio Calefato, Geir Hanssen, Kelly Blincoe, Marcos Kalinowski, Mauro Pezzè, Paolo Tell, Margaret-Anne Storey", "Get on the Train or be Left on the Station: Using LLMs for Software Engineering Research", "33rd ACM International Conference on the Foundations of Software Engineering (FSE Companion), pp. 1503–1507", [("DOI", "https://doi.org/10.1145/3696630.3731666")]),
        ("Francesco Refolli, Darius Sas, Francesca Arcelli Fontana", "Lessons Learned from Implementing a Language-Agnostic Dependency Graph Parser", "20th International Conference on Evaluation of Novel Approaches to Software Engineering (ENASE), pp. 484–491", [("DOI", "https://doi.org/10.5220/0013277600003928")]),
        ("Jacopo Maltagliati, Alberto Leporati, Daniela Micucci", "WizRD: An Interactive Data Analysis Platform for Urban Environments", "Italian Conference on ICT for Smart Cities and Communities (I-CiTies)", []),
        ("Elena Masserini, Diego Clerissi, Daniela Micucci, João R. Campos, Leonardo Mariani", "Towards the Assessment of Task-based Chatbots: From the TOFU-R Snapshot to the BRASATO Curated Dataset", "36th IEEE International Symposium on Software Reliability Engineering (ISSRE), pp. 73–82", [("DOI", "https://doi.org/10.1109/ISSRE66568.2025.00060"), ("arXiv", "https://arxiv.org/abs/2508.15496")]),
        ("Ezio Bartocci, Leonardo Mariani, Dejan Nickovic, Drishti Yadav", "Signal Feature Coverage and Testing for CPS Dataflow Models", "ACM Transactions on Software Engineering and Methodology, 34(7), article 199", [("DOI", "https://doi.org/10.1145/3714467")]),
        ("Benedetta Donato, Leonardo Mariani, Daniela Micucci, Oliviero Riganelli, Marco Somaschini", "MultiMind: A Plug-in for the Implementation of Development Tasks Aided by AI Assistants", "33rd ACM International Conference on the Foundations of Software Engineering (FSE Companion), pp. 1310–1317", [("DOI", "https://doi.org/10.1145/3696630.3730564")]),
        ("Giovanni Denaro, Luca Guglielmo", "Automated Test Generation from Program Documentation Encoded in Code Comments", "IEEE/ACM International Conference on Automation of Software Test (AST), pp. 46–57", [("DOI", "https://doi.org/10.1109/AST66626.2025.00012")]),
        ("Elson Kurian, Giovanni Denaro, Pietro Braione, Luca Guglielmo", "Automated Test Generation for Integration Testing", "IEEE/ACM International Conference on Automation of Software Test (AST), pp. 41–45", [("DOI", "https://doi.org/10.1109/AST66626.2025.00011")]),
        ("Rocco Gianni Rapisarda, Davide Ginelli, Diego Clerissi, Leonardo Mariani", "Test Case Generation for Dialogflow Task-Based Chatbots", "IEEE International Conference on Software Testing, Verification and Validation Workshops (ICSTW), pp. 93–102", [("DOI", "https://doi.org/10.1109/ICSTW64639.2025.10962471"), ("arXiv", "https://arxiv.org/abs/2503.05561")]),
        ("Qurban Ali, Andrea Stocco, Leonardo Mariani, Oliviero Riganelli", "OpenCat: Improving Interoperability of ADS Testing", "IEEE/ACM International Workshop on Deep Learning for Testing and Testing for Deep Learning (DeepTest), pp. 53–60", [("DOI", "https://doi.org/10.1109/DeepTest66595.2025.00013"), ("arXiv", "https://arxiv.org/abs/2502.07719")]),
        ("Maria Teresa Rossi, Leonardo Mariani, Oliviero Riganelli", "From PREVENTion to REACTion: Enhancing Failure Resolution in Naval Systems", "IEEE International Symposium on Software Reliability Engineering Workshops (ISSREW), pp. 83–88", [("DOI", "https://doi.org/10.1109/ISSREW67781.2025.00050"), ("arXiv", "https://arxiv.org/abs/2508.15584")]),
        ("Diego Clerissi, Elena Masserini, Daniela Micucci, Leonardo Mariani", "Towards Multi-Platform Mutation Testing of Task-Based Chatbots", "IEEE International Symposium on Software Reliability Engineering Workshops (ISSREW), pp. 205–208", [("DOI", "https://doi.org/10.1109/ISSREW67781.2025.00073"), ("arXiv", "https://arxiv.org/abs/2509.01389")]),
        ("Elena Masserini, Daniela Micucci, Leonardo Mariani", "Bug Whispering: Towards Audio Bug Reporting", "IEEE International Symposium on Software Reliability Engineering Workshops (ISSREW), pp. 107–108", [("DOI", "https://doi.org/10.1109/ISSREW67781.2025.00055")]),
        ("Davide Mancino, Alberto Leporati, Marco Viviani, Giovanni Denaro", "Decentralization or Favoritism? An Analysis of Ethereum Transactions and Maximal Extractable Value Strategies", "IEEE International Conference on Blockchain and Cryptocurrency (ICBC), pp. 330–338", [("DOI", "https://doi.org/10.1109/ICBC64466.2025.11114553")]),
        ("Davide Mancino, Alberto Leporati, Marco Viviani, Giovanni Denaro", "A Role and Reward Analysis in Off-chain Mechanisms for Executing MEV Strategies in Ethereum Proof-of-Stake", "Distributed Ledger Technologies, 4(3), pp. 1–23", [("DOI", "https://doi.org/10.1145/3672405")]),
        ("Arianna Fedeli, Amleto Di Salle, Daniela Micucci, Luciana Brasil Rebelo dos Santos, Maria Teresa Rossi, Leonardo Mariani, Ludovico Iovino", "How Low-Code Platforms Support Process Digital Twins", "Italian Conference on ICT for Smart Cities and Communities (I-CiTies)", [("BOA", "https://boa.unimib.it/handle/10281/562183")]),
    ],
    2024: [
        ("Giovanni Denaro, Noura El Moussa, Rahim Heydarov, Francesco Lomio, Mauro Pezzè, Ketai Qiu", "Predicting Failures of Autoscaling Distributed Applications", "Proceedings of the ACM on Software Engineering, 1 (FSE), pp. 1960–1981", [("DOI", "https://doi.org/10.1145/3660794")]),
        ("Diego Clerissi, Giovanni Denaro, Marco Mobilio, Leonardo Mariani", "Guess the State: Exploiting Determinism to Improve GUI Exploration Efficiency", "IEEE Transactions on Software Engineering, 50(4), pp. 836–853", [("DOI", "https://doi.org/10.1109/TSE.2024.3366586")]),
        ("Diego Clerissi, Giovanni Denaro, Marco Mobilio, Leonardo Mariani", "DBInputs: Exploiting Persistent Data to Improve Automated GUI Testing", "IEEE Transactions on Software Engineering, 50(9), pp. 2412–2436", [("DOI", "https://doi.org/10.1109/TSE.2024.3439002")]),
        ("Farideh Khalili, Leonardo Mariani, Ali Mohebbi, Mauro Pezzè, Valerio Terragni", "Semantic Matching in GUI Test Reuse", "Empirical Software Engineering, 29(3), article 70", [("DOI", "https://doi.org/10.1007/s10664-023-10406-8")]),
        ("Luca Guglielmo, Leonardo Mariani, Giovanni Denaro", "Measuring Software Testability via Automatically Generated Test Cases", "IEEE Access, 12, pp. 63904–63916", [("DOI", "https://doi.org/10.1109/ACCESS.2024.3396625")]),
        ("Marco Mobilio, Oliviero Riganelli, Daniela Micucci, Leonardo Mariani", "FILO: Automated FIx-LOcus Identification for Android Framework Compatibility Issues", "Information, 15(8), article 423", [("DOI", "https://doi.org/10.3390/info15080423")]),
        ("Elena Masserini, Davide Ginelli, Daniela Micucci, Daniela Briola, Leonardo Mariani", "Anonymizing Test Data in Android: Does It Hurt?", "5th ACM/IEEE International Conference on Automation of Software Test (AST), pp. 88–98", [("DOI", "https://doi.org/10.1145/3644032.3644463")]),
        ("Qurban Ali, Oliviero Riganelli, Leonardo Mariani", "Testing in the Evolving World of DL Systems: Insights from Python GitHub Projects", "IEEE International Conference on Software Quality, Reliability and Security (QRS), pp. 25–35", [("DOI", "https://doi.org/10.1109/QRS62785.2024.00013")]),
        ("Federico Alessi, Alessandro Tundo, Marco Mobilio, Oliviero Riganelli, Leonardo Mariani", "ReProbe: An Architecture for Reconfigurable and Adaptive Probes", "21st IEEE International Conference on Software Architecture Companion (ICSA-C), pp. 175–178", [("DOI", "https://doi.org/10.1109/ICSA-C63560.2024.00037"), ("arXiv", "https://arxiv.org/abs/2403.12703")]),
        ("Michael Ferdinando Urrico, Diego Clerissi, Leonardo Mariani", "MutaBot: A Mutation Testing Approach for Chatbots", "46th IEEE/ACM International Conference on Software Engineering: Companion Proceedings (ICSE-Companion), pp. 79–83", [("DOI", "https://doi.org/10.1145/3639478.3640032"), ("arXiv", "https://arxiv.org/abs/2401.10372")]),
        ("Vincenzo Corso, Leonardo Mariani, Daniela Micucci, Oliviero Riganelli", "Assessing AI-Based Code Assistants in Method Generation Tasks", "46th IEEE/ACM International Conference on Software Engineering: Companion Proceedings (ICSE-Companion), pp. 380–381", [("DOI", "https://doi.org/10.1145/3639478.3643122"), ("arXiv", "https://arxiv.org/abs/2402.09022")]),
        ("Diego Clerissi, Maurizio Leotta, Filippo Ricca", "A Gaming Quest to Improve Web Locators Robustness", "3rd ACM International Workshop on Gamification in Software Development, Verification, and Validation (Gamify), pp. 10–17", [("DOI", "https://doi.org/10.1145/3678869.3685684")]),
        ("Daniel Russo, Sebastian Baltes, Niels van Berkel, Paris Avgeriou, Fabio Calefato, et al. (35 authors, including Mauro Pezzè)", "Generative AI in Software Engineering Must Be Human-Centered: The Copenhagen Manifesto", "Journal of Systems and Software, 216, article 112115", [("DOI", "https://doi.org/10.1016/j.jss.2024.112115")]),
        ("Mauro Pezzè", "Editorial: Toward the Future with Eight Issues Per Year", "ACM Transactions on Software Engineering and Methodology, 33(1)", [("DOI", "https://doi.org/10.1145/3637444")]),
        ("Mauro Pezzè", "Editorial: ICSE and the Incredible Contradictions of Software Engineering", "ACM Transactions on Software Engineering and Methodology, 33(4), article 83", [("DOI", "https://doi.org/10.1145/3656301")]),
        ("Mauro Pezzè", "Editorial: The End of the Journey", "ACM Transactions on Software Engineering and Methodology, 33(8), article 222", [("DOI", "https://doi.org/10.1145/3705711")]),
        ("Alessandro Tundo, Marco Mobilio, Oliviero Riganelli, Leonardo Mariani", "Monitoring Probe Deployment Patterns for Cloud-Native Applications: Definition and Empirical Assessment", "IEEE Transactions on Services Computing", [("IEEE Xplore", "https://ieeexplore.ieee.org/abstract/document/10380718")]),
        ("Oliviero Riganelli, Daniela Micucci, Leonardo Mariani", "Automatic Testing of Runtime Enforcers with Test4Enforcers", "Journal of Systems and Software, 210", [("ScienceDirect", "https://www.sciencedirect.com/science/article/pii/S0164121223003448")]),
        ("Ioana Daniela Fagadau, Leonardo Mariani, Daniela Micucci, Oliviero Riganelli", "Analyzing Prompt Influence on Automated Method Generation: An Empirical Study with Copilot", "32nd IEEE/ACM International Conference on Program Comprehension (ICPC)", [("DOI", "https://doi.org/10.1145/3643916.3644402"), ("arXiv", "https://arxiv.org/abs/2402.08430")]),
        ("Vincenzo Corso, Leonardo Mariani, Daniela Micucci, Oliviero Riganelli", "Generating Java Methods: An Empirical Assessment of Four AI-Based Code Assistants", "32nd IEEE/ACM International Conference on Program Comprehension (ICPC)", [("DOI", "https://doi.org/10.1145/3643916.3644409"), ("arXiv", "https://arxiv.org/abs/2402.08431")]),
    ],
}

pubs_body = page_hero("Publications", "Selected recent publications of LTA members. Complete lists are available on <a href=\"https://boa.unimib.it/\">BOA</a>, the institutional repository of the University of Milano-Bicocca.")
pubs_body += '<section><div class="container"><div class="filter"><input type="search" id="pub-filter" placeholder="Filter by author, title, or venue" aria-label="Filter publications"></div>'
for year in sorted(PUBS, reverse=True):
    pubs_body += f'<div class="year"><h2>{year}</h2><ul class="pub">'
    for authors, title, venue, links in PUBS[year]:
        l = "".join(f'<a href="{u}">{escape(t)}</a>' for t, u in links)
        v = f'<span class="venue">{escape(venue)}</span>, {year}. ' if venue else f"{year}. "
        pubs_body += f'<li><span class="title">{escape(title)}</span><span class="authors">{escape(authors)}</span>{v}<span class="links">{l}</span></li>'
    pubs_body += "</ul></div>"
pubs_body += '<p class="section-intro">Publication lists on BOA: <a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv=105134">Mauro Pezzè</a> · <a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv=105348">Leonardo Mariani</a> · <a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv=105399">Giovanni Denaro</a> · <a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv=107656">Oliviero Riganelli</a> · <a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv=106530">Pietro Braione</a> · <a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv=121445">Luca Guglielmo</a> · <a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv=262325">Diego Clerissi</a> · <a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv=270919">Elson Kurian</a> · <a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv=347597">Benedetta Donato</a> · <a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv=261587">Jacopo Maltagliati</a> · <a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv=287691">Elena Masserini</a> · <a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv=249625">Francesco Morano</a> · <a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv=285208">Enea Raffaele Ilario Papaleo</a> · <a href="https://boa.unimib.it/cris/rp/details.htm?lt=ugovIDAB&amp;lv=302132">Francesco Refolli</a></p>'
pubs_body += """</div></section>
<script>
const f = document.getElementById('pub-filter');
f.addEventListener('input', () => {
  const q = f.value.trim().toLowerCase();
  document.querySelectorAll('.pub li').forEach(li => {
    li.style.display = !q || li.textContent.toLowerCase().includes(q) ? '' : 'none';
  });
  document.querySelectorAll('.year').forEach(y => {
    const any = [...y.querySelectorAll('li')].some(li => li.style.display !== 'none');
    y.style.display = any ? '' : 'none';
  });
});
</script>"""

PAGES = [
    ("index.html", "Home", "The Laboratory of Software Testing and Analysis (LTA) at the University of Milano-Bicocca studies software testing, program analysis, and AI for software engineering.", home),
    ("people.html", "People", "Faculty, researchers, and students of the LTA lab at the University of Milano-Bicocca.", people_body),
    ("projects.html", "Projects", "National and international research projects of the LTA lab.", projects_body),
    ("tools.html", "Tools", "Tools and datasets released by the LTA lab.", tools_body),
    ("publications.html", "Publications", "Selected recent publications of the LTA lab.", pubs_body),
]

for fn, title, desc, body in PAGES:
    with open(fn, "w", encoding="utf-8") as fh:
        fh.write(page(fn, title, desc, body))
    print("wrote", fn)
