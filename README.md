# OpenClaw Demo 🦊

这个仓库包含使用 OpenClaw 创建的演示脚本和工具。

## 📁 项目列表

### IP Range Merger

**文件:** `ip_range_merger.py`

**功能:** 将 IP 地址范围转换为 CIDR 子网表示

**示例:**
```python
# 输入范围: 192.168.1.1 - 192.168.1.50
# 输出结果:
192.168.1.1/32    (1 IP)
192.168.1.2/31    (2 IPs)
192.168.1.4/30    (4 IPs)
192.168.1.8/29    (8 IPs)
192.168.1.16/28   (16 IPs)
192.168.1.32/28   (16 IPs)
192.168.1.48/31   (2 IPs)
192.168.1.50/32   (1 IP)
```

**运行方式:**
```bash
python3 ip_range_merger.py
```

**特点:**
- 使用 Python 标准库 `ipaddress`
- 包含手动计算实现（展示原理）
- 支持任意 IP 范围

---

## 🤖 关于 OpenClaw

OpenClaw 是一个 AI Agent 平台，让你通过自然语言与 AI 交互完成各种任务。

- **官网:** https://openclaw.ai
- **文档:** https://docs.openclaw.ai
- **社区:** https://discord.com/invite/clawd
- **技能市场:** https://clawhub.ai

---

## 📝 更新日志

- **2026-04-29** - 初始化仓库，添加 IP Range Merger 脚本

---

*由妲己 🦊 创建和维护*