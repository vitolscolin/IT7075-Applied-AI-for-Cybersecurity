"""Mini-Project 5 — your MCP server (SIMULATED, safe, offline).

A real Model Context Protocol server built with FastMCP, exposing:

    Tools:
      port_scan(target)        simulated nmap-style scan of a lab host
      lookup_cve(service)      the LECTURE version -- naive token matching
      lookup_cve_v2(service)   product/version substring matcher -- product + version aware
      summarize_advisories(service) evidence and severity summary
      list_targets()           the hosts this server knows about
    Resource:
      kb://cve                 the CVE knowledge base as text

SAFETY / ETHICS
---------------
`port_scan` does NOT touch the network. It returns canned output for fictional lab
hosts so the project is reproducible and safe. Real scanning is shown in a comment
only, and you must run it ONLY against systems you are explicitly authorized to test.

The client launches this file over stdio, so it starts a FRESH process every time --
edit this file, re-run the client cell, and your change is live. No restart needed.
"""
import re
import json
import os
from pathlib import Path

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("cyber-recon-project", log_level="WARNING")

# --- the knowledge base: YOUR editable copy (Part 8 asks you to extend it) ----
def _kb_path():
    return Path(os.environ.get("MCP_KB_PATH", Path(__file__).with_name("project_cve_kb.md")))


def _load_kb_sections():
    """GIVEN: parse the knowledge base into {section title: full section text}."""
    path = _kb_path()
    if not path.exists():
        return {}
    sections = {}
    for chunk in path.read_text(encoding="utf8").split("#"):
        chunk = chunk.strip()
        if chunk:
            sections[chunk.splitlines()[0].strip()] = chunk
    return sections


# --- the simulated lab ------------------------------------------------------
_SIMULATED_HOSTS = {
    "10.0.0.30": [
        "80/tcp   open  http     Apache httpd 2.4.49",
        "8080/tcp open  http     nginx 1.18.0",
        "8443/tcp open  ssl/http nginx 1.20.1",
    ],
    "10.0.0.5": [
        "21/tcp   open  ftp      vsftpd 2.3.4",
        "22/tcp   open  ssh      OpenSSH 7.2p2 Ubuntu",
        "80/tcp   open  http     Apache httpd 2.4.49",
    ],
    "10.0.0.8": [
        "139/tcp  open  netbios-ssn Samba smbd 3.5.0",
        "3306/tcp open  mysql    MySQL 5.5.40",
    ],
    "10.0.0.12": [
        "23/tcp   open  telnet   Linux telnetd",
        "443/tcp  open  ssl/http Apache httpd 2.2.8 (OpenSSL 1.0.1)",
        "6379/tcp open  redis    Redis key-value store 4.0.9",
    ],
    "10.0.0.20": [
        "21/tcp   open  ftp      ProFTPD 1.3.5",
        "80/tcp   open  http     nginx 1.18.0",
        "5432/tcp open  postgres PostgreSQL 9.6.24",
    ],
}


@mcp.tool()
def port_scan(target: str) -> str:
    """Run a (simulated) network port scan of a target host and return open ports
    with detected service names and versions, in nmap style.

    SIMULATED: returns canned data for known lab hosts; no packets are sent.
    """
    if target in _SIMULATED_HOSTS:
        header = f"Nmap scan report for {target}\nPORT     STATE SERVICE  VERSION"
        return header + "\n" + "\n".join(_SIMULATED_HOSTS[target])
    return f"Nmap scan report for {target}\n(no open ports in the simulated environment)"

    # --- Real scan (authorized targets ONLY) ---
    # import subprocess
    # return subprocess.run(["nmap", "-sV", target],
    #                       capture_output=True, text=True, timeout=120).stdout


@mcp.tool()
def list_targets() -> str:
    """List the demo hosts this server can scan (simulated lab environment)."""
    return "Known simulated targets: " + ", ".join(_SIMULATED_HOSTS)


@mcp.tool()
def lookup_cve(service: str) -> str:
    """Look up known vulnerabilities for a service or product name (e.g.
    'vsftpd 2.3.4', 'Apache 2.4.49') in the local knowledge base.

    THE LECTURE VERSION -- left here unchanged so you can measure against it.
    It matches when two or more words of the query appear anywhere in a section,
    which is why it both misses services it knows and answers with the wrong
    version. Part 7 shows you exactly where.
    """
    sections = _load_kb_sections()
    query = service.lower()
    tokens = [t for t in query.replace("/", " ").split() if t]
    hits = [body for title, body in sections.items()
            if title.lower() in query or sum(tok in (title + " " + body).lower()
                                             for tok in tokens) >= 2]
    return "\n\n".join(hits) if hits else f"No known CVEs for '{service}' in the knowledge base."


@mcp.tool()
def lookup_cve_v2(service: str) -> str:
    """Retrieve candidate local KB sections using product and version substrings.

    Input is a service banner, not a target to scan. Versionless headings match
    every banner containing that product. This is a teaching heuristic, not a
    version-range or patch-status validator. No match means missing local evidence,
    never proof of safety. Reads a local Markdown file; sends no network traffic.
    """
    sections = _load_kb_sections()
    text = service.lower()
    hits = []
    for title, body in sections.items():
        product = title.lower().split()[0]              # "apache", "redis", "telnet"
        version = re.search(r"\b\d[\d.p]*", title)         # "2.4.49", "4.0", or None

        match = product in text and (version is None or version.group() in text)
        if match:
            hits.append(body)

    return "\n\n".join(hits) if hits else f"No known CVEs for '{service}' in the knowledge base."


@mcp.tool()
def summarize_advisories(service: str) -> str:
    """Summarize local advisory evidence and its highest stated severity for a banner.

    Accept a service/product/version string. Return JSON with status, severity,
    sections, and evidence. Uses lookup_cve_v2; inherits its substring and vague-
    heading limitations. A matched section may describe a fixed CVE. Severity is
    copied from the KB, not a host risk score. Unknown is not safe. Reads only the
    local KB; no network, shell commands, or writes. Analyst validation is required.
    """
    evidence = lookup_cve_v2(service)
    bodies = [] if evidence.startswith("No known CVEs") else evidence.split("\n\n")
    levels = re.findall(r"Severity:\s*(critical|high|medium|low|informational)", evidence, re.I)
    rank = {"informational": 0, "low": 1, "medium": 2, "high": 3, "critical": 4}
    severity = max((x.lower() for x in levels), key=rank.get, default="unknown")
    return json.dumps({"status": "candidate_evidence" if bodies else "no_local_evidence",
                       "severity": severity, "sections": [x.splitlines()[0] for x in bodies],
                       "evidence": evidence}, sort_keys=True)


@mcp.resource("kb://cve")
def cve_kb() -> str:
    """The full CVE knowledge base as Markdown text (an MCP *resource*)."""
    return _kb_path().read_text(encoding="utf8")


if __name__ == "__main__":
    # stdio is the MCP default: the client launches this script as a subprocess and
    # talks to it over stdin/stdout. mcp.run(transport="streamable-http") would serve
    # over HTTP instead -- same tools, different transport (Lecture 2, section 4).
    mcp.run()
