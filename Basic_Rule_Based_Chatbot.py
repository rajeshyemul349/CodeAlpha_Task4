# Basic Rule-Based Chatbot

def chatbot():

    print("================================")
    print("       WELCOME TO CHATBOT")
    print("================================")
    print("Chatbot: Hello! How can I help you?")
    print("Type 'bye' to exit.\n")

    while True:

        user_input = input("You: ").lower().strip()

        if user_input == "hello":
            print("Chatbot: Hi!")

        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks!")

        elif user_input == "bye":
            print("Chatbot: Goodbye!")
            print("Thank you for chatting!")
            break

        elif user_input == "what is your name":
            print("Chatbot: I am your Python chatbot.")

        elif user_input == "thank you":
            print("Chatbot: You're welcome!")

        else:
            print("Chatbot: Sorry, I don't understand.")


# Start the chatbot
chatbot()