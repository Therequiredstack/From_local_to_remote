class Agent:
    def __init__(self):
        self.a = "a"
        self.b = 30
        self.c = True
        self.d = ["magic", "Happens"]


    def run(self):
        print("Running")


agent = Agent()
print(agent.__dict__)
#print(dir(agent))
#print(dir(Agent))
#help(agent)

#print (callable(agent.run
#check = dir(agent)
#print(check)


# for m in check:
#    attr = getattr(agent, m)
#    print(type(attr))
#    print(isinstance(attr, bool))

# print(dir(Agent))  

# for n in dir(Agent):
#     attrr = getattr(Agent, n)
#     print(type(attrr))