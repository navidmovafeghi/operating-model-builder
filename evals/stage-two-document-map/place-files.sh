#!/usr/bin/env bash
# Puts the job in the current folder, as a repository with one commit.
set -eu
cp -R "$(dirname "$0")/files/." .

git init -q .
git config user.name "Owner"
git config user.email "owner@example.invalid"
git config commit.gpgsign false
git config core.autocrlf false
git add -A
GIT_AUTHOR_DATE="2026-11-16T18:00:00+00:00" GIT_COMMITTER_DATE="2026-11-16T18:00:00+00:00" git commit -q -m "Set up the skeleton, and write the operating model"
