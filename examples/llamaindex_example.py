"""
Example: Using the Hallucination Tester with LlamaIndex
"""

from hallucination_tester import run_hallucination_test
# Uncomment these when you have LlamaIndex installed:
# from llama_index import VectorStoreIndex, Document
# from llama_index.llms import OpenAI

# Sample documentation
docs = """
# E-commerce Platform Documentation

## Product Management

### Adding Products
1. Navigate to Products > Add New
2. Fill in required fields: name, price, SKU
3. Upload at least one product image
4. Click "Publish"

## Inventory
- Low stock threshold: 10 units
- Automatic reorder: Enabled for Pro plan
- Stock sync: Real-time for all plans

## Shipping
- Free shipping: Orders over $50
- Standard shipping: 5-7 business days
- Express shipping: 2-3 business days
- International: 10-15 business days

## Payment Processing
Supported payment methods:
- Credit/Debit cards (Visa, Mastercard, Amex)
- PayPal
- Apple Pay
- Google Pay

Transaction fees:
- Standard: 2.9% + $0.30 per transaction
- Volume discount: Contact sales for 10,000+ monthly transactions

## Customer Support
- Email: support@ecommerce.example.com
- Live chat: Available 9 AM - 5 PM EST
- Knowledge base: help.ecommerce.example.com
"""


def create_llamaindex_bot(documentation):
    """
    Create a LlamaIndex RAG bot.
    
    Uncomment and modify this when you have LlamaIndex installed.
    """
    # # Create documents
    # documents = [Document(text=documentation)]
    # 
    # # Create index
    # index = VectorStoreIndex.from_documents(documents)
    # 
    # # Create query engine
    # query_engine = index.as_query_engine()
    # 
    # def bot_function(question: str) -> str:
    #     response = query_engine.query(question)
    #     return str(response)
    # 
    # return bot_function
    
    # Placeholder for demo
    def placeholder_bot(question: str) -> str:
        return "This is a placeholder. Install LlamaIndex to use the real implementation."
    
    return placeholder_bot


if __name__ == "__main__":
    print("🦙 LlamaIndex + Hallucination Tester Example\n")
    
    # Create bot
    bot = create_llamaindex_bot(docs)
    
    # Run hallucination test
    report = run_hallucination_test(docs, bot, num_questions=15)
    
    print("\n✅ Test complete!")
    print(f"Found {report['summary']['hallucinations_found']} hallucinations")
