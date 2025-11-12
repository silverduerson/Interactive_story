from transformers import pipeline

# Load GPT-2 text generation pipeline on CPU
generator = pipeline("text-generation", model="gpt2", device=-1)

print("Welcome to the Interactive Storyteller!")
print("Type 'quit' at any point to exit.\n")
from transformers import pipeline

# Load GPT-2 text generation pipeline on CPU
generator = pipeline("text-generation", model="gpt2", device=-1)

print("Welcome to the Interactive Storyteller!")
print("Type 'quit' at any point to exit.\n")

# Initial story prompt
prompt = input("Enter the starting prompt for your story: ")
story = prompt

while True:
    # Generate story continuation
    continuation = generator(
        prompt,
        max_new_tokens=50,
        num_return_sequences=1,
        pad_token_id=generator.tokenizer.eos_token_id
    )

    generated_text = continuation[0]['generated_text']
    
    # Append only the new part of the text
    new_text = generated_text[len(prompt):]
    story += new_text

    # Show generated continuation to the user
    print("\nStory so far:\n")
    print(story)
    print("\n--- End of current generation ---\n")
    
    # Ask user for the next part of the story
    user_input = input("How should the story continue? (or type 'quit' to end): ")
    if user_input.lower() in ['quit', 'exit']:
        print("\nFinal Story:\n")
        print(story)
        break

    # The user input becomes the next prompt
    prompt = user_input
