# llm_test.py
import os
import pytest
from openai import OpenAI, OpenAIError

# Get API key from environment
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise EnvironmentError(
        "OPENAI_API_KEY environment variable not set. "
        "Please set it using: setx OPENAI_API_KEY \"YOUR_KEY\""
    )

# Initialize OpenAI client
client = OpenAI(api_key=api_key)

def test_chat_completion():
    """
    Simple test to check if ChatCompletion API works.
    """
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Hello! How are you?"}
            ]
        )
    except OpenAIError as e:
        pytest.fail(f"OpenAI API call failed: {e}")

    # Extract the assistant's reply
    assistant_reply = response.choices[0].message.content
    print("Assistant reply:", assistant_reply)

    # Assertions for testing
    assert isinstance(assistant_reply, str)
    assert len(assistant_reply) > 0

if __name__ == "__main__":
    import sys
    sys.exit(pytest.main([__file__, "-q"]))
