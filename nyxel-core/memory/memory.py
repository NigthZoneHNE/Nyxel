class Memory:
    def __init__(self):
        self.history = []
    
    def store(self, user, assistance):
        self.history.append((user, assistance))
    
    def reterive(self,k = 5):
        return self.history[-k:]