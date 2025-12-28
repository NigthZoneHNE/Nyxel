class Agent:
    def __init__(self, llm, memory):
        self.llm = llm
        self.memory = memory

    def step(self, userInput):
        context = self.memory.reterive()
        prompt = f"""
            You Are Nyxelm An Iteligent Desktop Friend
            memory : {context}
            User : {userInput}
            Nyxel:
        """
        reply = self.llm.generate(userInput)
        self.memory.store(userInput,reply)

        return reply
    
