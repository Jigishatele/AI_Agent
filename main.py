from my_agent.agent import root_agent

print("Running agent jigisha's_personal_assistant, type exit to exit.")

while True:
    user = input("[user]: ")

    if user.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    response = root_agent.respond(user)

    print(f"[jigisha's_personal_assistant]: {response.output_text}")
