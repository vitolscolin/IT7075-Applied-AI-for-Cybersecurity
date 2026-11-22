# MCP server audit

This offline IT7075 project extends the course MCP server with a three-service simulated host, an evidence-preserving advisory summary tool, and cited knowledge entries. A real stdio client discovers tools, reads the KB resource, and measures both lookups and the summary before/after adding knowledge and deliberately removing an entry's version. Results measure section retrieval, not real-world vulnerability detection.

## Run

From the repository root (Python 3.12 tested):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r mcp_project/requirements.txt
python mcp_project/run_notebook.py
python mcp_project/build_report.py
```

Dependency installation needs internet; measurements do not need a model, API key, external service, or network scan. Jupyter may use local IPC/TCP for its kernel. The MCP transport itself uses only stdin/stdout. Open `mcp_notebook.ipynb` in VS Code/Jupyter with `.venv` selected, set the notebook directory to `mcp_project`, and run all cells. The runner also executes the two lecture copies in `practice/`, with their optional model step explicitly disabled. Original course files and starters are untouched.

## Evidence

- `project_mcp_server.py`: original lookup unchanged, v2 practice rule, new host and `summarize_advisories` tool.
- `project_cve_kb.md`, `expected_cves.json`, `SOURCES.md`: precise final knowledge and independent expected sections, including fixed-status entries.
- `fixtures/`: unchanged original KB and oracle for a reproducible baseline.
- `mcp_notebook.ipynb`: executed client, discovery, resource read, sweeps and assertions.
- `results_mine.csv`: 27 answers (3 services x 3 tools x 3 phases), with raw evidence and verdicts.
- `results.csv`: 66 answers for the 11 original services across baseline/extended phases.
- `results_summary.json`: counts consumed by the report builder.
- `MCP_Report.pdf`: five-page report draft; finalization requires the real video URL.
- `VIDEO_WALKTHROUGH.md`: live demonstration guide.

The vague experiment changes only the nginx 1.18.0 heading in a temporary KB. The final KB is never overwritten. “Grounded” means correct section retrieval; a fixed-status entry is not a vulnerability finding. The summary's evidence is scored with the same four buckets, while severity has a separate oracle. Its agreement with v2 is not independent validation.

## Submission status

The GitHub repository was verified public on 2026-11-21; the assignment requires private access for the instructor and TA. Their identities/access have not been verified. Do not treat this as a complete submission until repository visibility/access are resolved and you record your own narrated 5-10 minute video.

After recording, rebuild the first-page link:

```bash
python mcp_project/build_report.py --video-url 'https://your-real-recording-url'
```

Use `--repo-url` if moving to an approved private repository. Review and explain the code, matching limits and measured results yourself. AI assistance was used for coding, testing and drafting. No video was fabricated and no course-site submission was made.
