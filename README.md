# app-ml-lab

Experimental Python 3.11+ CLI for local and SSH experiment execution. Author: Mateusz Pomianek. Apache-2.0.

Create experiment.json:

```json
{"command": ["python", "train.py"], "cwd": "/path/to/project"}
```

```bash
python src/ml_lab.py experiment.json
python src/ml_lab.py experiment.json --execute
python -m unittest discover -s tests -v
```

Add "host": "user@server" for remote execution with an existing OpenSSH configuration and POSIX remote shell. Only execute trusted configurations. Default mode prints configuration without executing it; avoid storing secrets in configuration. Remote execution requires existing SSH authentication. No GUI, scheduler or verified Android runtime yet.
