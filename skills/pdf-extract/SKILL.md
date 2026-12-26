---
name: pdf-extract
description: 从 PDF 文档里提取正文文本、表格和元数据，支持按页范围抽取与编码修复
triggers:
  - 提取 PDF 里的文本
  - extract text from pdf
  - pdf parse tables
keywords: [pdf, parse, text, tables, 解析]
when_not_use: [生成 PDF, 排版]
category: docs
tags: [pdf, text]
version: 1.4.0
---

# PDF 文本提取

用于把 PDF 转成结构化的文本与表格。

## 步骤
1. 读取用户指定的文件与页范围
2. 逐页解析文本层；扫描件提示需要 OCR
3. 表格单独输出为 Markdown 表格
4. 返回：正文 + 表格 + 元数据（页数、标题、作者）
