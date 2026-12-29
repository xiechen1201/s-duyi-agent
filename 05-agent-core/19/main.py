from agent.tool import registry
from agent.session import Session
from agent.model import Model

session = Session()
session.tools = registry.schemas()

session.add_message({"role": "user", "content": "请在当前目录新建一个`uv.md`文件，写入UV的安装教程。直接新建就好"})

model = Model()
resp = model.invoke_stream(session)

call_msg = registry.invoke(session.messages[-1])

if call_msg:
    session.messages += call_msg

model.invoke_stream(session)