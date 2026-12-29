# ReAct.md

Reasoning Acting Loop (ReAct)

```
上下文（提示词、工具、用户问题）-> 模型思考 -> 工具调用/普通回复
  if 工具调用:
    调用结果 -> 上下文 -> 模型思考（循环）
  else:
    退出循环
```

