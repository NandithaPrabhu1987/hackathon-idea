"""
Example: Using the Hallucination Tester with LangChain
"""

from hallucination_tester import run_hallucination_test
# Uncomment these when you have LangChain installed:
# from langchain.chains import RetrievalQA
# from langchain.embeddings import OpenAIEmbeddings
# from langchain.vectorstores import Chroma
# from langchain.text_splitter import CharacterTextSplitter
# from langchain.llms import OpenAI

# Sample documentation
docs = """
# API Documentation

## Authentication
All API requests require an API key passed in the Authorization header:
Authorization: Bearer YOUR_API_KEY

## Rate Limits
- Free tier: 100 requests per minute
- Pro tier: 1000 requests per minute
- Enterprise: Custom limits

## Endpoints

### GET /api/users
Retrieve user information.

Parameters:
- id (required): User ID
- include_deleted (optional): Include deleted users

Response: User object with id, name, email

### POST /api/users
Create a new user.

Required fields:
- name: User's full name
- email: Valid email address

## Error Codes
- 400: Bad Request
- 401: Unauthorized
- 429: Rate Limit Exceeded
- 500: Internal Server Error
"""


def create_langchain_bot(documentation):
    """
    Create a LangChain RAG bot.
    
    Uncomment and modify this when you have LangChain installed.
    """
    # # Split documentation into chunks
    # text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    # texts = text_splitter.split_text(documentation)
    # 
    # # Create embeddings and vector store
    # embeddings = OpenAIEmbeddings()
    # vectorstore = Chroma.from_texts(texts, embeddings)
    # 
    # # Create QA chain
    # llm = OpenAI(temperature=0)
    # qa_chain = RetrievalQA.from_chain_type(
    #     llm=llm,
    #     chain_type="stuff",
    #     retriever=vectorstore.as_retriever()
    # )
    # 
    # def bot_function(question: str) -> str:
    #     return qa_chain.run(question)
    # 
    # return bot_function
    
    # Placeholder for demo
    def placeholder_bot(question: str) -> str:
        return "This is a placeholder. Install LangChain to use the real implementation."
    
    return placeholder_bot


if __name__ == "__main__":
    print("🔗 LangChain + Hallucination Tester Example\n")
    
    # Create bot
    bot = create_langchain_bot(docs)
    
    # Run hallucination test
    report = run_hallucination_test(docs, bot, num_questions=15)
    
    print("\n✅ Test complete!")
    print(f"Found {report['summary']['hallucinations_found']} hallucinations")
