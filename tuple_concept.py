# from langchain_core.prompts import ChatPromptTemplate
# from langchain_ollama import OllamaLLM

# prompt = ChatPromptTemplate.from_template("Explain {topic}")
# llm = OllamaLLM(model="phi3:mini")

# chain = prompt | llm

# result = chain.invoke("science")

# print(result)

# from pydantic import BaseModel

# a = {
#     "name" : "AJAY",
#     "age" :  56,
#     "is_connected" : True,
#     "choice" : [12, 34, 56]
# }

# class Score(BaseModel):
#     name : str
#     age : int
#     is_connected : bool
#     choice : list[int]


# score = Score(**a)

 
# for i,j in score.model_dump().items():
#     print(i,j)


# print(type(score))

# from langchain_core.runnables import RunnableLambda
# from langchain_core.runnables import RunnableParallel

# def create_dictonary(d):
#     return d.lower()

# def modify_dictonary(e):
#     return e.upper()
   
# r1 = RunnableLambda(create_dictonary)
# r2 = RunnableLambda(modify_dictonary)


               
# def tractor(a):
#     return a["history"]

# def retractor(b):
#     return b["question"]

# a1 = RunnableLambda(tractor)
# b1 = RunnableLambda(retractor)

# chain = RunnableParallel({
#     "HISTORY"  : a1 | r1,
#     "QUESTION" : b1 | r2
# })

# result = chain.stream({
#     "history" : "aaj se pehle",
#     "question": "what"
# })

# for i in result:
#   print(i)
 

# print(chain.get_graph())



# check = create_dictonary("what is my name")

# for i in check.values():
#     print(i)


from pydantic import BaseModel


class Mahindra(BaseModel):
    model_name : str
    model_color: str
    model_price: int
    model_specification : list[str]

    @classmethod
    def show_company(cls):
        print ("MAHINDRA")

    def show_model(self):
        print(f"The model of company is {self.model_name}")
        return self.show_company()

    def show_color(self):
        t = Mahindra.show_company()
        print(f"The color of {t} is {self.model_color}") 

    def show_price(self):
        t = Mahindra.show_company()
        print(f"The model of {t} is {self.model_price}")       

    def show_specification(self):
        t = Mahindra.show_company()
        print(f"The model of {t} is {self.model_specification}")    



print("yes")


