import requests
import gradio as gr

LM_STUDIO_API_URL = "http://localhost:1234/v1/chat/completions"

def chat_with_lmstudio(messages):
    payload = {
        "model": "local-model",
        "messages": messages,
        "temperature": 0.7,
        "max_tokens": 4096,
        "stream": False
    }
    
    try:
        response = requests.post(LM_STUDIO_API_URL, json=payload, timeout=120)
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"]
    except requests.exceptions.ConnectionError:
        return "错误：无法连接到 LM Studio。请确保 LM Studio 正在运行并已加载模型。"
    except Exception as e:
        return f"错误：{str(e)}"

def respond(message, chat_history):
    chat_history = chat_history or []
    
    messages = [
        {"role": "system", "content": "You are a helpful TCM medical assistant named 仲景中医大语言模型, created by 医哲未来 of Fudan University."}
    ]
    
    for entry in chat_history:
        if "role" in entry:
            messages.append({"role": entry["role"], "content": entry["content"]})
    
    messages.append({"role": "user", "content": message})
    
    assistant_response = chat_with_lmstudio(messages)
    
    new_entries = [{"role": "user", "content": message}, {"role": "assistant", "content": assistant_response}]
    chat_history = chat_history + new_entries
    return "", chat_history

with gr.Blocks(title="仲景GPT - LM Studio") as demo:
    gr.Markdown("# 仲景GPT - LM Studio\n\n博极医源，精勤不倦。Unlocking the Wisdom of Traditional Chinese Medicine with AI.\n\n请确保 LM Studio 已加载 zhongjing-2-1_8b 模型并启动本地 API 服务器。")
    
    with gr.Row():
        chatbot = gr.Chatbot(label="对话历史", height=500)
    
    with gr.Row():
        msg = gr.Textbox(label="输入问题", placeholder="输入你的问题...", scale=4)
        submit_btn = gr.Button("发送", variant="primary", scale=1)
    
    with gr.Row():
        clear_btn = gr.Button("清除对话")
    
    submit_btn.click(respond, inputs=[msg, chatbot], outputs=[msg, chatbot])
    msg.submit(respond, inputs=[msg, chatbot], outputs=[msg, chatbot])
    clear_btn.click(lambda: ("", []), outputs=[msg, chatbot])

demo.launch(share=False, server_name="0.0.0.0")
