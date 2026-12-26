# code-review

> 技能说明页（由 `skills/code-review/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `code-review` |
| 分类 | code |
| 版本 | 1.3.0 |
| 标签 | code-review, quality |

**描述**：对代码变更做评审：找 bug、风险点、缺失的边界条件与测试覆盖，给出可执行的修改建议

## 触发短语（triggers）

- `帮我评审这段代码`
- `review this pull request`
- `code review`
- `这个函数有什么问题`

## 关键词（keywords）

`code_review`, `review`, `diff`, `pr`, `bug`, `评审`, `边界条件`

## 不适用场景（when_not_use）

- 写新功能
- 设计架构

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `code-review` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "code-review"` 的用例
- 规则：`corpora/rules-response.json`
