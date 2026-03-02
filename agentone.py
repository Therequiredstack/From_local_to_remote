from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.language_models import FakeListChatModel

# print(FakeListChatModel.model_fields)


def ask_question(model: BaseChatModel, question: str):
    return model.invoke(question)

fake_llm = FakeListChatModel(responses=["i" , "want", "20", "True"])
response = ask_question(fake_llm, "Hello")
print(response.content)
print(response.type)

print(response.__dict__)
# for i in dir(response):
#     if i.startswith("_"):
#         continue
#     obj = getattr(response, i)
#     print(f" {i} --------------- > {type(obj)}")

# for dr in dir(fake_llm):
#     obj = getattr(fake_llm, dr)
#     print(f"{dr} --------{type(obj)}")


# from langchain_core.runnables import RunnableParallel

# print(RunnableParallel.model_fields)

