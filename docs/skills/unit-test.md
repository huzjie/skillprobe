# unit-test

> 技能说明页（由 `skills/unit-test/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `unit-test` |
| 分类 | code |
| 版本 | 1.1.0 |
| 标签 | testing, unit-test |

**描述**：为函数或模块生成单元测试：边界值、异常路径、等价类划分与断言设计

## 触发短语（triggers）

- `给这个函数写单测`
- `write unit tests for this`
- `补一下测试用例`
- `边界条件怎么测`

## 关键词（keywords）

`unit test`, `pytest`, `coverage`, `单测`, `测试用例`, `断言`, `边界值`

## 不适用场景（when_not_use）

- 性能测试
- 压测

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `unit-test` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "unit-test"` 的用例
- 规则：`corpora/rules-response.json`
