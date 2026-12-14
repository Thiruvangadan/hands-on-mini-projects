**Linux, Git, Python**

Build a small Python app that reads data through a symlink, version it with Git, and switch between two releases.

**What you get**
- `app/main.py`: reads `current/data.txt` and prints a summary
- `releases/v1/data.txt` and `releases/v2/data.txt`: two sample datasets
- `setup.sh`: creates the symlink for you

**Tasks**
1. Start the repo.
   ```
   git init
   git add .
   git commit -m "initial layout"
   ```
2. Read `app/main.py` and find where it opens `current/data.txt`.
3. Create the link to release v1.
   ```
   ln -s releases/v1 current
   ```
4. Confirm the link.
   ```
   ls -l current
   readlink current
   ```
5. Run the app.
   ```
   python app/main.py
   ```
6. Switch to release v2 and run again.
   ```
   ln -sfn releases/v2 current
   python app/main.py
   ```
7. Check Git state and commit your work.
   ```
   git status
   git add app releases
   git commit -m "read data from current release"
   ```
8. Make a hardlink to the current data and compare it with the soft link.
   ```
   ln current/data.txt data_hard.txt
   ls -li current/data.txt data_hard.txt
   ```
9. Set permissions on the app and inspect them.
   ```
   ls -l app/main.py
   chmod 750 app/main.py
   ls -l app/main.py
   ```
10. Show the history.
    ```
    git log --oneline
    ```

**Deliverables**
At least three commits, a working `current` symlink, and `notes.md` with short answers to these two questions:
1. What is the difference between a soft link and a hard link?
2. What does `ln -sfn` do?
