# gemy

## Setup

1. Copy the env template and fill in your key:

   ```sh
   cp .env.example .env
   # then edit .env and set ANTHROPIC_API_KEY
   ```

2. Install dependencies (use a virtualenv if you prefer):

   ```sh
   pip install -r requirements.txt
   ```

3. Run:

   ```sh
   python main.py
   ```

`main.py` loads `ANTHROPIC_API_KEY` from the environment (or `.env` via
`python-dotenv`) and exits with a clear message if it isn't set. The real
`.env` file is gitignored — only `.env.example` is committed.
