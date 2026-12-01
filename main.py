
import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load Gemini API key
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


# TOOL: Get product price from local JSON file
def get_product_price(product_name):
    with open("products.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    for product in data["products"]:
        if product["name"].lower() == product_name.lower():
            return product

    return {"error": "Product not found"}


# Tell Gemini which function it can call
get_price_tool = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="get_product_price",
            description="Find a product price in the local product database.",
            parameters={
                "type": "OBJECT",
                "properties": {
                    "product_name": {
                        "type": "STRING",
                        "description": "Name of the product"
                    }
                },
                "required": ["product_name"]
            }
        )
    ]
)


# AI TOOL-USE LOOP
def ask_ai(question):

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
        config=types.GenerateContentConfig(
            tools=[get_price_tool]
        )
    )

    # Check whether Gemini wants to call our function
    for part in response.candidates[0].content.parts:
        if part.function_call:
            function_call = part.function_call

            # Python executes the requested function
            if function_call.name == "get_product_price":
                result = get_product_price(
                    function_call.args["product_name"]
                )

                print("Tool called:", function_call.name)
                print("Tool result:", result)

                # Send result back to Gemini
                tool_response = types.Content(
                    role="user",
                    parts=[
                        types.Part.from_function_response(
                            name=function_call.name,
                            response=result
                        )
                    ]
                )

                return (
    f"The price of {result['name']} is "
    f"₹{result['price']} {result['currency']}."
)

                

    return response.text


# Run the assistant
if __name__ == "__main__":
    print("AI Product Price Assistant")
    print("Type exit to stop.")

    while True:
        question = input("\nYou: ")

        if question.lower() == "exit":
            break

        try:
            answer = ask_ai(question)
            print("AI:", answer)

        except Exception as error:
            print("Error:", error)
