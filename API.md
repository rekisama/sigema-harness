# 接入大模型

使用 Python 3.8 或更高版本，无需第三方库。按下表设置密钥环境变量。示例中的 `your-model` 要换成支持工具调用的模型 ID。

| 接口 | 导入 | 环境变量 | 默认 base_url |
|---|---|---|---|
| OpenAI Chat Completions | `from gpt import gpt` | `OPENAI_API_KEY` | `https://api.openai.com/v1` |
| Anthropic Messages | `from claude import claude` | `ANTHROPIC_API_KEY` | `https://api.anthropic.com/v1` |
| Gemini GenerateContent | `from gemini import gemini` | `GEMINI_API_KEY` | `https://generativelanguage.googleapis.com/v1beta` |
| 通义千问（中国内地） | `from qwen import qwen` | `DASHSCOPE_API_KEY` | `https://dashscope.aliyuncs.com/compatible-mode/v1` |
| Grok | `from grok import grok` | `XAI_API_KEY` | `https://api.x.ai/v1` |

## 调用工具

```python
from gpt import gpt
from jiba import run

def add(a: int, b: int):
    """计算两个整数的和。"""
    return a + b

tools = {"add": add}
agent = gpt(model="your-model", tools=tools)
status, log = run(agent, "请调用 add 计算 114 + 514。", tools=tools)
print(status, log[-1] if log else None)
```

切换模型时，按表格替换导入语句，再把 `gpt(...)` 换成 表中对应的函数。Gemini 的模型 ID 不带 `models/` 前缀。

适配器负责向模型描述工具，`run` 负责执行，所以两处传入同一个 `tools`。只聊天时，两处都省略。默认自动执行，请只注册可信工具，或用 `run` 的 `approve` 回调逐次审批。

## 参数与限制

五个适配器都接受 `key`、`system`、`timeout`（默认 60 秒）和 `base_url`（自动追加接口路径）。使用其他服务时，请用 `key` 显式传入该服务的密钥。Claude 还接受 `max_tokens`（默认 4096）。

千问与 Grok 复用 Chat Completions 协议。千问默认连接中国内地，其他地域请按密钥所属地域指定 `base_url`。具体模型是否支持图片、工具和流式组合调用，取决于服务端。

## 流式输出与图片输入

```python
from api import image
from jiba import run
from qwen import qwen

agent = qwen(model="your-vision-model", stream=lambda text: print(text, end="", flush=True))
status, log = run(agent, ["比较两张图的不同。", image("a.png"), image("b.jpg")])
```

`stream` 是接收文本片段的回调，不传则使用非流式请求。`run` 仍返回完整结果，不必再次打印。工具参数在整轮响应接收完毕后才会交给工具。中途断流时，已显示的文字不会撤回。

`image` 读取本地 PNG、JPEG 或 WebP，跟随任务发送给模型服务，每轮都会重发。可在列表中交替放置文字与图片；纯文字仍可直接传字符串。不支持音频或视频。

## 并行工具调用

在上面的工具示例中把构造器改为 `gpt(model="your-model", tools=tools, parallel=True)`。五个入口都接受 `parallel` 和 `stream`，可同时启用。OpenAI 兼容服务使用工具时需支持 `parallel_tool_calls`。

默认拒绝同一轮的多个调用。开启后，若模型返回多个调用，`run` 先按顺序对每个调用执行 `approve`，任一拒绝则整批不执行。通过后最多 8 个线程并发执行，按请求顺序回传。只对可安全并发的工具开启；工具异常会向外传播，已发生的副作用不会回滚。

一批算一步，`on_step` 收到 `{"batch": [调用, ...]}`，日志记录 `{"batch": [工具执行记录, ...]}`。单调用格式不变。暂停后，用原任务、同一适配器和 `log=log` 再次调用 `run` 即可继续。

工具参数支持 `str`、`int`、`float`、`bool`、`list` 和 `dict`，返回值须可序列化为 JSON。运行 `python -B -m doctest tests.md` 可离线检查五个适配器。
