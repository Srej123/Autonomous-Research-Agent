# Autonomous Research Agent

An AI agent capable of autonomously browsing the web, synthesizing information from multiple sources, and generating comprehensive research reports with proper citations. Built with LangGraph for stateful workflows and Selenium for intelligent web scraping.

## Features

- **Autonomous Web Research**: Uses Selenium to browse and scrape content from the web.
- **Intelligent Synthesis**: Leveraging OpenAI's LLMs to analyze and synthesize gathered information.
- **Stateful Workflow**: Built with LangGraph to manage the research lifecycle (Plan -> Research -> Summarize -> Report).
- **Report Generation**: Produces detailed markdown reports on the given topic.

## Prerequisites

- Python 3.9+
- Chrome Browser (for Selenium)
- OpenAI API Key

## Setup

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd research_agent
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Environment**:
    - Copy `.env.example` to `.env`:
      ```bash
      cp .env.example .env
      ```
    - Edit `.env` and add your `OPENAI_API_KEY`.

## Usage

Run the agent with a research topic:

```bash
python src/main.py --topic "The Future of Quantum Computing"
```

The agent will generate a research report in the `outputs/` directory.

## Project Structure

- `src/agent`: Core agent logic (state, graph).
- `src/tools`: Tools for the agent (browser, search).
- `src/utils`: Utility functions (LLM wrapper).
- `tests`: Unit tests.
