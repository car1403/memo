Windows PowerShell:

```powershell
py -m venv .venv
터미널 다시 뛰우고 가상환경 안에서 
py -m pip install --upgrade pip
py -m pip install -r requirements.txt

py -m uvicorn app:app --reload
```