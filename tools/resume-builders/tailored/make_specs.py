import json, os

# Edited for GitHub: phone, email and postcode removed, and one former
# employer's work details held back. Set RESUME_CONTACT locally before building.
contact = os.environ.get("RESUME_CONTACT", "[City] ● [Phone] ● [Email] ● [LinkedIn]")
HELD = "[Bullets held back from this repo]"

consulting = ("Executive Office of the President, Office of the U.S. Trade Representative, Ambassador Office Intern (September-December 2013); "
    "United Nations Relief and Works Agency for Palestine Refugees (UNRWA), Communications Intern (May-August 2013); "
    "U.S. Department of State, Bureau of Near East Affairs, Management Intern (September-December 2012); "
    "Woodrow Wilson International Center for Scholars, International Trade Intern (May-August 2012); "
    "U.S. Department of Commerce, International Trade Administration, Strategic Partnerships Intern (January-May 2012); "
    "Office of U.S. Congresswoman Chellie M. Pingree, Congressional Intern (July-August 2011); "
    "Office of U.S. Congressman Michael H. Michaud, Congressional Intern (September-December 2010)")

education = [
    ("Georgetown University, School of Continuing Studies", "New York, NY",
     "Master’s degree in Technology Management/Graduate Certificate in Global Competitive Intelligence", "Graduated Summer 2024"),
    ("American University, School of International Service", "Washington, DC",
     "Bachelor’s degree in International Relations", "Graduated December 2013"),
    ("School of Oriental and African Studies (SOAS), University of London", "London, UK",
     "Certificate in International Diplomacy", "Graduated May 2013"),
]

certs = ("ITIL v.3 2011 Foundations, AXELOS Global Best Practice (August 2017); Business Chemistry Facilitator Certification (June 2019); "
    "Agile Foundations/Scrum Master Training (October 2019); University of California (U.C.), Berkeley Effective Writing in the Workplace Course (October 2024); "
    "Top Secret Clearance from U.S. Department of Defense (June 2017)")
memberships = ("Recording Academy Professional Member (June 2022), Toastmasters International Club Officer (June 2024), "
    "FIFA World Cup 2026 New York/New Jersey Host City Manager (July 2026)")

base_skills_tail = ("Business Intelligence: Oracle Analytics Cloud (OAC), SAP Business Objects, Power BI, Tableau, MicroStrategy, IBM SPSS Statistics, Google Analytics, Chartmetric, LexisNexis, Bloomberg BNA; "
    "Data Management: SQL, PostgreSQL, Oracle Database, Amazon Web Services (AWS), DataGrip, MS Access, Salesforce Marketing Cloud, Oracle NetSuite; "
    "Coding: SQL, Python, VBA, R Language, HTML, API Integration, GitHub, Azure DevOps Server; "
    "Enterprise Systems: Rightsline, SAP S/4 HANA, SAP BRIM, Oracle NetSuite, Microsoft Dynamics, Salesforce (Case Management, Marketing Cloud, AgentForce), ServiceNow; "
    "Project Management: Atlassian Jira, Confluence, Trello, LucidChart, Jira Service Manager, Asana, Slack, Zoom, Microsoft Teams; "
    "Web Design: Adobe Photoshop, Illustrator, After Effects, Lightroom, Canva, Figma, TechSmith Snagit; "
    "Financial Management: SAP Concur, Intuit QuickBooks, ADP Workforce Now, Oracle NetSuite; "
    "Music Production: Ableton Live, Logic Pro, Propellerhead Reason")

rr = dict(company="Return Records", location="New York, NY",
          title="Chief Executive Officer, AI-Powered Digital Asset Management", dates="June 2021 – Present")
thread = dict(company="Thread AI", location="New York, NY",
              title="AI Deployment Lead, Public Sector Team", dates="July 2026 – Present")
wef = dict(company="World Economic Forum", location="New York, NY",
           title="Digital Success Partner, AI Adoption & Transformation", dates="June 2023 – July 2026")
sx = dict(company="SoundExchange", location="New York, NY",
          title="Senior Business Analyst, Digital Rights Management", dates="November 2021 – May 2023")
dt = dict(company="Deloitte Consulting LLP", location="Washington, DC",
          title="Technology Strategy Consultant, Media & Entertainment", dates="March 2019 – October 2021")
bah = dict(company="Booz Allen Hamilton", location="Washington, DC",
           title="Technology Senior Consultant, Business Intelligence & Machine Learning", dates="May 2017 – March 2019")
icf = dict(company="ICF International", location="Washington, DC",
           title="Research Technician, Business Process Management", dates="May 2014 – April 2015")

icf_b = ["Audited contractor billing for compliance with Federal Acquisition Regulations (FAR) standards",
         "Built MS Access databases to track office-space allocation and calculate government employee travel expenses",
         "Used SQL queries to monitor operational compliance for IT security, executive meetings, and badge requests"]
bah_b = ["Audited IT policies and procedures covering $4B+ in Fourth Estate Agency expenditures for the DoD CIO",
         "Documented Service Desk procedures for application installation on 30,000+ devices in DISA’s mobility program",
         "Created configuration tutorials to guide iOS and Android users through mobile application updates",
         "Queried 50+ Security Technical Implementation Guides in SQL to assess FedRAMP compliance"]
sx_b = ["Led rights-data migration to Oracle Analytics Cloud (OAC) across 650+ tables and 59+ million musical works",
        "Tested 6,000+ lines of SQL code supplying musical works rights information to the Mechanical Licensing Collective (MLC)",
        "Designed rights-data reports and visualizations to assess matching performance against key performance indicators (KPIs)",
        "Analyzed streaming provider usage reports for 13,000+ works in a CMO catalog, supporting music rights and royalty operations"]

# ---------------- Version A: AI Deployment ----------------
A = dict(contact=contact, consulting=consulting, education=education, certs=certs, memberships=memberships)
A["summary"] = ("AI Deployment Leader with 10+ years across management consulting, enterprise platforms, and AI adoption. "
    "Owns AI deployments end to end, from technical discovery and workflow design through onboarding, training, adoption, and expansion. "
    "At the World Economic Forum, governed, tested, and deployed enterprise AI agents from 400+ beta versions and trained 200+ participants on "
    "MS Copilot, ForumGPT, and ChatGPT with OpenAI. Former Deloitte and Booz Allen consultant who managed complex client engagements across "
    "8+ federal agencies and top media clients including Sony, Spotify, and BMG.")
A["jobs"] = [
    dict(thread, bullets=[HELD]),
    dict(wef, bullets=[
        "Convened US and Geneva stakeholders to govern, test, and deploy enterprise AI agents from 400+ beta versions",
        "Delivered company-wide AI adoption training on MS Copilot, ForumGPT, and ChatGPT with OpenAI for 200+ participants",
        "Designed AI agents for 30+ staff members to address workflow needs in leadership remarks, live production, and support",
        "Directed Level 1 support for 1K+ constituent and employee inquiries, coordinating issue resolution through Salesforce",
        "Migrated 1.1K+ initiatives in Salesforce from legacy project records to new initiative and community record types",
        "Led 150+ stakeholder design calls for websites addressing AI, RPA, blockchain, sustainability, and urbanization",
        "Provided onsite digital support to 5K+ event participants, resolving operational issues at major Forum meetings"]),
    dict(rr, bullets=[
        "Developed AI agents for Music Discovery and Label Operations to review and respond to 200+ demo and vendor submissions",
        "Partnered with 40+ sponsors like The Orchard, Sony Music Group, Groover, LabelRadar, SoundExchange, Proton Radio, and The Beam",
        "Distributed and produced 50+ albums totaling 3M+ Spotify streams with features in EDM.com, EDM Identity, and Blisspop",
        "Managed 15 interns over 5 years among 400+ applicants from top programs like USC, NYU, Columbia, Vanderbilt, and Berklee"]),
    dict(sx, bullets=sx_b),
    dict(dt, bullets=[
        "Built an AI-based live-events CRM that secured an $800K+ marketing capability assessment for a global concert promoter",
        "Created an agency-wide RPA Center of Excellence and documented 750+ NIST 800-53 control responses for the FBI",
        "Coordinated IT modernization & BI strategy across 8+ Federal Agencies (DoD, FBI, Commerce, Ginnie Mae, State Dept, LOC)",
        "Supported a 5-year, $50M USPTO intelligent-automation BPA and a $15M ATF program management contract",
        "Led Digital Rights Management (DRM) implementation strategy for RightsLine at top music clients like Sony, Spotify, and BMG",
        "Trained a global media company’s CFO in connection with a $250K+ investment to rebuild digital rights management systems",
        "Designed technology strategies and product roadmaps for a cloud provider and an enterprise data warehouse provider",
        "Founded Deloitte’s music and entertainment practice, growing it to 700+ practitioners across 10 countries and 20+ clients"]),
    dict(bah, bullets=bah_b),
    dict(icf, bullets=icf_b),
]
A["skills"] = ("AI Deployment & Adoption: Technical discovery, AI agent design and governance, workflow design, onboarding, user training, "
    "adoption and change management, stakeholder management, requirements discovery, KPI reporting, and production support; "
    "AI Platforms: ChatGPT with OpenAI, MS Copilot, ForumGPT, Salesforce AgentForce; " + base_skills_tail)

# ---------------- Version B: Sponsorship & Events ----------------
B = dict(contact=contact, consulting=consulting, education=education, certs=certs, memberships=memberships)
B["summary"] = ("Partnerships, sponsorship, and live events leader with 10+ years across media, music, and enterprise technology. "
    "As CEO of Return Records, partnered with 40+ sponsors including The Orchard and Sony Music Group and sponsored 50+ events in NYC and Miami "
    "with 7.2K+ attendees, $300K+ in revenue, and 8.7M+ social media impressions. At the World Economic Forum, launched the Forum Spaces "
    "Centre of Excellence for 12+ external initiatives and sponsors and produced the Annual Meeting 2026 livestream, reaching 40M+ viewers. "
    "At Deloitte, built an AI-based live-events CRM that secured an $800K+ marketing capability assessment for a global concert promoter.")
B["jobs"] = [
    dict(rr, bullets=[
        "Partnered with 40+ sponsors like The Orchard, Sony Music Group, Groover, LabelRadar, SoundExchange, Proton Radio, and The Beam",
        "Sponsored 50+ events in NYC and Miami with 7.2K+ attendees, $300K+ in revenue, and 8.7M+ social media impressions",
        "Hosted 2 songwriting camps in NYC attracting 800+ applicants, 70+ participants, 8 panelists, and producing 7 demos",
        "Signed or collaborated with 70+ global artists with 250K+ monthly Spotify listeners and 1M+ social media followers",
        "Distributed and produced 50+ albums totaling 3M+ Spotify streams with features in EDM.com, EDM Identity, and Blisspop",
        "Managed 15 interns over 5 years among 400+ applicants from top programs like USC, NYU, Columbia, Vanderbilt, and Berklee",
        "Developed AI agents for Music Discovery and Label Operations to review and respond to 200+ demo and vendor submissions"]),
    dict(thread, bullets=[HELD]),
    dict(wef, bullets=[
        "Produced the Annual Meeting 2026 livestream, reaching 40M+ viewers and contributing to 150M+ global impressions",
        "Launched the Forum Spaces Centre of Excellence for 12+ external initiatives and sponsors including INGKA Group",
        "Provided onsite digital support to 5K+ event participants, resolving operational issues at major Forum meetings",
        "Led 150+ stakeholder design calls for websites addressing AI, RPA, blockchain, sustainability, and urbanization",
        "Migrated 1.1K+ initiatives in Salesforce from legacy project records to new initiative and community record types",
        "Delivered company-wide training on MS Copilot, ForumGPT, and ChatGPT with OpenAI for 200+ participants"]),
    dict(dt, bullets=[
        "Built an AI-based live-events CRM that secured an $800K+ marketing capability assessment for a global concert promoter",
        "Founded Deloitte’s music and entertainment practice, growing it to 700+ practitioners across 10 countries and 20+ clients",
        "Led Digital Rights Management (DRM) implementation strategy for RightsLine at top music clients like Sony, Spotify, and BMG",
        "Trained a global media company’s CFO in connection with a $250K+ investment to rebuild digital rights management systems",
        "Coordinated IT modernization & BI strategy across 8+ Federal Agencies (DoD, FBI, Commerce, Ginnie Mae, State Dept, LOC)"]),
    dict(sx, bullets=sx_b[1:3] + [sx_b[3]]),
    dict(bah, bullets=bah_b[:2]),
    dict(icf, bullets=icf_b[:2]),
]
B["skills"] = ("Sponsorship & Events: Sponsor acquisition and partner management, event production and promotion, livestream production, "
    "artist and talent relations, audience and impression reporting, KPI reporting, stakeholder management, and revenue tracking; "
    "Social Media: Facebook Business Suite, YouTube Creator Studio, Google Analytics, WordPress, Canva; " + base_skills_tail)

json.dump(A, open("spec_A.json", "w"))
json.dump(B, open("spec_B.json", "w"))
print("ok")
