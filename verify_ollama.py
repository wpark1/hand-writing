import ollama
import sys

def check_ollama():
    print("Checking Ollama connection...")
    try:
        # Check if we can list models
        models = ollama.list()
        print("✅ Ollama is running!")
        
        print("\nAvailable Models:")
        found_model = False
        target_model = "qwen3-vl:2b" # Partial match is fine for checking
        
        if 'models' in models:
            for m in models['models']:
                name = m.get('name', 'unknown')
                print(f" - {name}")
                if target_model in name:
                    found_model = True
        
        print("-" * 20)
        if found_model:
            print(f"✅ Found requested model: {target_model}")
        else:
            print(f"⚠️  Could not find '{target_model}' in the list.")
            print(f"   Run: ollama pull {target_model}")
            
    except Exception as e:
        print("❌ Could not connect to Ollama.")
        print(f"Error: {e}")
        print("Make sure Ollama is installed and running ('ollama serve').")
        sys.exit(1)

if __name__ == "__main__":
    check_ollama()
