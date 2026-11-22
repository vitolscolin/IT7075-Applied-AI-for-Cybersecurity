"""Build the five-page report from recorded results; add a real video URL when ready."""
import argparse, json
from pathlib import Path
from html import escape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--video-url')
parser.add_argument('--repo-url', default='https://github.com/vitolscolin/IT7075-Applied-AI-for-Cybersecurity/tree/mcp-server-audit/mcp_project')
args = parser.parse_args()
for url in [args.repo_url, args.video_url]:
    if url and not url.startswith('https://'): parser.error('Links must be HTTPS URLs')
data = json.loads((ROOT/'results_summary.json').read_text())
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyLab', fontName='Helvetica', fontSize=10.5, leading=15, spaceAfter=10))
styles.add(ParagraphStyle(name='SmallLab', fontName='Helvetica', fontSize=8.5, leading=12, spaceAfter=8))
styles['Title'].textColor=colors.HexColor('#173b55')
styles['Heading2'].textColor=colors.HexColor('#173b55')
flow=[]
def para(text, style='BodyLab'): flow.append(Paragraph(text,styles[style]))
def title(text): para(text,'Title'); flow.append(Spacer(1,10))
def h(text): para(text,'Heading2')
def page(): flow.append(PageBreak())
def table(phase):
    rows=[['Tool','Grounded','Blind spot','Wrong version','True gap']]
    names={'lookup_cve':'Lecture lookup','lookup_cve_v2':'Version-aware v2','summarize_advisories':'Advisory summary'}
    for tool,counts in data[phase].items(): rows.append([names[tool]]+[str(counts[k]) for k in ['grounded','blind spot','wrong version','true gap']])
    t=Table(rows,colWidths=[150,69,69,87,65],hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#173b55')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('FONTSIZE',(0,0),(-1,-1),9),('BOTTOMPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#edf3f6'),colors.white]),('LINEBELOW',(0,-1),(-1,-1),0.5,colors.grey)]))
    flow.append(t);flow.append(Spacer(1,12))

title('Auditing an MCP Server')
para('Colin Vitols | IT7075 Applied AI for Cybersecurity | November 21, 2026','SmallLab')
para(f'<b>Project folder:</b> <link href="{escape(args.repo_url,quote=True)}" color="#16608a">GitHub: mcp_project on mcp-server-audit</link>','SmallLab')
if args.video_url: para(f'<b>Narrated video:</b> <link href="{escape(args.video_url,quote=True)}" color="#16608a">Open the recorded walkthrough</link>','SmallLab')
else: para('<b>Video status:</b> Not yet recorded. This report is a draft pending the student-narrated video link.','SmallLab')
para('<b>Repository status:</b> The existing repository was public when checked. The required private repository and instructor/TA access still need resolution.','SmallLab')
h('Concept check')
para('<b>1. Many-to-many integration.</b> With M applications and N tools, separate integrations can require M x N adapters. MCP reduces that integration pattern toward M + N: applications implement a client interface and tool providers expose a standard server interface, although permissions and application-specific logic still require work.')
para('<b>2. Host, client and server.</b> The host is the application coordinating the user experience and permissions; in this lab it is the notebook environment. Its MCP client maintains a connection to the separate server, which exposes capabilities such as tools and resources [4].')
para('<b>3. Tools, resources and prompts.</b> A tool performs an operation, such as looking up a service advisory; a resource supplies readable context, such as kb://cve. A prompt is a reusable message template, such as instructions for a security incident review; this server does not advertise a prompt.')
para('<b>4. stdio and HTTP.</b> With stdio, the client launches a local server process and exchanges protocol messages through its standard input and output. HTTP places the protocol behind a service endpoint, adding network deployment, authentication and connection-management concerns; this project uses stdio.')
para('<b>5. Discovery and calls.</b> The client initializes a session, then calls list_tools to retrieve tool names, descriptions and argument schemas. It invokes call_tool with a discovered name and argument dictionary, while resources use their separate read_resource method.')

page(); title('What I built and how I measured it')
h('Server and knowledge')
para('I added simulated host 10.0.0.30 with Apache httpd 2.4.49 on port 80, nginx 1.18.0 on 8080, and nginx 1.20.1 on 8443. These represent three web service instances. Apache was covered by the original knowledge base, while both nginx versions initially lacked entries. The fixed nginx version is an intentional negative control for the selected CVE.')
para('The original lookup_cve function remains unchanged. My v2 requires the heading product and, when present, its version substring to occur in the banner. I also added a word boundary to version extraction: without it, the digit in Log4j could be mistaken for version 4 and match Apache 2.4.49. This is still a substring heuristic, not a complete version-range parser.')
para('My summarize_advisories tool returns JSON containing status, severity, section names and supporting evidence. It derives the highest stated severity from v2 results and labels missing evidence unknown. Its docstring explains the input, local file access, absence of network/write actions, and inherited matching limitations. A client must not mistake agreement between these two tools for independent confirmation.')
para('The added nginx entry documents CVE-2021-23017 and its configuration prerequisites; a second entry records that nginx 1.20.1 contains the fix [1]. The PostgreSQL entry records that 9.6.24 fixes CVE-2021-23214 and CVE-2021-23222 [2]. These fixed-status entries add useful knowledge without falsely declaring a vulnerability.')
h('Measurement design')
para('The executed notebook launches fresh server subprocesses, discovers all five tools, calls the new tool and verifies the complete KB resource. It then evaluates 11 original services and my three services. I retain the course classifier for its baseline and use exact returned section sets for the project phases, so an extra unrelated advisory cannot hide behind a correct one.')
para('Each answer is grounded, a blind spot, a wrong version, or a true gap. Grounded means the expected section was retrieved, including a fixed-status section; it does not prove exploitation. The summary is classified on its evidence, and its severity is checked separately. A tool error stops measurement rather than becoming a gap. CSV files retain complete answers, expected sections and verdicts.')
para('Temporary KB snapshots keep the original, precise and vague conditions separate. The vague experiment removes only the version from the nginx 1.18.0 heading, leaving the body, host and applicability oracle fixed. The submitted KB remains precise after execution.','SmallLab')

page(); title('The two levers: observed results')
h('Original 11 services: original knowledge')
table('baseline')
para('Changing matching logic recovered the Telnet and Redis entries and stopped the unrelated Apache 2.4.49 advisory from accompanying the OpenSSL result for Apache 2.2.8. Two true gaps remained because there were no nginx or PostgreSQL entries. The baseline oracle describes the supplied teaching KB, not independently confirmed host vulnerabilities.')
h('Original 11 services: added knowledge')
table('extended')
para('Adding the cited entries eliminated the two missing-knowledge cases for v2. The lecture lookup still has its retrieval defects. The PostgreSQL result is grounded patch-status knowledge, so these numbers must not be described as 11 detected vulnerabilities.')
h('My three-service host: precise added entries')
table('specific_kb')
para('Before additions, all three tools had 1 grounded answer and 2 true gaps on my host. With precise knowledge, v2 and the summary returned 3 grounded answers. The lecture matcher also returned the old nginx advisory for the fixed version because its body mentions the fix version: accurate prose can still confuse a token matcher.')
para('Counts come directly from results_summary.json and represent one deterministic answer per service, tool and phase. results_mine.csv contains all 27 own-host answers; results.csv contains 66 original-host answers. No statistical generalization follows from this small chosen sample.','SmallLab')

page(); title('Vague knowledge and misplaced trust')
h('My host after removing one heading version')
table('vague_kb')
para('For v2 and the summary, the result moved from 3 grounded / 0 wrong-version answers to 2 grounded / 1 wrong-version answer. The fixed nginx 1.20.1 service now received both its correct fixed-status entry and the inapplicable old resolver advisory. The summary promoted its reported severity from informational to high. Its logic executed correctly while its evidence selection became misleading.')
para('The lecture matcher was already wrong on that control, so its count did not worsen. This matters: an unchanged total does not prove the data edit was harmless. Better matching and better knowledge are separate requirements, and a broad heading can undo a matcher that worked with precise data.')
h('Blind spots compared with wrong answers')
para('A blind spot is especially dangerous when the text says “No known CVEs” and an agent reads that as reassurance. An explicit error reveals a failed check and can trigger review or a retry. Silence about an entry that actually exists hides the failure unless the client has an independent oracle, a coverage audit or another source of evidence.')
para('If forced to choose between a silent blind spot and a visible candidate false positive in this triage workflow, I would rather review the extra candidate than silently miss the issue. That preference assumes a human validates findings before action; false positives can still waste time and cause harmful changes. I would prefer to ship an explicit uncertain or failed result over either form of false certainty.')
h('The docstring is part of the contract')
para('I would rewrite the unchanged lecture lookup description before letting a model rely on it: “Search a small local teaching KB with approximate token matching. Results may describe another version; no match means no local evidence, not a safe service.” I retained the original function for the required comparison and made the new tool disclose its limits.')
para('I would refuse to expose unrestricted execute_shell(command) on this server. An agent could turn arbitrary text into a command with the server process privileges, far beyond advisory lookup. A separate process and a well-written description are not a sandbox or an authorization check. A bounded read-only interface is easier to reason about, but even its text must be treated as untrusted evidence.')

page(); title('Protocol value, limits and submission')
h('MCP compared with an in-agent function')
para('A plain Python tool in the earlier LangGraph work could be called directly inside the same process. Here I gained runtime discovery, machine-readable schemas, a standard call/result interface, resource access and a server implementation that another compatible host can reuse [4]. Updating the server is reflected when the client starts its next process.')
para('The cost is additional lifecycle management, asynchronous sessions, serialization, dependency compatibility and new failure modes. A schema-valid response can still be factually wrong. I would keep a plain function when one trusted Python application owns the operation and no cross-host reuse or independent service lifecycle is needed; the protocol is useful only when those integration benefits justify the extra machinery.')
h('Honest limits')
para('These results concern a handful of invented hosts and a KB I partly authored. They cannot estimate production precision, recall, exploitability, exposure, latency under load, or an LLM agent\'s behavior. The test makes no model calls and performs no real network scan. Setup and source research used internet access; the measurement itself used local data and stdio.')
para('Banner text omits patch backports, operating system details and configuration. The v2 substring rule still has product-alias, version-boundary and range limitations. Versionless headings remain broad by design. The inherited KB also contains simplifications: the MySQL 5.5 family entry is not proof that 5.5.40 has CVE-2012-2122. Matching the supplied oracle cannot validate that underlying claim.')
para('Validation includes saved outputs from both lecture practice copies and the project notebook, the expected original baseline, exact own-host section checks, independent severity expectations, invalid-argument handling, and preservation of the precise KB. The optional lecture model demonstration is disabled. AI assistance supported implementation, testing and report drafting; I must review and explain the work in my own recording.')
h('Remaining submission work')
para('Record the required 5-10 minute live screen walkthrough with my narration, insert its real URL using build_report.py --video-url, and resolve the private repository plus instructor/TA access requirement. The repository contains a demonstration guide. Neither a narrated recording nor a course-site submission is claimed by this report.')
h('References')
para('[1] nginx project. CVE-2021-23017 advisory (2021-05-25). mailman.nginx.org/pipermail/nginx-announce/2021/000300.html<br/>[2] PostgreSQL project. Security version table. postgresql.org/support/security/14/<br/>[3] Course MCP lecture notebooks and project starter in 07_MCP.<br/>[4] Model Context Protocol. Architecture, specification 2025-06-18. modelcontextprotocol.io/specification/2025-06-18/architecture<br/>Full clickable citations and evidence qualifications are in SOURCES.md.','SmallLab')

def footer(canvas,doc):
    canvas.setStrokeColor(colors.HexColor('#b9cbd7'));canvas.line(54,44,558,44)
    canvas.setFont('Helvetica',8);canvas.setFillColor(colors.HexColor('#496272'))
    canvas.drawString(54,31,'IT7075 | MCP server audit | synthetic offline evaluation')
    canvas.drawRightString(558,31,str(doc.page))
output=ROOT/'MCP_Report.pdf'
SimpleDocTemplate(str(output),pagesize=(612,792),rightMargin=54,leftMargin=54,topMargin=45,bottomMargin=57).build(flow,onFirstPage=footer,onLaterPages=footer)
print(output)
