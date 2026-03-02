class AI_Agent:
    def __init__(self, name, tools):
        self.name = name
        self.tools = tools


    def show_tools(self):
        for t in self.tools:
            print(t)

a1 = AI_Agent("Togger", ["search","retrival",56])
a1.show_tools()
