import streamlit as st
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# 1. 加载文档并构建知识库
def load_documents():
    st.write("加载文档并构建知识库，请稍等...")
    loader = PyPDFDirectoryLoader("docs/")
    docs = loader.load()

    # 2. 文档切分
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    splits = text_splitter.split_documents(docs)

    # 3. 向量化并存入 Chroma 向量数据库
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    vectorstore = Chroma.from_documents(
        documents=splits, 
        embedding=embeddings, 
        persist_directory="./chroma_db"
    )

    return vectorstore

# 4. 设置模型和检索器
def setup_chain(vectorstore):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
    llm = ChatOllama(model="qwen2:7b", temperature=0.3)

    prompt = ChatPromptTemplate.from_template("""
    你是一个有帮助的助手。请严格基于以下上下文回答问题。
    如果上下文里没有相关信息，请直接说“我在你的文档中没有找到相关内容”。

    上下文：
    {context}

    问题：{question}
    回答：
    """)

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain

# 5. 主函数，用来启动网页界面
def main():
    st.title("本地知识库问答系统")
    vectorstore = load_documents()  # 加载文档并创建知识库
    rag_chain = setup_chain(vectorstore)  # 设置检索器和大模型

    # 创建用户输入框
    question = st.text_input("请输入您的问题:")

    if question:
        try:
            answer = rag_chain.invoke(question)
            st.write(f"回答: {answer}")
        except Exception as e:
            st.write(f"出错了: {str(e)}")

    # 如果需要，可以添加一个按钮来退出
    if st.button('退出'):
        st.stop()

if __name__ == "__main__":
    main()