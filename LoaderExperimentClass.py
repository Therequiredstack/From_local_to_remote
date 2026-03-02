from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from LExperiment import LoaderExtraction
from langchain_core.runnables import RunnableLambda
from LoaderSchema import Invoice

ld = LoaderExtraction()

def string_convertor(string):
    return {
        "invoice_text": string
    }

first = RunnableLambda(string_convertor)

prompt = PromptTemplate.from_template(
   """
Extract invoice information and return structured data in this format:

{{
  "header": {{
      "PAN": string,
      "name_of_assessee": string,
      "financial_year": string
  }},
  "line_items": [
      {{
          "name_of_deductor": string,
          "total_amount_credited": float,
          "total_tax_deducted": float
      }}
  ]
}}

Rules:
- Map semantically similar column names.
- Do not return any extra text.
- Ensure header is a nested object.
- Ensure line_items is a list of objects.

Invoice text:
{invoice_text}
"""
    )

llm = ChatOllama(model="phi3:mini")

llm_structured = llm.with_structured_output(Invoice)

chain = first | prompt | llm_structured

response = chain.invoke(ld.string)


print(response.line_items)



