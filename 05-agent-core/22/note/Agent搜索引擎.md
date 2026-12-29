# Agent 搜索引擎

Agent 交互的时候可能需要上网搜索，本质上也是给 AI 提供工具。

本质上就是在上下文的时候再提供一个工具 web_search，用于搜索互联网。

如何实现？

最简单的方式就是放起一个 HTTP 请求，例如百度渡一。

但是作为结果不太好。

- 包含大量的 CSS 样式、标签或者广告、JS 代码等污染，然后更多的 Token 消耗
- 注意力被分散

> 上下文特点：1、上下文过多的时候，注意力容易被分散。2、注意力会重点关注系统提示词、上下文末尾的内容。

- CSR（客户端渲染）页面没有任何内容 `<div id="app"></div>`，实际内容靠 JS 渲染
- 大量无用的信息
- 深层的链接

web_search 应该返回什么结果给大模型？

期望能给 AI 看的内容，需要更加适合 Agent 调用的搜索引擎。

- Firecrawl：https://www.firecrawl.dev/
- Tavily：https://www.tavily.com/（推荐）
- AnySearch：http://www.anysearch.com/
- Brave：https://brave.com/
- Exa: https://exa.ai/
