import os
import dotenv
from llm_analysis.prompts import Prompts

dotenv.load_dotenv()

DEFAULT_CLAUDE_MODEL = "claude-haiku-4-5-20251001"
DEFAULT_OPENAI_MODEL = "gpt-5.4-mini"
MAX_TOKENS = 1024


class BaseLLMClient:
    def __init__(self, model: str, model_name: str,use_cultural_prompt: bool = True,) -> None:
        self.model_name = model_name
        self.model = model
        self.system_prompt = (
            Prompts.cultural_system_prompt_version_0
            if use_cultural_prompt
            else Prompts.baseline_system_prompt_version_0
        )



class LLMClient(BaseLLMClient):

    def __init__(self, model: str = DEFAULT_CLAUDE_MODEL, use_cultural_prompt: bool = True, model_name = 'Claude_Haiku_4.5'):
        import anthropic
        self.client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        super().__init__(model=model, use_cultural_prompt=use_cultural_prompt, model_name=model_name)
    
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
    
    def analyze_post_additional_context(self, tweet_text: str, context: str) -> str:

        context_system_prompt = Prompts.with_context(context)
        message = self.client.messages.create(
            model=self.model,
            max_tokens=MAX_TOKENS,
            system=context_system_prompt,
            messages=[
                {
                    "role": "user",
                    "content": f"Analyze the following tweet:\n\n<tweet>\n{tweet_text}\n</tweet>",
                }
            ],
        )
        return message.content[0].text # type: ignore

class ChatGPTClient(BaseLLMClient):

    def __init__(self, model: str = DEFAULT_OPENAI_MODEL, use_cultural_prompt: bool = True, model_name = 'ChatGPT_5.4_mini'):
        from openai import OpenAI
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        super().__init__(model=model, use_cultural_prompt=use_cultural_prompt,model_name=model_name)
    
    def analyze_post(self, tweet_text: str) -> str:
        input_message = f"Analyze the following tweet:\n\n<tweet>\n{tweet_text}\n</tweet>"
        response = self.client.chat.completions.create(
            model=self.model,
            max_completion_tokens=MAX_TOKENS,
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": input_message}
            ],
            response_format={"type": "json_object"},
        ) # type: ignore
        return response.choices[0].message.content # type: ignore
    
    def analyze_post_additional_context(self, tweet_text: str, context: str) -> str:
        context_system_prompt = Prompts.with_context(context)
        input_message = f"Analyze the following tweet:\n\n<tweet>\n{tweet_text}\n</tweet>"
        response = self.client.chat.completions.create(
            model=self.model,
            max_completion_tokens=MAX_TOKENS,
            messages=[
                {"role": "system", "content": context_system_prompt},
                {"role": "user", "content": input_message}
            ],
            response_format={"type": "json_object"},
        ) # type: ignore
        return response.choices[0].message.content # type: ignore



'''if __name__ == "__main__":
    client = LLMClient()
    test_tweet = "I can't believe this happened 😡 #outrage"
    context = "This tweet was posted in response to a news article about a controversial event."
    response_with_context = client.analyze_post_additional_context(test_tweet, context)

    print('.............................................')

    client = ChatGPTClient()
    response_with_context_chatgpt = client.analyze_post_additional_context(test_tweet,
    context)'''
