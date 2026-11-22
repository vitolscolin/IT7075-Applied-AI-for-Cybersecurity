# Sources and evidence boundaries

Accessed 2026-11-21. Research/setup used the internet; the executed measurements use only local files and stdio. The original course server, KB and oracle are teaching fixtures, not independently validated vulnerability intelligence.

1. nginx project, [CVE-2021-23017 advisory](https://mailman.nginx.org/pipermail/nginx-announce/2021/000300.html), 2021-05-25. Affected: 0.6.18-1.20.0, only with resolver configured and attacker-forged DNS replies; fixed in 1.20.1/1.21.0. Supports both new nginx entries and the fixed-version control. “High” is this lab's triage label, not a claimed vendor CVSS rating.
2. PostgreSQL project, [security version table](https://www.postgresql.org/support/security/14/). CVE-2021-23214 and CVE-2021-23222 were fixed in 9.6.24. Supports a fixed-status entry, not an assertion of an applicable vulnerability. The former has CVSS 8.1 for affected versions.
3. PostgreSQL project, [CVE-2022-1552 release advisory](https://www.postgresql.org/about/news/postgresql-143-137-1211-1116-and-1021-released-2449/). The advisory lists supported versions 10-14 and says unsupported versions are not normally tested. Accordingly this project does not label 9.6.24 vulnerable based solely on this advisory.
4. MCP, [2025-06-18 architecture specification](https://modelcontextprotocol.io/specification/2025-06-18/architecture). Host/client/server roles, capability negotiation, and independent servers.
5. Course references in this repository: `07_MCP/code/mcp_build_server.ipynb`, `mcp_client_agent.ipynb`, and `07_MCP/assignments/project/`. Original lookup function preserved verbatim in the project server. Baseline KB and expected results preserved in `fixtures/`.

## Oracle and interpretation

`expected_cves.json` expects the relevant section, including explicit fixed-status information. In the original phase nginx has no entry. In the extended phase nginx 1.18.0 expects its conditional vulnerability entry, nginx 1.20.1 expects only its fixed-status entry, and PostgreSQL 9.6.24 expects its fixed-status entry. The vague phase keeps these expectations unchanged. The oracle is authored before scoring, independent of the matcher.

Grounded means that the expected section was retrieved without an extra section. It does not mean a service is exploitable. The original baseline uses the supplied course classifier; the project phases use exact returned section sets. “Wrong version” is the course's bucket name and includes extra unrelated evidence. The summary tool is scored on its evidence and its severity is checked separately; it shares v2's errors rather than supplying independent confirmation.
