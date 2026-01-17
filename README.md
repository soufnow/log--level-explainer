# Log Level Explainer

Understand common logging levels and when to use them.

**More cybersecurity tools at [Entry To Cyber](https://entrytocyber.com)**

Tool page: https://entrytocyber.com/tools/log-level-explainer/

---

## Features

- Explain common log levels (TRACE to CRITICAL)
- Lookup by exact level name or alias
- Search by keyword in descriptions
- JSON output for scripting
- Quick list of all levels

## Installation

```bash
git clone https://github.com/soufnow/log-level-explainer.git
cd log-level-explainer
```

No dependencies - Python 3.6+ only.

## Usage

### Lookup by Level

```bash
python log_level_explainer.py INFO
python log_level_explainer.py -l WARN
python log_level_explainer.py fatal
```

### Search by Text

```bash
python log_level_explainer.py -s debugging
python log_level_explainer.py "system stop"
```

### List Levels

```bash
python log_level_explainer.py --list
```

### JSON Output

```bash
python log_level_explainer.py ERROR -j
```

## Example Output

```
==================================================================
         LOG LEVEL EXPLAINER
==================================================================
Level      Severity Aliases          Description
-----------------------------------------------
INFO       2        -                Normal runtime events like startup, shutdown, and milestones.

More tools: https://entrytocyber.com
==================================================================
```

## Options

| Flag | Description |
|------|-------------|
| `-l, --level` | Exact log level (e.g., INFO, WARN) |
| `-s, --search` | Search by text |
| `--list` | List all log levels |
| `-j, --json` | JSON output |
| `-q, --quiet` | Output rows only |

## Author

**Soufiane Taoufik** - [entrytocyber.com](https://entrytocyber.com)

## License

MIT License
