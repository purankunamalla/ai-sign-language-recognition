# Local setup

Install 64-bit Python 3.11 with the Python launcher. On Windows, extract the project folder and double-click Start.bat. The first run needs internet access to install packages. Open http://127.0.0.1:5000 in your browser when the server starts. Keep the command window open. Press Ctrl+C in it to stop the server.

You can also run manually in PowerShell from the project folder

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Allow camera access when prompted. Use one app at a time because both use port 5000.

## Internship discussion

Describe the parts you personally built and can demonstrate. Explain how frames enter the Python backend, how the model produces output and how the browser displays it. Mention the limitations you observed.

For LLM experience, describe only models or APIs you have actually used. These apps use computer vision and do not use an LLM.

For Git collaboration, describe your actual commits, branches and pull requests. A personal repository alone does not demonstrate collaboration.

For open source contributions, share a real contribution link if you have one. Otherwise say you have not contributed yet. A public personal repository is not automatically an external contribution.

Confirm the one-month commitment only if it fits your schedule.
