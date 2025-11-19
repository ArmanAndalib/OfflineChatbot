from transformers import AutoTokenizer, AutoModelForCausalLM

# Download and load the model and tokenizer
tokenizer = AutoTokenizer.from_pretrained("HooshvareLab/gpt2-fa")
model = AutoModelForCausalLM.from_pretrained("HooshvareLab/gpt2-fa")

# Save locally if needed
model.save_pretrained("./persian-llama")
tokenizer.save_pretrained("./persian-llama")