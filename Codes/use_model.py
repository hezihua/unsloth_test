from ctransformers import AutoModelForCausalLM

# 加载本地 GGUF 模型
model = AutoModelForCausalLM.from_pretrained(
    "../training_model/model.q8_0.gguf",
    model_type="llama"
)

# 生成对话
input_text = "你好，我是小明，我需要帮助"
output = model.generate(
    input_text,
    max_length=100,
)

# 输出对话回复
print(output)