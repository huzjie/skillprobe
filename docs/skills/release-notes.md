# release-notes

> 技能说明页（由 `skills/release-notes/SKILL.md` 生成，便于查阅）。

## 概览

| 字段 | 值 |
|---|---|
| 名称 | `release-notes` |
| 分类 | writing |
| 版本 | 1.0.0 |
| 标签 | release, changelog |

**描述**：根据 git 提交与变更日志生成分组的发布说明，区分新增、修复与破坏性变更

## 触发短语（triggers）

- `生成发布说明`
- `release notes`

## 关键词（keywords）

`发布说明`, `changelog`, `版本`, `破坏性变更`, `升级注意事项`, `变更`

## 不适用场景（when_not_use）

- 周报
- 日报

## 怎么用

```bash
python -m skillprobe route --query "<你的问题>"
```

路由命中 `release-notes` 时，Agent 应当按该技能正文的步骤执行。

## 相关

- 语料：`corpora/cases.jsonl` 中 `expected == "release-notes"` 的用例
- 规则：`corpora/rules-response.json`
