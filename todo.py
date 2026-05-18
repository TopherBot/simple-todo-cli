#!/usr/bin/env python3
"""Simple Todo CLI

A minimal command‑line todo manager storing tasks in a local JSON file.
Supported commands:
  add "task description"
  list [--all]
  done <id>
  remove <id>
  clear
"""
import argparse
import json
import os
import sys
from pathlib import Path

TASK_FILE = Path(__file__).with_name('tasks.json')

def load_tasks():
    if TASK_FILE.exists():
        with open(TASK_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASK_FILE, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, indent=2)

def add_task(description):
    tasks = load_tasks()
    tasks.append({"id": len(tasks) + 1, "desc": description, "done": False})
    save_tasks(tasks)
    print(f"Added task #{len(tasks)}: {description}")

def list_tasks(show_all=False):
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    print("ID  Status  Description")
    print("--  ------  -----------")
    for t in tasks:
        if not show_all and t["done"]:
            continue
        status = "✔" if t["done"] else "✖"
        print(f"{t['id']:>2}  {status}      {t['desc']}")

def mark_done(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            if t["done"]:
                print(f"Task #{task_id} is already marked as done.")
            else:
                t["done"] = True
                save_tasks(tasks)
                print(f"Task #{task_id} marked as done.")
            return
    print(f"Task #{task_id} not found.")

def remove_task(task_id):
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        print(f"Task #{task_id} not found.")
        return
    # Re‑assign IDs to keep them sequential
    for idx, t in enumerate(new_tasks, start=1):
        t["id"] = idx
    save_tasks(new_tasks)
    print(f"Task #{task_id} removed.")

def clear_completed():
    tasks = load_tasks()
    new_tasks = [t for t in tasks if not t["done"]]
    if len(new_tasks) == len(tasks):
        print("No completed tasks to clear.")
        return
    for idx, t in enumerate(new_tasks, start=1):
        t["id"] = idx
    save_tasks(new_tasks)
    print("Cleared completed tasks.")

def main():
    parser = argparse.ArgumentParser(prog='todo', description='Simple Todo CLI')
    subparsers = parser.add_subparsers(dest='command')

    # add
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('desc', nargs='+', help='Task description')

    # list
    list_parser = subparsers.add_parser('list', help='List tasks')
    list_parser.add_argument('--all', action='store_true', help='Show completed tasks as well')

    # done
    done_parser = subparsers.add_parser('done', help='Mark a task as done')
    done_parser.add_argument('id', type=int, help='Task ID')

    # remove
    rm_parser = subparsers.add_parser('remove', help='Remove a task')
    rm_parser.add_argument('id', type=int, help='Task ID')

    # clear
    subparsers.add_parser('clear', help='Delete all completed tasks')

    args = parser.parse_args()
    if args.command == 'add':
        description = ' '.join(args.desc)
        add_task(description)
    elif args.command == 'list':
        list_tasks(show_all=args.all)
    elif args.command == 'done':
        mark_done(args.id)
    elif args.command == 'remove':
        remove_task(args.id)
    elif args.command == 'clear':
        clear_completed()
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == '__main__':
    main()
