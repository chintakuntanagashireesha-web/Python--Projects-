def chatbot():
    print("Hi! Nenu Chatbot ni! 'bye' ani type chesthe aapestha!")

    while True:
        user = input("Nuvvu: ").lower()

        if user == "hello":
            print("Bot: Hi! Ela unnav?")
        elif user == "how are you":
            print("Bot: I'm fine, thanks! Nuvvu ela unnav?")
        elif user == "bye":
            print("Bot: Goodbye! Malli kaluddam!")
            break
        else:
            print("Bot: Artham kaledu, malli cheppu!")

chatbot()
