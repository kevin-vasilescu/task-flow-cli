#!/usr/bin/env python3
"""
TaskFlow CLI - A productivity-focused task management system
Author: Kevin Vasilescu
Version: 1.0.0
"""

import json
import os
from datetime import datetime, timedelta
from pathlib import Path
import argparse


class TaskManager:
    def __init__(self):
        self.data_dir = Path.home() / '.taskflow'
        self.data_file = self.data_dir / 'tasks.json'
        self._ensure_data_directory()
        self.tasks = self._load_tasks()

    def _ensure_data_directory(self):
        """Create data directory if it doesn't exist."""
        self.data_dir.mkdir(exist_ok=True)

    def _load_tasks(self):
        """Load tasks from storage."""
        if self.data_file.exists():
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return []

    def _save_tasks(self):
        """Persist tasks to storage."""
        with open(self.data_file, 'w') as f:
            json.dump(self.tasks, f, indent=2)

    def add_task(self, title, priority='medium', deadline=None, tags=None):
        """Add a new task to the system."""
        task = {
            'id': self._generate_id(),
            'title': title,
            'priority': priority,
            'status': 'pending',
            'created': datetime.now().isoformat(),
            'deadline': deadline,
            'tags': tags or [],
            'completed_at': None
        }
        self.tasks.append(task)
        self._save_tasks()
        return task['id']

    def _generate_id(self):
        """Generate unique task ID."""
        if not self.tasks:
            return 1
        return max(task['id'] for task in self.tasks) + 1

    def list_tasks(self, status=None, priority=None, sort_by='created'):
        """List tasks with optional filtering."""
        filtered = self.tasks
        
        if status:
            filtered = [t for t in filtered if t['status'] == status]
        if priority:
            filtered = [t for t in filtered if t['priority'] == priority]
        
        # Sort tasks
        reverse = sort_by != 'deadline'
        if sort_by == 'deadline':
            filtered = sorted(filtered, 
                            key=lambda x: x['deadline'] or '9999-12-31')
        elif sort_by == 'priority':
            priority_order = {'high': 0, 'medium': 1, 'low': 2}
            filtered = sorted(filtered, 
                            key=lambda x: priority_order.get(x['priority'], 3))
        else:
            filtered = sorted(filtered, 
                            key=lambda x: x[sort_by], 
                            reverse=reverse)
        
        return filtered

    def complete_task(self, task_id):
        """Mark a task as completed."""
        for task in self.tasks:
            if task['id'] == task_id:
                task['status'] = 'completed'
                task['completed_at'] = datetime.now().isoformat()
                self._save_tasks()
                return True
        return False

    def delete_task(self, task_id):
        """Remove a task from the system."""
        original_count = len(self.tasks)
        self.tasks = [t for t in self.tasks if t['id'] != task_id]
        if len(self.tasks) < original_count:
            self._save_tasks()
            return True
        return False

    def get_statistics(self):
        """Calculate productivity statistics."""
        total = len(self.tasks)
        completed = len([t for t in self.tasks if t['status'] == 'completed'])
        pending = len([t for t in self.tasks if t['status'] == 'pending'])
        
        # Calculate overdue tasks
        now = datetime.now().date()
        overdue = 0
        for task in self.tasks:
            if task['deadline'] and task['status'] == 'pending':
                deadline = datetime.fromisoformat(task['deadline']).date()
                if deadline < now:
                    overdue += 1
        
        completion_rate = (completed / total * 100) if total > 0 else 0
        
        return {
            'total': total,
            'completed': completed,
            'pending': pending,
            'overdue': overdue,
            'completion_rate': completion_rate
        }

    def search_tasks(self, query):
        """Search tasks by title or tags."""
        query_lower = query.lower()
        results = []
        for task in self.tasks:
            if query_lower in task['title'].lower():
                results.append(task)
            elif any(query_lower in tag.lower() for tag in task['tags']):
                results.append(task)
        return results


def format_task_display(task):
    """Format task for console output."""
    priority_symbols = {'high': '🔴', 'medium': '🟡', 'low': '🟢'}
    status_symbols = {'pending': '◯', 'completed': '✓'}
    
    symbol = priority_symbols.get(task['priority'], '⚪')
    status = status_symbols.get(task['status'], '?')
    
    deadline_str = ''
    if task['deadline']:
        deadline = datetime.fromisoformat(task['deadline'])
        days_until = (deadline.date() - datetime.now().date()).days
        if days_until < 0:
            deadline_str = f" [OVERDUE by {abs(days_until)}d]"
        elif days_until == 0:
            deadline_str = " [DUE TODAY]"
        else:
            deadline_str = f" [Due in {days_until}d]"
    
    tags_str = f" #{' #'.join(task['tags'])}" if task['tags'] else ''
    
    return f"{status} [{task['id']}] {symbol} {task['title']}{deadline_str}{tags_str}"


def main():
    parser = argparse.ArgumentParser(
        description='TaskFlow - Minimalist task management CLI',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Add task command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('title', help='Task title')
    add_parser.add_argument('-p', '--priority', 
                           choices=['low', 'medium', 'high'], 
                           default='medium',
                           help='Task priority')
    add_parser.add_argument('-d', '--deadline', 
                           help='Deadline (YYYY-MM-DD format)')
    add_parser.add_argument('-t', '--tags', 
                           nargs='*', 
                           help='Task tags')
    
    # List tasks command
    list_parser = subparsers.add_parser('list', help='List tasks')
    list_parser.add_argument('-s', '--status', 
                            choices=['pending', 'completed'],
                            help='Filter by status')
    list_parser.add_argument('-p', '--priority',
                            choices=['low', 'medium', 'high'],
                            help='Filter by priority')
    list_parser.add_argument('--sort',
                            choices=['created', 'deadline', 'priority'],
                            default='created',
                            help='Sort tasks by field')
    
    # Complete task command
    complete_parser = subparsers.add_parser('complete', help='Mark task as completed')
    complete_parser.add_argument('task_id', type=int, help='Task ID')
    
    # Delete task command
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('task_id', type=int, help='Task ID')
    
    # Statistics command
    subparsers.add_parser('stats', help='Show productivity statistics')
    
    # Search command
    search_parser = subparsers.add_parser('search', help='Search tasks')
    search_parser.add_argument('query', help='Search query')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    tm = TaskManager()
    
    if args.command == 'add':
        task_id = tm.add_task(
            args.title, 
            priority=args.priority,
            deadline=args.deadline,
            tags=args.tags
        )
        print(f"✓ Task added successfully (ID: {task_id})")
    
    elif args.command == 'list':
        tasks = tm.list_tasks(
            status=args.status,
            priority=args.priority,
            sort_by=args.sort
        )
        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                print(format_task_display(task))
    
    elif args.command == 'complete':
        if tm.complete_task(args.task_id):
            print(f"✓ Task {args.task_id} marked as completed")
        else:
            print(f"✗ Task {args.task_id} not found")
    
    elif args.command == 'delete':
        if tm.delete_task(args.task_id):
            print(f"✓ Task {args.task_id} deleted")
        else:
            print(f"✗ Task {args.task_id} not found")
    
    elif args.command == 'stats':
        stats = tm.get_statistics()
        print("\n📊 Productivity Statistics")
        print("=" * 40)
        print(f"Total tasks: {stats['total']}")
        print(f"Completed: {stats['completed']}")
        print(f"Pending: {stats['pending']}")
        print(f"Overdue: {stats['overdue']}")
        print(f"Completion rate: {stats['completion_rate']:.1f}%")
        print("=" * 40)
    
    elif args.command == 'search':
        results = tm.search_tasks(args.query)
        if not results:
            print(f"No tasks matching '{args.query}' found.")
        else:
            print(f"Found {len(results)} task(s):")
            for task in results:
                print(format_task_display(task))


if __name__ == '__main__':
    main()
