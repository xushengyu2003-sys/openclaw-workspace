

---

# 记忆文件每日备份任务 ✅
# 每天 23:00 执行

## 备份内容
### 🔴 核心身份文件 (必须)
- SOUL.md (核心人格)
- IDENTITY.md (身份信息)
- USER.md (用户信息)
- AGENTS.md (代理配置)
- BOOTSTRAP.md (启动指南)
- HEARTBEAT.md (定时任务配置)
- TOOLS.md (工具配置)

### 🟡 记忆数据 (必须)
- memory/MEMORY.md (长期记忆)
- memory/*.sqlite (记忆数据库)

### 🟢 技能与脚本 (建议)
- skills/ (自定义技能)
- scripts/ (实用脚本)

### 🔵 工作项目 (建议)
- workspace/xp_analysis/ (小鹏汽车日报)
- workspace/ai-weekly-digest/ (AI精华采集)
- workspace/ai-coding-course/ (编程课程)

## 备份位置
`D:\openclawbackup\memory`

## 执行命令
```powershell
powershell -ExecutionPolicy Bypass -File "D:\openclawbackup\memory\full-backup.ps1"
```

## 恢复方法
```powershell
powershell -ExecutionPolicy Bypass -File "D:\openclawbackup\memory\restore.ps1"
```

## 首次备份
- **时间**: 2026-03-12 16:26:07
- **状态**: ✅ 完整备份成功
- **恢复指南**: `D:\openclawbackup\memory\README.md`

## 自动执行
- **频率**: 每日 23:00
- **心跳任务ID**: memory_backup
- **最后执行**: 见 heartbeat-state.json
