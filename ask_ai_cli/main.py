from openai import OpenAI
import argparse
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()


def get_completion(model, input):
    response = client.responses.create(
        model=model,
        input=input
    )
    return response.output_text



def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", type=str, default="gpt-5")
    parser.add_argument("--input", type=str, default="Write a one-sentence bedtime story about a unicorn.")
    args = parser.parse_args()

    model = args.model
    input = args.input
    response = get_completion(model, input)
    print(response)

if __name__ == "__main__":
    main() 