class DummyLLM:
    def __init__(self, tokenizeSet, letters):
        self.tokenizeSet = tokenizeSet
        self.letters = letters

    def basic_tokenizer(self, prompt: str):
        tokens = []
        for char in prompt:
            if char == '.':
                tokens.append('<EOS>')
                break
            else:
                if char in self.letters:
                    idx = self.letters.index(char) + 1
                    tokens.append(idx)
        return tokens

    def generate(self, prompt: str) -> str:
        tokens = self.basic_tokenizer(prompt)

        answer = ""
        for _ in tokens:
            answer += "*"

        return answer
