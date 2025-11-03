setup:
	@echo ">>> Setting up venv and installing dependencies..."
	rm -rf .env
	/opt/homebrew/bin/python3 -m venv .env
	source .env/bin/activate && pip install --upgrade pip fastapi "uvicorn[standard]"

run:
	source .env/bin/activate && python -m uvicorn app.main:app --reload
