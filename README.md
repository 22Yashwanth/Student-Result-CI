# Student Result CI

Each of three marks must be between 0 and 100 inclusive. A student passes if every mark is at least 40. For example, 80, 70 and 90 give a total of 240, an average of 80 and a pass.

## Run locally on Windows

From the repository root, run these commands in PowerShell.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest -v
```

## Jenkins

Use a Windows agent with Git and Python on PATH. Install Git and Pipeline (including Declarative). The job archives results.xml with every test run. Create a Pipeline job named Student-Result-CI. Select Pipeline script from SCM, Git, repository https://github.com/22Yashwanth/Student-Result-CI.git, branch */main and script path Jenkinsfile. Save and run Build Now once. The pipeline then checks GitHub every two minutes and builds changed revisions.

## Reproduce the regression

On a practice branch, change `total = sum(marks)` to `total = sum(marks) + 10` and rerun Pytest. The three calculation cases fail and both validation cases pass. Restore the original expression to recover all five tests.
