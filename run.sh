#!/bin/bash

SESSION="automl"
PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"

tmux kill-session -t $SESSION 2>/dev/null

tmux new-session -d -s $SESSION -n "backend"
tmux send-keys -t $SESSION:backend "cd $PROJECT_DIR/backend && source venv/bin/activate && uvicorn main:app --reload --port 8000" Enter

tmux new-window -t $SESSION -n "frontend"
tmux send-keys -t $SESSION:frontend "cd $PROJECT_DIR/frontend && npm run dev" Enter

tmux select-window -t $SESSION:backend
tmux attach-session -t $SESSION
