# Getting started — TSA301 M1 project scaffold

## GitHub setup
1. Extract `TSA301_M1_GitHub_Project_Scaffold.zip`.
2. One group member creates a repository, e.g. `TSA301-M1-G01-Crop-Price-Forecasting`, and invites teammates. Give the lecturer access.
3. Upload the contents of `tsa301-project/`, including `.gitignore`, to the repository root. Do not upload the ZIP itself or the separate learning package.
4. Use individual GitHub accounts, document meaningful contributions and record a commit SHA or dated tag for each checkpoint. Do not commit secrets, personal data or restricted datasets.

## Local Jupyter
From the repository root:
```sh
python -m pip install -r requirements.txt
jupyter notebook
```
Open `notebooks/project/` and complete notebooks in order. The setup cell locates the repository root. Use the separate Learning Materials ZIP for practice. Document how to retrieve and prepare your own data and how to reproduce your results.

## Google Colab alternative
Upload the scaffold ZIP to Colab and run:
```python
from zipfile import ZipFile
from pathlib import Path
import os
with ZipFile('/content/TSA301_M1_GitHub_Project_Scaffold.zip') as z:
    z.extractall('/content')
os.chdir('/content/tsa301-project')
```
Install dependencies with `%pip install -r requirements.txt`. Open or upload the project notebook and ensure its runtime has the extracted repository and correct working directory. If using a different repository ZIP, adjust the path. Colab runtimes are temporary; save notebooks and outputs back to GitHub. Never upload restricted data to an unauthorized service.

## Learning and reproducibility
Use the separately distributed examples for practice. Do not submit fictional practice outputs. Complete your own TODOs, justify choices, record exact versions, and verify your workflow from a fresh repository copy. Follow Final Project Guide v9 and its rubrics. See `scaffold_workflow.md`.


## Final project workflow (as verified 28 Dec)
Use a real Git clone for the frozen evaluation and final forecast checks; a plain archive does not have the commit ancestry needed for Notebook 05/06. Keep both original and operational CSVs. The actual saved run configuration records the final issued forecast on 28 Dec. To replay it later, keep its issue date, operational dataset hash and saved run record unchanged. If regenerating notebooks 01–04, do not overwrite frozen validation files with incompatible versions; verify the matching environment and exact Git snapshot before running the test or forecast gate. The leader should record actual dependency versions from the real run (python -m pip show pandas numpy matplotlib scipy statsmodels) and verify the final merged repository. Review approval and contribution evidence before submission.
