import openai
import random
class Chatbot:
    def __init__(self, api_key = None):
        if api_key == None:
            exit()
        self.client = openai.OpenAI(api_key = api_key)
        self.model = "gpt-4-turbo"
        self.Question = []
        self.Answer = []
        system = "あなたは一問一答クイズの出題者です。答えを与えるのでその問題を作ってください"
        self.Question.append({"role": "system", "content": system})

    def answer(self,List):
        num = random.randint(0,99)
        self.Answer = List[num]
        return self.Answer
        
    def question(self):
        self.Question.append({"role": "user", "content": self.Answer})
        response = self.client.chat.completions.create(model=self.model, messages=self.Question)
        ans = response.choices[0].message.content
        return ans


    def get_messages(self):
        return self.messages

