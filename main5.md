


export PROJECT_HOME=~/.apps/e_nuvu.Apps/02_Proyectos/0040_Bnd_Agentic1/samples/02-samples/05-personal-assistant
cd $PROJECT_HOME
conda activate p0036_experiments1
pip install -r requirements.txt

export AWS_DEFAULT_REGION=us-east-1
export AWS_PROFILE=p0036_experiments1
aws sso login

uv run personal_assistant.py
python -u personal_assistant.py
