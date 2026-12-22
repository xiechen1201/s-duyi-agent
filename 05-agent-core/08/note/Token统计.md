# Token统计.md

Token 是付费的。

事后统计：调用 API 后，服务商会返回使用的 Token 数量。

事前统计的场景：

- 长度拦截

- 用户剩余额度

- 企业预算前置审批

- 报价前置展示

不同的模型分词表不一致，统计方式也不一样，统计方式有三大类。

## API 统计

模型服务商提供的 API 统计接口，查询 token 用量。

## SDK 统计

某些服务商不提供 API 统计接口，通过 SDK 来统计 token 用量。

## transform 库

即没有 API 接口，也没有 SDK，通过 transform 库来统计 token 用量。

开源模型使用 transform 库来统计 token 用量。