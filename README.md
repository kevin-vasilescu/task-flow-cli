# TaskFlow CLI

A minimalist command-line task manager designed for developers who prefer working in the terminal. TaskFlow helps you organize tasks, track deadlines, and monitor your productivity without leaving your workflow.

## Features

- **Priority Management**: Categorize tasks as high, medium, or low priority
- **Deadline Tracking**: Set and monitor task deadlines with automatic overdue detection
- **Tag System**: Organize tasks using custom tags for easy categorization
- **Search Functionality**: Quickly find tasks by title or tags
- **Productivity Analytics**: Track completion rates and identify overdue tasks
- **Persistent Storage**: All tasks are automatically saved to your home directory
- **Clean Interface**: Color-coded priority indicators and status symbols

## Installation

### Prerequisites

- Python 3.7 or higher

### Setup

1. Clone the repository:
```bash
git clone https://github.com/kevin-vasilescu/task-flow-cli.git
cd task-flow-cli
```

2. Make the script executable (Unix/Linux/macOS):
```bash
chmod +x task_manager.py
```

3. Optional: Create an alias for easier access:
```bash
echo "alias task='python3 $(pwd)/task_manager.py'" >> ~/.bashrc
source ~/.bashrc
```

## Usage

### Adding Tasks

Add a simple task:
```bash
python3 task_manager.py add "Finish project documentation"
```

Add a task with priority and deadline:
```bash
python3 task_manager.py add "Review pull requests" -p high -d 2026-01-20
```

Add a task with tags:
```bash
python3 task_manager.py add "Study data structures" -t university algorithms python
```

### Listing Tasks

View all tasks:
```bash
python3 task_manager.py list
```

Filter by status:
```bash
python3 task_manager.py list -s pending
python3 task_manager.py list -s completed
```

Filter by priority:
```bash
python3 task_manager.py list -p high
```

Sort tasks by deadline:
```bash
python3 task_manager.py list --sort deadline
```

### Managing Tasks

Complete a task:
```bash
python3 task_manager.py complete 1
```

Delete a task:
```bash
python3 task_manager.py delete 2
```

### Searching Tasks

Search by keyword:
```bash
python3 task_manager.py search "project"
```

Search by tag:
```bash
python3 task_manager.py search "university"
```

### Viewing Statistics

Get productivity insights:
```bash
python3 task_manager.py stats
```

This displays:
- Total number of tasks
- Completed vs pending tasks
- Overdue tasks count
- Overall completion rate

## Data Storage

Tasks are stored in `~/.taskflow/tasks.json` as JSON data. This file is automatically created on first run and updated after each operation.

## Task Format

Each task contains:
- **id**: Unique identifier
- **title**: Task description
- **priority**: low, medium, or high
- **status**: pending or completed
- **created**: Timestamp of task creation
- **deadline**: Optional deadline (YYYY-MM-DD)
- **tags**: List of custom tags
- **completed_at**: Timestamp when task was completed

## Examples

### Daily Workflow

```bash
# Morning: Add today's tasks
python3 task_manager.py add "Code review for PR #42" -p high -d 2026-01-13
python3 task_manager.py add "Update documentation" -p medium -t docs
python3 task_manager.py add "Team standup at 10 AM" -p high -t meeting

# Check what needs to be done
python3 task_manager.py list --sort deadline

# Complete tasks as you go
python3 task_manager.py complete 1
python3 task_manager.py complete 3

# Evening: Review your progress
python3 task_manager.py stats
```

### Project Organization

```bash
# Add project-specific tasks
python3 task_manager.py add "Implement user authentication" -t backend security -p high
python3 task_manager.py add "Design landing page mockup" -t frontend design -p medium
python3 task_manager.py add "Write unit tests" -t testing -p high

# View all backend tasks
python3 task_manager.py search "backend"

# View high priority items
python3 task_manager.py list -p high
```

## Contributing

Contributions are welcome! If you have suggestions for improvements or find bugs, please open an issue or submit a pull request.

## License

MIT License - see LICENSE file for details.

## Author

Kevin Vasilescu - [GitHub](https://github.com/kevin-vasilescu) | [LinkedIn](https://www.linkedin.com/in/kevin-vasilescu)

## Roadmap

Planned features for future releases:
- Task dependencies and subtasks
- Recurring tasks
- Export to CSV/JSON
- Integration with calendar applications
- Terminal UI mode with interactive navigation
