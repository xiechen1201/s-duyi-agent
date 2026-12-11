# Matplotlib 核心概念

图形化工具：

- Matplotlib（基本图形库）

- Seaborn（基于 Matplotlib 的高级图形库）

类似 Numpy 和 Pandas 的关系。

学习 Matplotlib 的目的是借助 Matplotlib 绘制数据可视化图表，梳理一下思路。

```
uv add matplotlib ipympl
```

- ipympl 可以便于我们动态交互。

## Figure

整个画布的对象，在内存中绘制，有很多展示形式。

Figure 内部有很多的子图（Subplot），子图使用的是 Axes 对象进行绘制。

一个 Axes 包含：

- 多个 Axis

- 图形

- 注解