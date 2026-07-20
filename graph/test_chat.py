from graph.chat_workflow import chatbot


config = {

    "configurable": {

        "thread_id": "patient_001"

    }

}

while True:

    question = input("\nYou : ")

    if question.lower() == "exit":

        break

    result = chatbot.invoke(

        {

            "user_input": question

        },

        config=config

    )

    print("\nAssistant :")

    print(result["final_response"])