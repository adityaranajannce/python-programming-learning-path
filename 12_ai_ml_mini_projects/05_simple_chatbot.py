# AIML Mini Project 5: Simple Rule Based Chatbot using Keyword Matching
def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "name" in user_input:
        return "I am a simple rule based chatbot made in Python."
    elif "help" in user_input:
        return "I can chat about basic things. Try asking my name."
    elif "bye" in user_input:
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I did not understand that. Can you rephrase?"

print("Chatbot: Hi, type 'bye' to exit")

while True:
    user_input = input("You: ")

    if "bye" in user_input.lower():
        print("Chatbot:", chatbot_response(user_input))
        break

    print("Chatbot:", chatbot_response(user_input))
