# ADR-0015 category 通道只认整词、权重压到 0.18

## 背景
category 用子串匹配（`cat in query.lower()`）时，`ai` 会命中 `explain`
里的 `ai`；权重 0.35 又大，导致「EXPLAIN 显示全表扫描」被判给 prompt-tune。

## 决定
category 只在「query 词元里整词等于 category」时给 +0.18。
子串不算数，权重从 0.35 降到 0.18。

## 后果
- 分类不再压过真正的关键词信号
- 用户显式说「ai」这类分类词时仍然有效
