import os
import dotenv
import anthropic
from llm_analysis.prompts import Prompts

dotenv.load_dotenv()

DEFAULT_MODEL = "claude-haiku-4-5-20251001"
MAX_TOKENS = 1024


class LLMClient:

    def __init__(self, model: str = DEFAULT_MODEL, use_cultural_prompt: bool = True):
        self.client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        self.model = model
        self.system_prompt = (
            Prompts.cultural_system_prompt_version_0
            if use_cultural_prompt
            else Prompts.baseline_system_prompt_version_0
        )

    
    # Right now we will use a per tweet call
    # because the number of cache tokens neede for this model
    # is not high enough to meet the requirements of
    # caching in Claude

    def analyze_post(self, tweet_text: str) -> str:
        message = self.client.messages.create(
            model=self.model,
            max_tokens=MAX_TOKENS,
            system=self.system_prompt,
            messages=[
                {
                    "role": "user",
                    "content": f"Analyze the following tweet:\n\n<tweet>\n{tweet_text}\n</tweet>",
                }
            ],
        )
        return message.content[0].text # type: ignore
