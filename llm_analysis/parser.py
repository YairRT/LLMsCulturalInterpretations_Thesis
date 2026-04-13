# Parser for handling LLM output and extracting emotional signals
import json
import re

class LLMOutputParser:
    def __init__(self, llm_output, model_name=None):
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
            # Assuming the LLM output is in JSON format
            clean = re.sub(r"```(?:json)?\n?", "", self.llm_raw_output).strip()
            data = json.loads(clean)
            return data
        except json.JSONDecodeError:
            print("Error: LLM output is not valid JSON.")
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