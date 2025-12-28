from core.agent import Agent
from llm.llm import DummyLLM
from memory.memory import Memory

BasicToknizeSet = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26]
letters = [' ',',','a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z','.']


agent = Agent(DummyLLM(BasicToknizeSet,letters),Memory())

print("Nyxle Here!")

while True:
    user = input('> ')
    if user in ['exit','quit']:
        break
    reply = agent.step(user)
    print(f'Nyxle : {reply}')