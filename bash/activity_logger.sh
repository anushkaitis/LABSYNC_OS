#!/usr/bin/env bash
MESSAGE="${1:-LabSync activity}"
mkdir -p results/logs
printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$MESSAGE" >> results/logs/activity.log
