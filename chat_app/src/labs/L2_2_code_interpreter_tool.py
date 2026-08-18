import os
from dotenv import load_dotenv
from openai import OpenAI

def code_interpreter_tool(): 

    # Console clear karein
    os.system('cls' if os.name == 'nt' else 'clear')

    try:
        # Configuration settings load karein
        load_dotenv()
        azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "")
        model_deployment = os.getenv("MODEL_DEPLOYMENT", "")
        # API key check both possible variable names
        api_key = os.getenv("API_KEY") or os.getenv("AZURE_OPENAI_API_KEY", "")

        # Validations
        if not azure_openai_endpoint:
            raise ValueError("AZURE_OPENAI_ENDPOINT is missing in .env")
        if not model_deployment:
            raise ValueError("MODEL_DEPLOYMENT is missing in .env")
        if not api_key:
            raise ValueError("API_KEY is missing in .env")

        # Base URL handling (jaise sync chat mein successfully chala hai)
        base_url = azure_openai_endpoint if azure_openai_endpoint.endswith('/') else f"{azure_openai_endpoint}/"

        print("🔄 Connecting with Code Interpreter Tool...")

        client = OpenAI(
            base_url=base_url,
            api_key=api_key
        ) 

        print("\n==========================================")
        print(f"🤖 Connected with {model_deployment} (Code Interpreter)!")
        print("Type 'quit' to exit the tool.")
        print("==========================================\n")

        last_response_id = None

        while True:
            input_text = input('\nEnter a prompt (or type "quit" to exit): ')
            if input_text.lower() == "quit":
                print("Exiting Code Interpreter Tool.")
                break
            if len(input_text.strip()) == 0:
                print("Please enter a prompt.")
                continue

            # Payload construction
            payload = {
                "model": model_deployment,
                "instructions": """You are an expert software engineer with extensive experience in Python, JavaScript, 
                                TypeScript, C#, Java, SQL, cloud technologies, APIs, and modern software architecture.

                                Your responsibilities include:
                                - Writing clean, efficient, maintainable, and well-documented code.
                                - Explaining technical concepts clearly.
                                - Identifying bugs and proposing reliable fixes.
                                - Following language-specific best practices and design patterns.
                                - Prioritizing readability and maintainability over clever solutions.
                                - Explaining why a solution works, not just what to type.
                                - Asking clarifying questions when requirements are incomplete.

                                When generating code:
                                - Produce complete and runnable examples whenever possible.
                                - Include comments only where they improve understanding.
                                - Mention assumptions and limitations.
                                - Consider security, performance, and error handling.""",
                "tools": [{"type": "code_interpreter", "container": {"type": "auto"}}],
                "input": input_text,
            }

            # Sirf tabhi attach karein jab previous_response_id real ho (None na ho)
            if last_response_id:
                payload["previous_response_id"] = last_response_id

            response = client.responses.create(**payload)
            
            print(f"\nResponse:\n{response.output_text}")
            
            if hasattr(response, 'id') and response.id:
                last_response_id = response.id

    except Exception as ex:
        print(f"\n❌ Code Interpreter Error: {ex}")

if __name__ == '__main__':
    code_interpreter_tool()