
# ==========================================
# LANGCHAIN + OPENAI + LANGSMITH
# WEEK 2 - DAY 3 ASSIGNMENT
# ==========================================

from langchain_openai import ChatOpenAI


# STEP 1: Initialize OpenAI Model

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


# STEP 2: Create Three Different Prompts

prompts = [

    "Explain what Python is in simple English.",

    "Explain how a PLC works in a manufacturing plant. Give a simple example.",

    "Explain the difference between preventive maintenance and predictive maintenance. Include definitions, examples, advantages and limitations."

]


# STEP 3: Send Prompts to OpenAI

print("=" * 60)
print("LANGCHAIN APPLICATION - STARTED")
print("=" * 60)


for i, prompt in enumerate(prompts, start=1):

    print(f"\nPROMPT {i}:")
    print(prompt)

    # Send prompt to OpenAI
    response = llm.invoke(prompt)

    # Display AI response
    print("\nAI RESPONSE:")
    print(response.content)

    print("\n" + "-" * 60)


print("\nAPPLICATION COMPLETED SUCCESSFULLY!")
