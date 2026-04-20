# Parser for handling LLM output and extracting emotional signals
import json
import re

class LLMOutputParser:
    def __init__(self, llm_output, model_name='Claude_Haiku_4.5'):
        self.llm_raw_output = llm_output
        self.model_name = model_name
        self.output = self.extract_json()
        self.summary = self.output.get('summary') 
        self.linguistic_cues = self.output.get('linguistic_cues')
        self.emotional_signal = self.output.get('emotional_signal')
        self.ambiguity_note = (self.output.get('ambiguity_note') or {}).get('reason')
        self.label_suggestion = self.output.get('label_suggestion')
        self.confidence_score = (self.output.get('confidence') or {}).get('score')
        self.confidence_explanation = (self.output.get('confidence') or {}).get('rationale')


    def extract_json(self) -> dict:
        clean = re.sub(r"```(?:json)?\s*", "", self.llm_raw_output).strip()
        try:
            return json.loads(clean)
        except json.JSONDecodeError:
            pass
        # Fallback: extract the first {...} block from the text
        match = re.search(r'\{.*\}', clean, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except json.JSONDecodeError:
                pass
        print(f"Error: could not parse JSON from LLM output. Raw: {self.llm_raw_output[:300]}")
        return {}
    
    def get_keys(self):
        if self.output:
            return list(self.output.keys())
        return []
    

class ChatGPTParser():
    def __init__(self, llm_output, model_name="ChatGPT_5.4_mini"):
        self.llm_raw_output = llm_output
        self.model_name = model_name
        self.output = self.extract_json()
        self.summary = self.output.get('summary') 
        self.linguistic_cues = self.output.get('linguistic_cues')
        self.emotional_signal = self.output.get('emotional_signal')
        self.ambiguity_note = (self.output.get('ambiguity_note') or {}).get('reason')
        self.label_suggestion = self.output.get('label_suggestion')
        self.confidence_score = (self.output.get('confidence') or {}).get('score')
        self.confidence_explanation = (self.output.get('confidence') or {}).get('rationale')
    
    def extract_json(self) -> dict:
        try:
            chatgpt_parsed = json.loads(self.llm_raw_output) # type: ignore
            return chatgpt_parsed
        except json.JSONDecodeError:
            print("Error: ChatGPT output is not valid JSON.")
            return {}
    
    def get_keys(self):
        if self.output:
            return list(self.output.keys())
        return []

if __name__ == "__main__":
    # Example usage
    response = ''''''
    with open('response_example.txt', 'r')  as f:
        response = f.read()
    
    parser = LLMOutputParser(response)
    print("Summary:", parser.summary)
    print("Linguistic Cues:", parser.linguistic_cues)
    print("Emotional Signal:", parser.emotional_signal)
    print("Ambiguity Note:", parser.ambiguity_note)
    print("Label Suggestion:", parser.label_suggestion)
    print("Confidence Score:", parser.confidence_score)
    print("Confidence Explanation:", parser.confidence_explanation)

    # Example usage for ChatGPT parser
    chatgpt_response = ''''''
    with open('chatgpt_response.txt', 'r') as f:
        chatgpt_response = f.read()

    chatgpt_parser = ChatGPTParser(chatgpt_response)
    print("ChatGPT Summary:", chatgpt_parser.summary)
    print("ChatGPT Linguistic Cues:", chatgpt_parser.linguistic_cues)
    print("ChatGPT Emotional Signal:", chatgpt_parser.emotional_signal)
    print("ChatGPT Ambiguity Note:", chatgpt_parser.ambiguity_note)
    print("ChatGPT Label Suggestion:", chatgpt_parser.label_suggestion)
    print("ChatGPT Confidence Score:", chatgpt_parser.confidence_score)
    print("ChatGPT Confidence Explanation:", chatgpt_parser.confidence_explanation)