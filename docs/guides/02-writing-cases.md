# 指南 02 · 用例怎么写才有效

一条用例 = 一个**查询** + 一个**断言**（expected / forbidden）。

```jsonl
{"id":"c001","query":"帮我提取这个 PDF 里的文本和表格","expected":"pdf-extract","difficulty":"easy","tags":["docs","zh"]}
{"id":"n001","query":"今天天气怎么样","forbidden":["pdf-extract"],"tags":["negative"]}
```

## 三个容易踩的坑

1. **查询里必须带信号词**。路由器是按词元重合打分的，
   「这个能帮我处理一下吗」这种没信号的查询会让判定变成抽签。
2. **负向用例必须成组写**。只写一条负向用例，等于只防一个方向；
   `forbidden` 要把所有技能列上，才能测「谁都不该选」。
3. **difficulty 别乱填**。`by_difficulty()` 的统计会按它分桶，
   easy/normal/hard 要跟「这条查询有多难路由」对得上。

## 一条用例的判定来源

```
expected  → ROUTE-EXPECTED（路由是否命中它）
forbidden → ROUTE-FORBIDDEN（是否撞了禁用）
rules     → 12 种 kind 的断言（response/query/routed 三个 scope）
```

路由断言与规则断言是**并集**：任一条不过，整条用例就是 FAIL。
