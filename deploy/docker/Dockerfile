# syntax=docker/dockerfile:1
# skillprobe —— 零第三方依赖，所以镜像只需要一个 python:3.12-slim 基础层
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    SKILLPROBE_WORKSPACE=/var/lib/skillprobe

WORKDIR /app

# 没有 requirements.txt —— 零依赖是 check_deps 门禁钉住的卖点
COPY skillprobe ./skillprobe
COPY skills ./skills
COPY corpora ./corpora
COPY configs ./configs
COPY schemas ./schemas
COPY baselines ./baselines
COPY tools ./tools
COPY examples ./examples
COPY docs ./docs
COPY scripts ./scripts
COPY README.md ./README.md
COPY pyproject.toml ./pyproject.toml

# 非 root 运行
RUN useradd -m -u 1000 probe \
    && mkdir -p /var/lib/skillprobe \
    && chown -R probe:probe /var/lib/skillprobe /app
USER probe

VOLUME ["/var/lib/skillprobe"]
EXPOSE 8765

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8765/healthz').read()" || exit 1

ENTRYPOINT ["python", "-m", "skillprobe"]
CMD ["serve", "--port", "8765", "--workspace", "/var/lib/skillprobe"]
