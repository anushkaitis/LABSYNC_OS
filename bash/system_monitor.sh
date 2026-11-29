#!/usr/bin/env bash
echo '=== LabSync System Snapshot ==='
echo "Date: $(date)"
echo "Host: $(hostname)"
echo "OS: $(uname -s)"
df -h .
