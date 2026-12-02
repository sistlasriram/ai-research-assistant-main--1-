# AI Research Assistant

Streamlit research assistant powered by CrewAI and Groq.

## Run locally

1. Install Python 3.11.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy `env_template.txt` to `.env` and set `GROQ_API_KEY`.
4. Start the app:

   ```bash
   streamlit run app.py
   ```

`SERPER_API_KEY` is optional. Set it to enable web search for the research agent.

## Deploy to Render

1. Push this project to a GitHub repository. Do not commit `.env`; it is ignored by Git.
2. In Render, choose **New → Blueprint**, connect the repository, and deploy using the included `render.yaml`.
3. When prompted, set `GROQ_API_KEY` to a valid Groq API key. You can optionally add `SERPER_API_KEY` in the Render service's environment settings to enable web search.
4. Wait for the deploy to finish, then open the service URL provided by Render.

The Render configuration installs `requirements.txt` and binds Streamlit to Render's assigned port. The selected Groq model is `groq/openai/gpt-oss-20b`.