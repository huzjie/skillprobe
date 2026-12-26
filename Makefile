.DEFAULT_GOAL := help
PY ?= python

.PHONY: help test doctor gates verify examples run gate baseline verify-journal serve clean fmt

help: ## 显示本帮助
	@echo "skillprobe make targets:"
	@echo "  make test          跑单测（unittest discover）"
	@echo "  make doctor        自检（5 组 41 项）"
	@echo "  make gates         跑 8 道门禁"
	@echo "  make examples      跑 16 个可跑示例"
	@echo "  make verify        一键验收（所有）"
	@echo "  make run           跑评估并出报告（release 预设）"
	@echo "  make gate          发布门禁（带基线 diff + strict）"
	@echo "  make baseline      生成基线快照"
	@echo "  make serve         起本地只读看板（:8080）"
	@echo "  make clean         清临时产物"

test: ## 跑单测
	$(PY) -m unittest discover -s tests -q

doctor: ## 自检
	$(PY) -m skillprobe doctor

gates: ## 8 道门禁
	$(PY) tools/check_deps.py
	$(PY) tools/check_layers.py
	$(PY) tools/check_presets.py
	$(PY) tools/check_schema.py
	$(PY) tools/check_corpus.py
	$(PY) tools/check_docs.py
	$(PY) tools/check_claims.py
	$(PY) tools/healthcheck.py

examples: ## 跑全部示例
	@for f in examples/[0-9]*.py; do \
		echo "--- $$f"; $(PY) "$$f" >/dev/null || exit 1; \
	done
	@echo "ALL EXAMPLES PASS"

verify: ## 一键验收
	$(PY) scripts/verify_all.py

run: ## 跑评估并出报告
	$(PY) -m skillprobe run --preset release

gate: ## 发布门禁（带基线）
	$(PY) -m skillprobe gate --preset release --baseline baselines/v1.json --strict

baseline: ## 生成基线
	$(PY) -m skillprobe baseline --preset release --out baselines/v1.json

verify-journal: ## 校验账本
	$(PY) -m skillprobe journal --verify

serve: ## 起本地看板
	$(PY) -m skillprobe serve --port 8080

clean: ## 清临时产物
	rm -rf data/out data/journal.jsonl 2>/dev/null || true
	find . -type d -name __pycache__ -prune -exec rm -rf {} + 2>/dev/null || true
