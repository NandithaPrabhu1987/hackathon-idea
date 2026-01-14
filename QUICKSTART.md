# 🚀 Quick Start Guide

Get up and running in under 5 minutes!

## Prerequisites

- Python 3.8 or higher
- Anthropic API key ([Get one here](https://console.anthropic.com/))

## Installation

### Option 1: Automated Setup (Recommended)

```bash
# Run the setup script
./setup.sh

# Activate virtual environment
source venv/bin/activate

# Edit .env and add your API key
nano .env  # or use your favorite editor
# Set: ANTHROPIC_API_KEY=your-actual-key-here

# Test the setup
python test_setup.py
```

### Option 2: Manual Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY

# Test the setup
python test_setup.py
```

## Running the Tool

### Option 1: Command Line

```bash
# Run the example
python hallucination_tester.py
```

### Option 2: Web Interface

```bash
# Terminal 1: Start backend
./start.sh
# Or manually: python app.py

# Terminal 2 or Browser: Open the UI
open index.html
# Or navigate to: file:///path/to/hackathon-idea/index.html
```

### Option 3: Python Script

```python
from hallucination_tester import run_hallucination_test

# Your documentation
docs = """
Your documentation text here...
"""

# Your bot function
def my_bot(question):
    return "Your bot's answer"

# Run test
report = run_hallucination_test(docs, my_bot, num_questions=25)
```

## Testing Your Own RAG Bot

### Step 1: Define Your Bot Function

```python
def my_rag_bot(question: str) -> str:
    """
    Replace this with your actual RAG system.
    Must take a string question and return a string answer.
    """
    # Your RAG logic here
    context = retrieve_relevant_docs(question)
    answer = generate_answer(question, context)
    return answer
```

### Step 2: Load Your Documentation

```python
# From file
with open('your_docs.txt', 'r') as f:
    docs = f.read()

# Or as string
docs = """
Your documentation content...
"""
```

### Step 3: Run the Test

```python
from hallucination_tester import run_hallucination_test

report = run_hallucination_test(
    docs=docs,
    bot_function=my_rag_bot,
    num_questions=50  # Adjust as needed
)

# Results are automatically printed
# Access programmatically:
print(f"Hallucination rate: {report['summary']['hallucination_rate']}%")
```

## Integration Examples

### With LangChain

```python
from langchain.chains import RetrievalQA
from hallucination_tester import run_hallucination_test

# Setup your LangChain bot
qa_chain = RetrievalQA.from_chain_type(...)

def my_bot(question):
    return qa_chain.run(question)

# Test it
report = run_hallucination_test(docs, my_bot)
```

### With LlamaIndex

```python
from llama_index import VectorStoreIndex
from hallucination_tester import run_hallucination_test

# Setup your LlamaIndex bot
index = VectorStoreIndex.from_documents(docs)
query_engine = index.as_query_engine()

def my_bot(question):
    return str(query_engine.query(question))

# Test it
report = run_hallucination_test(docs, my_bot)
```

## Troubleshooting

### "ANTHROPIC_API_KEY not found"
- Make sure you created `.env` file
- Make sure it contains: `ANTHROPIC_API_KEY=your-key`
- Make sure you activated the virtual environment

### "Module not found"
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### Backend won't start
```bash
# Check if port 5000 is available
lsof -i :5000

# Use different port
PORT=5001 python app.py
```

### "Import could not be resolved"
This is just a linting warning. The code will work fine when you run it.
To fix: Activate the virtual environment in your IDE.

## Next Steps

1. **Try the examples**: Run `examples/langchain_example.py`
2. **Read the full README**: See `README.md` for detailed documentation
3. **Check the demo guide**: See `DEMO.md` for hackathon presentation tips
4. **Integrate your bot**: Follow examples above

## Need Help?

- Check the FAQ in `README.md`
- Look at example integrations in `examples/`
- Review the demo guide in `DEMO.md`

---

**You're all set! Start testing your RAG system now! 🎉**
