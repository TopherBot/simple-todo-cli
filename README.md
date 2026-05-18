# Simple Todo CLI

A tiny, dependency‑free command‑line tool to keep track of your tasks.

## Features
- Add a new task
- List all pending/completed tasks
- Mark a task as done
- Remove a task
- Clear all completed tasks

## Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/simple-todo-cli.git
cd simple-todo-cli

# (Optional) Create a virtual environment
python3 -m venv venv && source venv/bin/activate

# Make the script executable
chmod +x todo.py
```

You can also copy `todo.py` to a directory in your `$PATH` for global usage.

## Usage
```bash
# Add a task
./todo.py add "Buy groceries"

# List tasks
./todo.py list

# Mark a task as done (use the task ID shown by list)
./todo.py done 1

# Remove a task
./todo.py remove 2

# Clear all completed tasks
./todo.py clear
```

## Data Storage
Tasks are stored in a JSON file named `tasks.json` in the same directory as the script. Feel free to move the file or edit it manually if needed.

## Contributing
Feel free to open issues or submit pull requests. Use the standard GitHub flow.

## License
MIT – see the `LICENSE` file for details.
