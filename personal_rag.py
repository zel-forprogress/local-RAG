from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# 1. 加载你的文档
loader = PyPDFDirectoryLoader("docs/")
docs = loader.load()

# 2. 分块
text_splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
splits = text_splitter.split_documents(docs)

# 3. 向量化并存入数据库
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vectorstore = Chroma.from_documents(
    documents=splits, 
    embedding=embeddings, 
    persist_directory="./chroma_db"
)

# 4. 检索器 + 大模型
retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
llm = ChatOllama(model="qwen2:7b", temperature=0.3)

# 5. Prompt 模板
prompt = ChatPromptTemplate.from_template("""
你是一个有帮助的助手。请只基于以下上下文回答问题。
如果不知道，就说“我在你的文档中没有找到相关信息”。
上下文：
{context}

问题：{question}
回答：
""")

# 6. RAG 链
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# 测试使用
if __name__ == "__main__":
    while True:
        question = input("\n请输入你的问题（输入 exit 退出）：")
        if question.lower() == "exit":
            break
        print("\n回答：", rag_chain.invoke(question))