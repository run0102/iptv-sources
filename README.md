# iptv-sources

![channels](https://img.shields.io/badge/channels-53-blue)
![lines](https://img.shields.io/badge/lines-53-green)
![format](https://img.shields.io/badge/format-m3u-purple)
![updated](https://img.shields.io/badge/updated-2026--12--30-orange)

面向 myTV 的电信 IPTV 组播订阅源。频道与分类沿用家庭电视原有 m3u，线路经过低并发测速后择优，每个频道只保留一条当前最优线路。

## 订阅地址

```text
https://raw.githubusercontent.com/run0102/iptv-sources/main/iptv_merged_20261212.txt
```

> `iptv_merged_20261212.txt` 是两台 myTV 已经订阅的固定路径。后续只更新文件内容，不改名、不移动，避免电视断源。

## 当前状态

| 项目 | 值 |
| --- | --- |
| 数据版本 | 2026-12-30 |
| 分组 | 3（央视频道 17 / 卫视频道 35 / 浙江 1） |
| 频道 | 53 |
| 线路 | 53（每频道 1 条） |
| 线路类型 | 纯组播（`rtp/239.x.x.x`） |
| 订阅格式 | myTV 远程源，`m3u` |
| 已知例外 | 无固定失效频道；代理偶发超时，播放器会自动重试 |

## 快速开始

### myTV

1. 进入 myTV 设置，找到「直播源」并新增。
2. 类型选择「远程」，格式选择 `m3u`。
3. 粘贴上方订阅地址，保存并切换为当前源。
4. 如果 `raw.githubusercontent.com` 直连超时，在 myTV 设置中启用 GitHub 镜像；家庭两台电视实测 `GHFAST`、`GEEKERTAO` 可用。

### 其他播放器

VLC、PotPlayer 等可直接打开订阅地址。线路为运营商内网组播，通常需要在对应网络环境内播放。

## 目录结构

```text
.
├── iptv_merged_20261212.txt   # myTV 订阅文件（固定路径）
├── README.md                  # 本说明
├── CHANGELOG.md               # 更新记录
├── docs/
│   ├── 使用说明.md
│   ├── 频道列表.md
│   ├── 数据来源与生成方法.md
│   └── 许可与免责声明.md
└── scripts/
    └── validate_source.py     # 订阅文件校验
```

## 维护原则

- 频道名称、分类和顺序以原有 `mama_iptv.m3u` 为准，不擅自增删频道。
- 候选线路来自合并源，逐条低并发探测，每个频道只保留测速最优的一条。
- 不包含任何账号、Cookie、token 或付费源地址。
- 每次更新先跑 `python scripts/validate_source.py`，通过后再推送。

## 文档

- [使用说明](docs/使用说明.md)
- [频道列表](docs/频道列表.md)
- [数据来源与生成方法](docs/数据来源与生成方法.md)
- [许可与免责声明](docs/许可与免责声明.md)
- [更新记录](CHANGELOG.md)
