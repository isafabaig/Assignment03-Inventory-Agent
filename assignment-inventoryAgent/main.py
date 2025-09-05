import os
from dotenv import load_dotenv
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig

# -----------------
# Load API Key
# -----------------
load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")

# -----------------
# External Client for Gemini
# -----------------
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# -----------------
# Model
# -----------------
model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)

# -----------------
# RunConfig
# -----------------
config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)

# -----------------
# Agent
# -----------------
agent = Agent(
    name="Inventory Agent",
    instructions="You are an assistant that manages inventory (add, delete, update items).",
    model=model
)

# -----------------
# Run Agent
# -----------------
if __name__ == "__main__":
    result = Runner.run_sync(
        agent,
        input="Hello, how can you assist me with inventory management today?",
        run_config=config
    )

    print("Agent Response:", result.final_output)
