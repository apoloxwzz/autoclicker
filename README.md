# 🖱️ AutoClicker

A simple, lightweight and straightforward autoclicker built in Python. No GUI, no bloat — just point your mouse, press a key and you're good to go.

---

## ✨ Features

- **Toggle with `L` key** — press once to activate, press again to pause
- **Clicks wherever your mouse is** — no need to set coordinates, just position your cursor
- **Configurable interval** — adjust the click speed in a single line
- **Lightweight** — runs on a separate thread, won't freeze your terminal
- **Minimal dependencies** — only requires `pynput`

---

## 🚀 How to use

**1. Install the dependency:**
```bash
pip install pynput
```

**2. Run the script:**
```bash
python autoclicker.py
```

**3. Controls:**
| Action | How |
|---|---|
| Activate / Pause | Press `L` |
| Quit | `Ctrl+C` in the terminal |

Position your mouse where you want to click before pressing `L`. The autoclicker will start clicking at the cursor's current position.

---

## ⚙️ Configuration

At the top of `autoclicker.py` you'll find two easy-to-edit variables:

```python
INTERVALO    = 0.1   # time in seconds between each click
TECLA_TOGGLE = 'l'   # key to activate/deactivate
```

Want slower clicks? Increase `INTERVALO`. Want a different toggle key? Change `TECLA_TOGGLE`.

---

## 📋 Requirements

- Python 3.6+
- [pynput](https://pypi.org/project/pynput/)

---

## ⚠️ Disclaimer

Use responsibly. Autoclickers may violate the terms of service of some games or applications. The author is not responsible for any misuse of this tool.

---

## 📄 License

MIT — do whatever you want, just don't blame me. 😄
