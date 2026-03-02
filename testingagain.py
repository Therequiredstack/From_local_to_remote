# import langchain_openai

# for i in langchain_openai.__all__:
#     obj = getattr(langchain_openai, i)
#     print(type(obj))

# for i in langchain_openai.__dict__:
#     obj = getattr(langchain_openai, i)
#     print (f"{obj} ------->") 
#     print(type(obj))


rahul = {
    "a": 10,
    "b": "raj",
    "c": True
}
    

for i in rahul.values():
    print(type(i))
