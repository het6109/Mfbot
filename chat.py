from agent.runtime.agent import Agent

agent = Agent()

print("=" * 60)
print("IIFL AI Advisor")
print("=" * 60)

while True:

    question = input("\nYou : ")

    if question.lower() == "exit":
        break

    answer = agent.run(question)

    print("\nAssistant:\n")

    print(answer)