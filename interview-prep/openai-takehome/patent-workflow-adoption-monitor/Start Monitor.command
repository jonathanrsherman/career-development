#!/bin/zsh
cd -- "${0:A:h}" || exit 1
export PYTHONDONTWRITEBYTECODE=1
printf 'Open http://127.0.0.1:4174 in your browser. Keep this window open.\n'
python3 server.py --port 4174
