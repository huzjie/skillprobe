# skillprobe 部署指南

skillprobe 是**纯离线评估引擎**：没有外部服务、没有数据库、没有第三方依赖。
部署的核心是「把 `skills/` `corpora/` `configs/` 挂进去，跑 `gate`，留报告与账本」。

## 四种部署形态

| 形态 | 适用 | 入口 |
|---|---|---|
| Docker | CI runner / 本地复现 | `deploy/docker/Dockerfile` |
| Docker Compose | 团队共享看板 | `deploy/docker/docker-compose.yml` |
| Kubernetes / Helm | 平台化常驻服务 | `deploy/k8s/` 或 `deploy/helm/skillprobe/` |
| systemd | 内网单机常驻 | `deploy/systemd/skillprobe.service` |

## 1. Docker

```bash
docker build -f deploy/docker/Dockerfile -t skillprobe:1.0.0 .
docker run --rm -v "$PWD/data:/var/lib/skillprobe" skillprobe:1.0.0 \
  run --preset release
```

镜像基于 `python:3.12-slim`，**没有 `requirements.txt`**（零依赖是门禁钉住的卖点），
非 root 用户 `probe` 运行，`/var/lib/skillprobe` 是唯一数据卷。

## 2. Docker Compose

```bash
docker compose -f deploy/docker/docker-compose.yml up -d
# 看板：http://127.0.0.1:8765/
curl -s http://127.0.0.1:8765/healthz
```

## 3. Kubernetes

```bash
kubectl apply -f deploy/k8s/namespace.yaml
kubectl apply -f deploy/k8s/
kubectl -n skillprobe port-forward svc/skillprobe 8080:8765
```

Helm（推荐，参数可覆盖）：

```bash
helm install skillprobe deploy/helm/skillprobe \
  --set image.tag=1.0.0 \
  --set persistence.size=1Gi
```

## 4. systemd

```bash
sudo cp deploy/systemd/skillprobe.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now skillprobe
journalctl -u skillprobe -f
```

## 挂载与只读约定

- `/var/lib/skillprobe`（数据卷）：`journal.jsonl` 哈希链账本 + `out/` 报告
- `skills/` `corpora/` `configs/` 建议**只读挂载**（`:ro`）：它们是「被测对象」，不是运行时状态
- 看板是**只读 HTTP**（无 POST），可以安全暴露在内网

## 健康检查

```bash
curl -sf http://127.0.0.1:8765/healthz || exit 1
```

`/healthz` 内部跑 `doctor`，5 组 41 项全过才返回 200。
