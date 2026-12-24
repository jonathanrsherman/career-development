"""Worked example: builds cl.json, r1.json, r2.json (the plans used for the Nov 17, 2026 OpenAI
Enablement Lead, Government package). Run with the skill .venv python from this folder."""
import json, docx
import os
T=os.path.expanduser('~/Documents/Skills/job-application-tailor/assets/')
def w(name, paras): json.dump({"paragraphs":paras}, open(name,'w'), indent=1, ensure_ascii=False)
F=lambda i,**k: dict({"from":i},**k)

# ---------- Cover letter ----------
cl=[F(0),F(1,text="17 November 2026"),F(2),
 F(3,text="Attn: Skylar Buschinski"),F(4,text="OpenAI"),F(5,text="901 F St NW"),F(5,text="Washington, DC 20004"),
 F(6),F(7,text="Dear Skylar Buschinski,"),F(8),
 F(9,text="I am writing to apply for the Enablement Lead, Government role on OpenAI for Government’s Adoption, Innovation, and Transformation team. For the past three years I have done a version of this work myself: teaching colleagues to use ChatGPT and other AI tools in their daily work, then helping federal teams move AI into production. I would like to bring that experience to the public servants OpenAI supports."),
 F(10),
 F(11,text="At the World Economic Forum, I delivered company-wide training on ChatGPT, ForumGPT, and Microsoft Copilot in partnership with OpenAI for more than 200 participants. I designed AI agents for 30+ staff around real workflows such as leadership remarks, live production, and support, and convened US and Geneva stakeholders to govern and test more than 400 beta versions before release. I also directed Level 1 support for more than 1,000 employee and constituent inquiries, which showed me where adoption stalls and what people need to keep going."),
 F(12),
 F(13,text="My federal background helps me earn credibility with the audiences this role serves. At Thread AI, I led technical discovery with federal CTOs, owned deployments across more than 10 federal use cases, and helped the team reach the finals of an NDIA hackathon. At Deloitte, I created an FBI RPA Center of Excellence, supported a $50 million USPTO intelligent-automation program, and coordinated IT modernization across eight federal agencies. Earlier work for the DoD CIO and DISA, along with internships at USTR, the State Department, Commerce, and the U.S. House, taught me how government operates day to day."),
 F(14),
 F(15,text="At OpenAI, I would focus on turning ChatGPT Enterprise and Agents into lasting habits: onboarding sessions and workflow labs for front-line staff, executive briefings for leaders, and champion networks that share what works. I would track activation and sustained usage, bring what public servants tell me back to Product, and turn recurring patterns into playbooks other agencies can reuse. Thank you for your consideration. I would welcome the chance to discuss how I can help OpenAI’s government customers use AI confidently and responsibly."),
]+[F(i) for i in range(16,23)]
w('cl.json',cl)

# ---------- 1-page ----------
r1=[F(0),F(1),F(2),
 F(3,text="AI enablement and adoption leader with 10+ years helping government and enterprise organizations turn new technology into everyday workflows. At the World Economic Forum, delivered company-wide ChatGPT, ForumGPT, and MS Copilot training with OpenAI for 200+ participants and convened US and Geneva stakeholders to govern and test AI agents across 400+ beta versions. At Thread AI, led technical discovery with federal CTOs and deployments across 10+ federal use cases. Former Deloitte and Booz Allen consultant supporting the FBI, USPTO, DoD CIO, and DISA. Translates complex AI capabilities into clear, practical guidance for senior leaders, technical teams, and front-line staff."),
 F(4),F(5),F(6),
 # Thread AI (clone of WEF block)
 F(7,lr=["Thread AI","New York, NY"]),
 F(8,lr=["Forward Deployed Engineer, Public Sector Team","July 2026 – October 2026"]),
 F(9,text="Led technical discovery with federal CTOs, mapping data flows, security requirements, and deployment architectures"),
 F(9,text="Owned Lemma AI deployment across 10+ federal use cases, building governed production pathways for agencies"),
 F(9,text="Advanced Thread AI to NDIA hackathon finalist, developing 10 AI use cases and demonstrations for defense stakeholders"),
 F(12),
 F(7),
 F(8,lr=["Digital Success Partner, AI Adoption & Transformation","June 2023 – July 2026"]),
 F(10,text="Delivered company-wide training on ChatGPT, ForumGPT, and MS Copilot in partnership with OpenAI for 200+ participants"),
 F(9,text="Designed AI agents for 30+ staff using OpenAI, AgentForce, and Chainlit, governing 400+ beta versions with US and Geneva teams"),
 F(11,text="Directed Level 1 Support resolving 1K+ employee and constituent inquiries via Salesforce across global Forum programs"),
 F(11,text="Launched the Forum Spaces Centre of Excellence for 12+ external initiatives and sponsors, including INGKA Group"),
 F(18),
 F(19),F(20),
 F(21),F(23),
 F(24),
 F(25),F(26),
 F(27,text="Created an agency-wide RPA Center of Excellence and documented 750+ NIST 800-53 control responses for the FBI"),
 F(28,text="Supported a 5-year, $50M USPTO intelligent-automation BPA and coordinated IT modernization across 8+ federal agencies"),
 F(29,text="Founded the firm’s Music Industry Practice and grew it to 700+ practitioners across 10 countries and 20+ clients"),
 F(30),
 F(31),F(32),
 F(33,text="Audited policies and procedures for $4B+ in Fourth Estate Agency IT expenditures for the DoD CIO"),
 F(34,text="Created configuration tutorials guiding iOS and Android users through mobile application updates for DISA"),
 F(36),
 F(37,lr=["U.S. Department of Defense (Contractor)","Washington, DC"]),
 F(38,lr=["Program Manager","December 2015 – May 2017"]),
 F(39),
 F(41),
 F(42),F(43),F(45),
 F(46),F(47),F(48),F(49),F(50),F(51),F(52),F(53),F(54),F(55),F(56),
 F(57,text=["Certifications:"," ","Business Chemistry Facilitator (June 2019); Agile Foundations/Scrum Master (Oct 2019); ITIL v.3 Foundations (Aug 2017); UC Berkeley Effective Writing (Oct 2024)"]),
 F(58),
 F(59,text=["Memberships:"," Toastmasters International Club Officer (June 2024), Recording Academy Professional Member (June 2022)","",""]),
 F(58),
 F(59,text=["Internships:"," Office of the U.S. Trade Representative; United Nations (UNRWA); U.S. Department of State; U.S. Department of Commerce; U.S. House of Representatives; Woodrow Wilson International Center for Scholars","",""]),
 F(60),
 F(61,text=["Skills:"," ","Artificial Intelligence & Agents ","(","OpenAI ChatGPT, Microsoft Copilot, ForumGPT, Anthropic Claude, Salesforce AgentForce, Chainlit, Gemini for Workspace, ElevenLabs","); ","Data Analytics & Business Intelligence"," (","SQL, Python, Oracle Analytics Cloud, Tableau, Power BI, MicroStrategy, AWS, PostgreSQL","); and ","Technology Platforms & Tools"," (","Salesforce (Case Mgmt, Marketing Cloud), ServiceNow, Azure DevOps, Jira, Confluence, SharePoint, GitHub, Splunk, OKTA",")"]),
 F(62),F(63),
]
w('r1.json',r1)

# ---------- 2-page ----------
d=docx.Document(T+'resume-2page-template.docx'); P=d.paragraphs
sk=[r.text for r in P[90].runs]
orig=[r.text for r in P[90].runs]
slots=[i for i,t in enumerate(sk) if i>0 and t.strip().endswith(':')]
content={}
for i in slots:
    j=i+1
    while not sk[j].strip(): j+=1
    content[sk[i].strip()]=(i,j)
C=lambda k: sk[content[k][1]]
order=[("AI Platforms:","OpenAI ChatGPT, Microsoft Copilot, ForumGPT, Anthropic Claude, Salesforce AgentForce, Chainlit, Gemini for Workspace, ElevenLabs"),
 ("Enablement & Change:","User training, workshop facilitation, configuration tutorials, executive presentations, stakeholder management, requirements discovery, workflow design, KPI reporting, and production support"),
 ("Federal Compliance:","NIST 800-53, FedRAMP, FITARA, Security Technical Implementation Guides (STIG), Federal Acquisition Regulations (FAR)"),
 ("Project Management:",C("Project Management:")),("Microsoft Suite:",C("Microsoft Suite:")),("Enterprise Systems:",C("Enterprise Systems:")),
 ("Business Intelligence:",C("Business Intelligence:")),("Data Management:",C("Data Management:")),("Coding:",C("Coding:")),
 ("Cybersecurity:","Splunk, OKTA"),("Design:",C("Web Design:")),("Social Media:",C("Social Media:"))]
assert len(order)==len(slots)
new=list(sk)
for (cat,txt),i in zip(order,slots):
    i,j=content[sk[i].strip()]
    new[i]=cat+(" " if sk[i].endswith(" ") else ""); new[j]=txt
sk=new
c=[k for k,x in enumerate(sk) if x.strip().startswith('Cybersecurity')][0]; sk[c-1]='; '
mem=[r.text for r in P[88].runs]; mem[5]=", FIFA World Cup 2026 New York/New Jersey Credentialed Host City Volunteer (Summer 2026)"
intern=[r.text for r in P[71].runs]; intern[0]="Internships"; intern[1]=":"
th=[r.text for r in P[18].runs]

r2=[F(0),F(1),F(2),
 F(3,text="AI Enablement and Adoption Leader with 10+ years of experience helping government agencies and global organizations move from AI exploration to confident, everyday use. At the World Economic Forum, delivered company-wide training on ChatGPT, ForumGPT, and MS Copilot in partnership with OpenAI for 200+ participants, designed AI agents for 30+ staff, and convened US and Geneva stakeholders to govern and test 400+ beta versions. At Thread AI, led technical discovery with federal CTOs and deployments across 10+ federal use cases. At Deloitte, created an FBI RPA Center of Excellence, supported a $50M USPTO intelligent-automation program, and coordinated IT modernization across 8+ federal agencies. Earlier roles supported the DoD CIO, DISA, and the State Department. Skilled at translating complex AI capabilities into clear training, tutorials, and briefings for front-line staff, technical teams, and senior leaders."),
 F(4),F(5),F(6),
 F(17), F(18,lr=["Forward Deployed Engineer, Public Sector Team","July 2026 – October 2026"]),
 F(22,text="Led technical discovery with federal CTOs, mapping data flows, security requirements, and deployment architectures"),
 F(23,text="Owned Lemma AI deployment across 10+ federal use cases, architecting governed production pathways for agencies"),
 F(19,text="Architected AI workflows across 5+ mission domains, including OSINT, GEOINT, defense logistics, and intelligence operations"),
 F(20,text="Advanced Thread AI to NDIA hackathon finalist, developing 10 AI use cases and demonstrations for defense stakeholders"),
 F(21,text="Drove federal GTM across 8+ organizations, advancing capture, partnerships, demonstrations, and funded opportunities"),
 F(24),
 F(25),F(26),
 F(31,text="Delivered company-wide training on ChatGPT, ForumGPT, and MS Copilot in partnership with OpenAI for 200+ participants"),
 F(30),F(28),F(29),F(32),F(33),F(27),F(34),F(35),
 F(36),
 F(37),F(38),F(41),F(42),F(39),F(40),F(43),
 F(44),
 F(45),F(46),F(48),F(49),F(53),F(51),F(54),F(47),F(50),
 F(55),
 F(56),F(57),F(59),F(58),F(60),F(61),F(62),
 F(63),
 F(56,lr=["U.S. Department of Defense (Contractor)","Washington, DC"]),
 F(57,lr=["Program Manager","December 2015 – May 2017"]),
 F(58,text="Transmitted 2,500+ letters from 500+ Members of Congress to DoD and maintained 13K+ engagement records"),
 F(58,text="Retrieved 100+ process improvements for executive presentations and leadership dashboards from a SQL-based archive"),
 F(63),
 F(64),F(65),F(68),F(66),F(67),F(69),
 F(70),F(71,text=intern),
]+[F(i) for i in range(72,88)]+[F(88,text=mem),F(89),F(90,text=sk)]
w('r2.json',r2)
print(th)
