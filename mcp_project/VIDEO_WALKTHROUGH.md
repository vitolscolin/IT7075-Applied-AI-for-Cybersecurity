# Live recording guide (about 7 minutes)

Record your own screen and voice. Use live code and notebook output, not slides. Understand each point and explain it in your own words.

1. **0:00-0:45 - Purpose and files.** Show the branch and `mcp_project`. Explain simulated hosts, local KB, no model and no live scanning. Show the unchanged lecture lookup next to v2.
2. **0:45-1:45 - Start and connect.** In `mcp_notebook.ipynb`, rerun setup and discovery. Explain that `stdio_client` starts the server subprocess, `initialize` performs the handshake, and `list_tools` returns names, schemas and descriptions. A standalone server started in another terminal is not the one this client connects to.
3. **1:45-2:30 - Your extension.** Show the three banners at 10.0.0.30 and the full `summarize_advisories` docstring in discovery output. Run the new tool call. Explain evidence, severity, fixed status, and why the summary is not independent verification. Show the KB resource read.
4. **2:30-3:30 - Original baseline.** Run the baseline sweep. Explain 6/2/1/2 versus 9/0/0/2 in grounded/blind/wrong/gap order. Point to Telnet and Redis misses and the incorrect Apache version accompanying the correct OpenSSL entry.
5. **3:30-4:30 - Knowledge addition.** Show the new entries and citations. Run the extended and own-host cells. Explain that nginx is conditional on configuration; the fixed nginx/PostgreSQL entries record patch status rather than declaring vulnerabilities. Show v2's 11/11 original-host retrieval and 3/3 own-host retrieval.
6. **4:30-5:45 - Vague heading.** Show exactly one heading losing its version. Run the experiment. v2 and summary become 2 grounded / 1 wrong version. The fixed control receives an extra inapplicable entry; the summary severity rises from informational to high. Show that the precise on-disk KB is unchanged.
7. **5:45-6:45 - Contract and trust.** Explain why “No known CVEs” is not a clean bill of health, why an explicit failure is preferable to false assurance, and why you would refuse an unrestricted shell tool. Compare MCP runtime discovery and process lifecycle with a direct LangGraph Python function.
8. **6:45-7:15 - Honest limits.** Synthetic sample, self-authored oracle, inherited KB inaccuracies, substring matching, no live exploit validation. Show CSV and saved notebook outputs. Confirm final repository/video links only when they actually exist.

Run from repository root: `source .venv/bin/activate`, then `python mcp_project/run_notebook.py` if you need to refresh all saved outputs. For the video, use interactive cells to demonstrate the connection and measurement clearly. After uploading your recording, run the report builder with `--video-url` and review the resulting PDF before submission.
