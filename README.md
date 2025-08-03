
# Quine Builder 🌀

Quine Builder is a Python tool that transforms any (non-interactive, deterministic) Python code snippet into a **self-replicating script** — a _quine_. It supports logic that:

- Does not print anything (e.g., function definitions, math).
- Prints **deterministic output** (e.g., print(1), consistent logs).
- Automatically rejects **non-deterministic** output (e.g., with random, time).

---

## 📦 Features

- 🔍 Automatically detects whether your code prints anything and if the output is deterministic.
- 🧠 Builds two types of quines:
  - **Simple**: For silent logic, classic `x=...; print(y+x)` style.
  - **Quoted-output**: Wraps printed output inside triple-quoted strings ("""...""") to preserve it as a comment in the final output.
- 🛑 Rejects noisy / random code (output varies per run).

---

## 🚀 Usage

### 1. Install / Clone

```bash
git clone https://example.com/quine_builder.git
cd quine_builder
python -m pip install -e .
```

Or use locally without installation:

```bash
python -m quine_builder input.py -o output_quine.py
```

### 2. Write a payload script

Example: `payload_no_output.py`

```python
def square(n):
    return n * n
```

Run:

```bash
python -m quine_builder payload_no_output.py -o quine.py
python quine.py  # prints its own source
```

---

## 🖨 Example: Output-producing payload

`payload_output.py`

```python
print(1)
n = 3
m = n * n
```

Build quine:

```bash
python -m quine_builder payload_output.py -o quine_output.py
```

Run:

```
"""
1
"""
print('"""')
print(1)
n = 3
m = n * n
print('"""')
s='print(\'"""\')\nprint(1)\nn = 3\nm = n * n\nprint(\'"""\')\ns=%r\nprint(s%%s)\n'
print(s%s)
```

✔ Output is identical to the file content = true **quine**.

---

## ❌ When it won’t work

If your script prints unpredictable output (random numbers, timestamps, etc), this tool will detect that and abort:

```
✖ Payload prints non-deterministic output; cannot generate quine.
```

---

## 🧩 Architecture

- `builder.py` — decides which quine strategy to use
- `detector.py` — runs the code several times to check output determinism
- `cli.py` — command-line interface: supports `--call` and `--runs`
- `utils.py` — internal helpers

---

## 🧪 Test cases

- ✅ Non-printing logic (functions, math)
- ✅ Fixed prints (e.g. print("Hello"))
- ❌ Random / time / user input

---

## 📝 License

MIT — free for personal, academic, and commercial use.

---

## 🙌 Credits

Designed by an enthusiast of self-replicating programs & Python metaprogramming. Feel free to fork, extend, and build cooler Quines!
