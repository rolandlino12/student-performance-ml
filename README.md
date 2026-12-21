# Student Performance ML
Educational alternative target: test preparation course completion, not race/ethnicity. Instructor approval is not established.
Dataset: https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

## Local setup (macOS)
Use Python 3.13. Run:
```sh
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python train_model.py
python -m pytest -q
python app.py
```
Open http://127.0.0.1:5000. Commit the regenerated model.pkl along with source files.

## Deployment
Create a GitHub repository and a Heroku app using the Python buildpack and an available paid dyno plan. In GitHub Settings > Secrets and variables > Actions, create HEROKU_API_KEY and HEROKU_APP_NAME. Push the project to main. The workflow trains and tests before pushing the committed project to Heroku via Git. Check Actions logs and Heroku logs, and open the actual application URL from the Heroku dashboard. Never commit credentials. Submit actual repository and application URLs.

## Verification
Training executed: see results.txt. Flask tests could not run in the packaging environment because Flask was not installed. Local and deployment verification remain required. The model is not intended for consequential decisions.
