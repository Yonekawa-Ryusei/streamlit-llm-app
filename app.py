import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage
from langchain.llms import OpenAI
from dotenv import load_dotenv

load_dotenv()

# LLMに問い合わせる関数
def get_llm_response(user_input: str, expert_type: str) -> str:
    if expert_type == "スポーツ":
        system_message = "あなたは日本のスポーツ領域の専門家です。"
    else:
        system_message = "あなたは日本の政治領域の専門家です。"
    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content=system_message),
        HumanMessage(content=user_input)
    ])
    llm = OpenAI()  
    response = llm.invoke(prompt.format())
    return response

# Webアプリの概要・操作方法
st.title("専門家LLM質問アプリ")
st.markdown("""
このWebアプリは、入力した質問に対して、選択した分野（スポーツまたは政治）の日本の専門家としてLLMが回答します。  
操作方法：  
1. 下のラジオボタンで分野を選択  
2. 質問を入力して「送信」ボタンを押してください  
""")

# ラジオボタンで専門家分野を選択
expert_type = st.radio("専門家の種類を選択してください", ("スポーツ", "政治"))

# 入力フォーム
user_input = st.text_input("質問を入力してください")

if st.button("送信"):
    if user_input:
        response = get_llm_response(user_input, expert_type)
        st.markdown("### 回答")
        st.write(response)
    else:
        st.warning("質問を入力してください。")