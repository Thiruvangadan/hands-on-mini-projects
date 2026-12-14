#!/usr/bin/env bash
set -e

if [ -e current ] || [ -L current ]; then
  echo "current already exists"
  exit 0
fi

ln -s releases/v1 current
echo "created current -> releases/v1"
