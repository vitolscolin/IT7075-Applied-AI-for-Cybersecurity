"""Execute the practice and project notebooks with this Python, saving outputs."""
from pathlib import Path
import sys
import nbformat
from nbclient import NotebookClient
from jupyter_client import KernelManager

root = Path(__file__).resolve().parent
for path in [root/'practice/mcp_build_server.ipynb', root/'practice/mcp_client_agent.ipynb', root/'mcp_notebook.ipynb']:
    notebook = nbformat.read(path, as_version=4)
    manager = KernelManager(kernel_name='python3')
    manager.kernel_spec.argv = [sys.executable, '-m', 'ipykernel_launcher', '-f', '{connection_file}']
    try:
        client = NotebookClient(notebook, km=manager, timeout=120, resources={'metadata': {'path': str(path.parent)}})
        client.execute()
        nbformat.write(notebook, path)
        count = sum(c.cell_type == 'code' for c in notebook.cells)
        print(f'{path.name}: {count} code cells executed and saved')
    finally:
        if manager.has_kernel:
            manager.shutdown_kernel(now=True)
