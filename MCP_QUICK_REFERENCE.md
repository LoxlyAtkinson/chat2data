# MCP Quick Reference Card

**Status:** WORKING ✅ | **Updated:** 2025-09-30

---

## 🚀 Quick Start (3 Commands)

```bash
# 1. Install SDK
pip install "mcp[cli]"

# 2. Test it works
python use_mcp_servers.py

# 3. Use in your code
from use_mcp_servers import call_sequential_thinking
```

---

## 📝 Sequential Thinking - One Liner

```python
result = await call_sequential_thinking("Your thought", 1, 3, True)
# thought, thought_number, total_thoughts, next_thought_needed
```

---

## 🎯 Common Patterns

### Single Thought
```python
result = await call_sequential_thinking(
    "Analyze this problem",
    thought_number=1,
    total_thoughts=1,
    next_thought_needed=False  # Final thought
)
```

### Multi-Step Thinking
```python
for i, thought in enumerate(thoughts, 1):
    result = await call_sequential_thinking(
        thought,
        thought_number=i,
        total_thoughts=len(thoughts),
        next_thought_needed=(i < len(thoughts))
    )
```

### Get Result
```python
import json
response = json.loads(result.content[0].text)
print(response['thoughtNumber'])  # 1
print(response['nextThoughtNeeded'])  # True/False
```

---

## 🌐 Playwright MCP

### Take Screenshot
```python
from use_mcp_servers import call_playwright_screenshot
result = await call_playwright_screenshot("http://localhost:8501")
```

### Initialize Browser
```python
from use_mcp_servers import call_playwright_init
result = await call_playwright_init()
```

---

## 📂 File Locations

| File | Purpose | Path |
|------|---------|------|
| **use_mcp_servers.py** | Ready-to-use functions | `.\use_mcp_servers.py` |
| **mcp_integrated_test_example.py** | Integration examples | `.\mcp_integrated_test_example.py` |
| **MCP_ACCESS_SOLUTION.md** | Complete guide | `.\MCP_ACCESS_SOLUTION.md` |
| **FINAL_MCP_ACCESS_REPORT.md** | Full analysis | `.\FINAL_MCP_ACCESS_REPORT.md` |

---

## 🔧 Container Commands

```bash
# Check if containers running
docker ps | findstr mcp

# View Sequential Thinking logs
docker logs kind_liskov

# View Playwright logs
docker logs goofy_pasteur

# Restart if needed
docker restart kind_liskov
```

---

## ⚡ Performance Notes

| Method | Speed | Use Case |
|--------|-------|----------|
| **MCP Call** | ~2s | Critical thinking, planning |
| **Python** | ~0.01s | Fast checks, loops |
| **Hybrid** | Mixed | Best of both worlds |

**Tip:** Use MCP for important decisions, Python for speed.

---

## 🐛 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| Import error | `pip install "mcp[cli]"` |
| Docker not found | Start Docker Desktop |
| Connection lost | Normal - each call creates new connection |
| Unicode error | Add UTF-8 encoding (see solution file) |

---

## 📊 What Works

✅ Sequential Thinking MCP (via Docker)
✅ Playwright MCP (via npx)
✅ Multi-step thinking workflows
✅ Browser automation
✅ Integration with existing code

---

## 💡 Copy-Paste Template

```python
import asyncio
from use_mcp_servers import call_sequential_thinking

async def my_task():
    # Plan
    plan = await call_sequential_thinking(
        "I need to solve this problem...",
        1, 3, True
    )

    # Execute (your code here)

    # Analyze
    analysis = await call_sequential_thinking(
        "Results show...",
        2, 3, True
    )

    # Conclude
    conclusion = await call_sequential_thinking(
        "Therefore...",
        3, 3, False  # Final
    )

asyncio.run(my_task())
```

---

## 📞 Need Help?

1. Read: `MCP_ACCESS_SOLUTION.md` (complete guide)
2. Run: `python use_mcp_servers.py` (see examples)
3. Check: `mcp_integrated_test_example.py` (integration patterns)

---

## 🎓 Key Insight

**You don't need `mcp__*` tools in Claude Code!**

The Python MCP SDK talks directly to MCP servers via stdio.
Same communication protocol Claude Desktop uses.

---

**Last Updated:** 2025-09-30
**Status:** Fully Operational ✅
**Location:** `C:\Users\loxly\Desktop\Projects\Loxly - Personal Projects\Streamlit C2D Test\`