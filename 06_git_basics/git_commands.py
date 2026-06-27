# ============================================================
# Assignment 6: Git & Open Source Development
# AI Engineer Foundation Program - Week 1
# ============================================================
# This file documents Git commands used in this project.
# Run these commands in your terminal/command prompt.
# ============================================================

git_commands = """
============================================================
  GIT COMMANDS USED IN THIS PROJECT
============================================================

1. INITIAL SETUP
   git config --global user.name  "Your Name"
   git config --global user.email "your@email.com"

2. CREATE A NEW REPOSITORY
   git init                          # initialise local repo
   git remote add origin <repo-url>  # link to GitHub remote

3. CLONE AN EXISTING REPO
   git clone https://github.com/username/week1-ai-foundations.git

4. CHECK STATUS
   git status                        # see changed files
   git log --oneline                 # see commit history

5. STAGING & COMMITTING
   git add .                         # stage all changes
   git add <filename>                # stage a specific file
   git commit -m "Add numpy assignment"   # commit with message

6. PUSH TO GITHUB
   git push origin main              # push to main branch
   git push -u origin main           # first push (sets upstream)

7. BRANCHING
   git branch feature/pandas         # create a new branch
   git checkout feature/pandas       # switch to branch
   git checkout -b feature/sql       # create + switch in one step
   git merge feature/pandas          # merge branch into main

8. PULL LATEST CHANGES
   git pull origin main

9. .GITIGNORE  (already added at root)
   __pycache__/
   *.pyc
   outputs/*.json   # don't commit large API dumps

============================================================
  COMMIT HISTORY FOR THIS PROJECT
============================================================
  Commit 1: Initial project structure and README
  Commit 2: Add Python OOP assignment
  Commit 3: Add NumPy scientific computing assignment
  Commit 4: Add Pandas data analysis assignment
  Commit 5: Add API data collection assignment
  Commit 6: Add SQL assignment and queries
  Commit 7: Add mini project - Student Performance Analyzer
  Commit 8: Add project report and final outputs
"""

print(git_commands)
