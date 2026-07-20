from graph.workflow import workflow

initial_state = {

    "image_path": "ocr/sample_images/prescription1.png",

    "user_lat": 10.7600,

    "user_lng": 78.8132

}

result = workflow.invoke(initial_state)

print("\n========== FINAL RESULT ==========\n")

print(result)