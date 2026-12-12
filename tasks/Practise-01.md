### Phase 0: Bootstrap the Sandbox Environment

Run this setup block once to generate the local directory structure, a background process, sample logs, a release tarball, and temporary build artifacts:

```bash
mkdir -p /tmp/ops_lab/var/log/app /tmp/ops_lab/opt/releases /tmp/ops_lab/build_tmp

cat << 'EOF' > /tmp/ops_lab/var/log/app/service.log
2026-12-04 02:14:01 INFO  [auth] 192.168.10.14 Login succeeded for user=admin
2026-12-04 02:14:04 ERROR [auth] 45.33.22.11 Failed login: Invalid token
2026-12-04 02:14:05 ERROR [auth] 45.33.22.11 failed login: Invalid token
2026-12-04 02:14:09 WARN  [api]  10.0.5.88 Rate limit threshold reached
2026-12-04 02:14:12 ERROR [auth] 45.33.22.11 FAILED LOGIN: Account locked
2026-12-04 02:14:18 INFO  [api]  10.0.5.88 Health check passed
EOF

cat << 'EOF' > /tmp/ops_lab/build_tmp/app.conf
APP_MODE=production
DB_ENDPOINT=legacy-db.internal
CACHE_ENDPOINT=legacy-db.internal
EOF

printf '#!/bin/bash\necho "Starting application service..."\n' > /tmp/ops_lab/build_tmp/start.sh
touch /tmp/ops_lab/build_tmp/artifact1.tmp /tmp/ops_lab/build_tmp/artifact2.tmp
tar -czf /tmp/ops_lab/release-v1.2.tar.gz -C /tmp/ops_lab/build_tmp .
rm -rf /tmp/ops_lab/build_tmp

bash -c 'exec -a runaway_worker sleep 3600' &
```

### Phase 1: Directory Staging & Archive Extraction

1. Create the nested directory `/tmp/ops_lab/opt/releases/v1.2/backups` in a single command.
**Solution:**

```bash
mkdir -p /tmp/ops_lab/opt/releases/v1.2/backups
```

**What does it do?**
Creates a directory named `backups` inside `v1.2`. If the parent directories do not exist, they are automatically created.

**Why do we use it?**
Without the `-p` option, `mkdir` returns an error if the parent directories do not exist. Using `-p` allows us to create the entire directory structure in a single command.

**Command Breakdown:**
| Component | Description |
|---|---|
| `mkdir` | Creates a directory. |
| `-p` | Creates missing parent directories automatically and does not return an error if the target directory already exists. |
| Absolute path | Specifies exactly where the directory should be created. |

**Expected Result:**

Displays the directory's permissions, ownership and other details.

**Key Takeaways:**
- `mkdir directory_name` creates a directory.
- `mkdir -p path` creates a directory along with missing parent directories.
- `-p` is useful when creating nested directory structures.
      
2. Navigate into `/tmp/ops_lab/opt/releases/v1.2`, print your current working directory to confirm your location, and return to your previous directory without typing its path.
**Solution:**

```bash
cd /tmp/ops_lab/opt/releases/v1.2
pwd
cd -
```

**What does it do?**

These commands navigate into a directory, display the current location, and return to the previously visited working directory.

**Why do we use it?**

When working with Linux servers, we frequently move between directories. `pwd` helps confirm our current location, while `cd -` allows us to quickly switch back to the previous directory without remembering or typing its full path.

**Command Breakdown:**

| Command | Description |
|---|---|
| `cd /path` | Changes the current working directory to the specified path. |
| `pwd` | Prints the absolute path of the current working directory. |
| `cd -` | Switches back to the previous working directory. |

**Expected Result:**

After executing `pwd`, the output should be:

```text
/tmp/ops_lab/opt/releases/v1.2
```

After executing `cd -`, the terminal switches back to the directory from which we originally entered `v1.2`.

**Important Difference:**

| Command | Purpose |
|---|---|
| `cd ..` | Moves one directory level up. |
| `cd -` | Returns to the previous working directory. |
| `cd ~` | Moves to the current user's home directory. |

**Key Takeaways:**
- Use `cd` to navigate between directories.
- Use `pwd` to verify your current location.
- Use `cd -` to switch between the current and previous working directories.
- Use `cd ..` when you specifically want to move one level up.
    
3. Extract `/tmp/ops_lab/release-v1.2.tar.gz` directly into `/tmp/ops_lab/opt/releases/v1.2` without changing your current directory.
**Solution:**

```bash
tar -xzf /tmp/ops_lab/release-v1.2.tar.gz -C /tmp/ops_lab/opt/releases/v1.2
```

**What does it do?**
Extracts the contents of a gzip-compressed TAR archive into the specified destination directory.

**Why do we use it?**
Application releases are commonly distributed as compressed archives. Instead of manually copying individual files, we can extract the entire package into the deployment directory.

The `-C` option allows us to specify the extraction destination directly without navigating to that directory using `cd`.

**Command Breakdown:**

| Option | Description |
|---|---|
| `tar` | Utility used to create and extract archives. |
| `-x` | Extracts files from an archive. |
| `-z` | Handles gzip compression. |
| `-f` | Specifies the archive filename. |
| `-C` | Specifies the destination directory. |

**Important Differences:**
- `-c` – Creates an archive.
- `-x` – Extracts an archive.
- `-z` – Handles gzip compression.
- `-C` – Changes to the specified directory before performing the archive operation.

**Expected Result:**
The directory should contain:

```text
app.conf
start.sh
artifact1.tmp
artifact2.tmp
backups/
```

**Key Takeaways:**
- Use `tar` to manage archive files.
- Use `-x` to extract an archive.
- Use `-z` when working with gzip-compressed archives.
- Use `-C` to specify the extraction destination without manually navigating to it.
- The original archive remains unchanged after extraction.
  
4. Create a symbolic link at `/tmp/ops_lab/opt/releases/active` pointing to `/tmp/ops_lab/opt/releases/v1.2`.
**Solution:**

```bash
ln -s /tmp/ops_lab/opt/releases/v1.2 /tmp/ops_lab/opt/releases/active
```

**What does it do?**

Creates a symbolic link (soft link) named `active` that points to the `v1.2` release directory.

A symbolic link works like a shortcut, allowing us to access a directory through another path without duplicating its contents.

**Why do we use it?**

In production environments, applications frequently receive new releases. Instead of changing application paths every time a new version is deployed, we can use a symbolic link such as `active` to reference the currently deployed version.

When a new release is available, the symbolic link can be updated to point to the newer version. This makes release switching and rollback easier.

**Command Breakdown:**

| Component | Description |
|---|---|
| `ln` | Command used to create links. |
| `-s` | Creates a symbolic (soft) link. |
| First path | Target directory being referenced. |
| Second path | Name and location of the symbolic link. |

**Important Difference:**

- `ln` creates a hard link by default.
- `ln -s` creates a symbolic (soft) link.

**Verification:**

```bash
ls -l /tmp/ops_lab/opt/releases/
```

Expected output should show:

```text
active -> /tmp/ops_lab/opt/releases/v1.2
```

To display the exact target of the symbolic link:

```bash
readlink /tmp/ops_lab/opt/releases/active
```

**Key Takeaways:**

- A symbolic link acts like a shortcut to another file or directory.
- Use `ln -s` to create a symbolic link.
- Symbolic links help manage application versions without duplicating files.
- Updating the link allows us to switch between application releases.

## Related Concept: Inodes, Hard Links and Soft Links in Linux

### 1. What is an inode?

An **inode (index node)** is a data structure used by Linux filesystems to store information about a file or directory.

Think of it this way:

- **Filename:** The name we use to access a file, such as `original.txt`.
- **Inode:** Identifies the file within the filesystem and stores its metadata.
- **Data blocks:** Store the actual contents of the file.

An inode stores information such as:

- File permissions
- Owner and group
- File size
- Timestamps
- Number of hard links
- References to the data blocks containing the file's contents

**Important:** An inode does not normally store the filename. A directory maintains the relationship between a filename and its inode number.

### 2. How to find an inode number?

Create a file:

```bash
echo "Hello Linux" > original.txt
```

Display its inode number:

```bash
ls -i original.txt
```

Example output:

```text
123456 original.txt
```

Here, `123456` is the inode number. Your actual number will be different.

To view detailed file information:

```bash
stat original.txt
```

This displays information such as the inode number, permissions, owner, size, timestamps and link count.

### 3. What is a hard link?

A **hard link** is another filename that points to the same inode as an existing file.

In simple words, two different filenames can refer to the same underlying file data.

Create a hard link:

```bash
ln original.txt hardlink.txt
```

Syntax:

```bash
ln source_file link_name
```

- `ln` creates a link.
- `original.txt` is the existing file.
- `hardlink.txt` is the new filename.

Check the inode numbers:

```bash
ls -li
```

Example output:

```text
123456 -rw-r--r-- 2 user user 12 Dec 12 10:00 original.txt
123456 -rw-r--r-- 2 user user 12 Dec 12 10:00 hardlink.txt
```

Notice:

- Both files have the same inode number.
- Both refer to the same file data.
- The link count is `2`, meaning two hard links refer to that inode.

#### What happens if we delete the original file?

```bash
rm original.txt
```

Now run:

```bash
cat hardlink.txt
```

The content is still accessible!

**Why?**

Deleting `original.txt` removes only its directory entry. The inode and file data remain available through `hardlink.txt`.

The filesystem can reclaim the file's data blocks when the hard-link count reaches zero and no process still has the file open.

### 4. What is a soft link (symbolic link)?

A **soft link**, also called a **symbolic link (symlink)**, is a special file that stores the path to another file or directory.

Think of it as a shortcut pointing to the target's location.

Create a symbolic link:

```bash
ln -s original.txt symlink.txt
```

Syntax:

```bash
ln -s target_path link_name
```

- `ln` creates a link.
- `-s` tells Linux to create a symbolic link.
- `original.txt` is the target path.
- `symlink.txt` is the new symbolic link.

Check the links:

```bash
ls -li
```

Example output:

```text
123456 -rw-r--r-- 1 user user 12 Dec 12 10:00 original.txt
123789 lrwxrwxrwx 1 user user 12 Dec 12 10:01 symlink.txt -> original.txt
```

Notice:

- The symbolic link has a different inode number.
- It stores the target path rather than sharing the target's inode.
- `-> original.txt` indicates where the symbolic link points.

To see the stored target path:

```bash
readlink symlink.txt
```

#### What happens if we delete the original file?

```bash
rm original.txt
```

Now try:

```bash
cat symlink.txt
```

This will fail because the symbolic link points to a file that no longer exists.

This is called a **dangling symbolic link** or broken symlink.

The symbolic link itself still exists, but its target cannot be found.

### 5. Hard link vs Soft link

| Feature | Hard Link | Soft Link (Symlink) |
|---|---|---|
| Inode | Same as target | Has its own inode |
| Points to | Same underlying file | Target pathname |
| If target filename is deleted | Still works if another hard link exists | Becomes dangling |
| Directories | Generally not allowed | Allowed |
| Across filesystems | Not allowed | Allowed |
| File data duplicated? | No | No |
| Can point to a missing target? | No | Yes, it can exist as a dangling link |

### 6. Do links use extra storage?

Neither hard links nor symbolic links create another copy of the target's actual file contents.

However, both require a small amount of additional filesystem metadata.

| Operation | Storage usage |
|---|---|
| Hard link (`ln`) | No duplicate file data; small metadata overhead |
| Soft link (`ln -s`) | Stores the target path and requires a small amount of metadata |
| Copy (`cp`) | Creates another copy of the file data |

### 7. Practical demonstration

Try these commands in a separate practice directory:

```bash
mkdir -p ~/link-demo
cd ~/link-demo

# Create a sample file
echo "Hello Linux" > original.txt

# Create a hard link
ln original.txt hardlink.txt

# Create a soft link
ln -s original.txt symlink.txt

# Compare inode numbers and link information
ls -li

# Display file contents through both links
cat hardlink.txt
cat symlink.txt

# Delete the original filename
rm original.txt

# Hard link still works
cat hardlink.txt

# Soft link is now dangling
cat symlink.txt
```

**Expected observation:**

- `original.txt` and `hardlink.txt` initially have the same inode number.
- `symlink.txt` has a different inode number.
- After deleting `original.txt`, `hardlink.txt` still works.
- `symlink.txt` no longer resolves to its target.

### 8. Important Linux commands

| Command | Purpose |
|---|---|
| `ls -i filename` | Display inode number |
| `ls -li` | Display inode numbers with detailed file information |
| `stat filename` | Display detailed file and inode information |
| `ln source link` | Create a hard link |
| `ln -s target link` | Create a symbolic link |
| `readlink link` | Display the target path of a symbolic link |
| `rm filename` | Remove a directory entry or link |
| `cp source destination` | Create a copy of a file |

### 9. Key takeaways

- An inode identifies a file within a filesystem and stores its metadata.
- The filename is not stored inside the inode.
- Multiple hard links can point to the same inode.
- A symbolic link has its own inode and stores a target path.
- Deleting one hard link does not remove the underlying data if other links remain.
- Deleting a symbolic link's target can leave the link dangling.
- Neither hard links nor symbolic links duplicate the target's actual file contents.

**Interview takeaway:**

An inode is a filesystem data structure that stores file metadata and references to its data blocks. A hard link is another directory entry pointing to the same inode, whereas a symbolic link is a separate file containing the target's pathname.
      
5. List all files inside `/tmp/ops_lab/opt/releases/v1.2` (including hidden files, permissions, and ownership).
### Solution

```bash
ls -la /tmp/ops_lab/opt/releases/v1.2
```

### Command breakdown

- `ls` – Lists files and directories.
- `-l` – Displays detailed information in long format, including permissions, owner, group, size and modification time.
- `-a` – Displays all entries, including hidden files (names beginning with `.`).

The options can be combined. `-la` and `-al` are equivalent.

### Understanding the output

Example:

```text
-rwxr-xr-x 1 user user 120 Dec 12 10:00 start.sh
```

| Part | Meaning |
|---|---|
| `-` | Regular file |
| `rwxr-xr-x` | File permissions |
| `1` | Hard-link count |
| First `user` | Owner |
| Second `user` | Group |
| `120` | File size in bytes |
| `Dec 12 10:00` | Last modification time |
| `start.sh` | Filename |

### Understanding permissions

Example:

```text
-rwxr-xr--
```

The permission string can be divided into:

```text
- | rwx | r-x | r--
    User  Group Others
```

- `r` – Read permission
- `w` – Write permission
- `x` – Execute permission
- `-` – Permission not granted

The first character identifies the file type:

- `-` – Regular file
- `d` – Directory
- `l` – Symbolic link

### Useful related commands

```bash
# List all entries, including hidden files
ls -la

# Display detailed information
ls -l

# Display permissions and ownership of a specific file
stat start.sh
```

### Why is this useful in DevOps?

When managing Linux servers, checking file permissions and ownership helps identify problems such as:

- Scripts that cannot execute because they lack execute permission.
- Application files owned by the wrong user.
- Services that cannot access their configuration files.
- Sensitive files with overly broad permissions.

### Key takeaway

`ls -la` is useful when inspecting a directory because it displays detailed file information, including hidden entries, permissions and ownership.

### Phase 2: Process & Network Diagnostics

1. Identify all processes matching `runaway_worker` by printing both their PIDs and process names first, then forcefully terminate them with `SIGKILL`.
    
2. Inspect all listening TCP and UDP sockets along with their process details (`ss`), and check if any process is bound to port `22` (`lsof`).
    
3. Verify external network connectivity by sending exactly 4 ICMP ECHO packets to `1.1.1.1`.
    
4. Perform a short DNS lookup for `example.com` (`dig`), then fetch the HTTP response headers and verbose TLS handshake details from `[https://example.com](https://example.com)` (`curl`).
    
5. Download `[https://example.com/index.html](https://example.com/index.html)` into `/tmp/ops_lab/index.html` with download resume support enabled (`wget`).
    

### Phase 3: Log Analysis & Pipeline Construction

1. View the first 2 lines of `/tmp/ops_lab/var/log/app/service.log`, and run the command used to follow new lines appended to that log in real time.
    
2. Recursively search `/tmp/ops_lab/var/log/app` for all case-insensitive matches of `"failed login"`, displaying exact line numbers.
    
3. Construct a single pipeline on `/tmp/ops_lab/var/log/app/service.log` that:
    
    - Extracts **Column 5** (the IP address) using `awk`.
        
    - Sorts the extracted IPs and counts unique occurrences per IP (`sort` and `uniq`).
        
    - Redirects both `stdout` and `stderr` into `/tmp/ops_lab/ip_summary.txt`.
        
4. Count the total number of lines in `/tmp/ops_lab/ip_summary.txt` to confirm how many distinct IP addresses appear in the log.
    

### Phase 4: Configuration Remediation & Security Hardening

1. Use `sed` to replace every occurrence of `legacy-db.internal` with `prod-db.internal` in-place inside `/tmp/ops_lab/opt/releases/v1.2/app.conf`.
    
2. Recursively set the owner and group of `/tmp/ops_lab/opt/releases/v1.2` to your current user (`$USER:$USER`).
    
3. Set permissions on `/tmp/ops_lab/opt/releases/v1.2/start.sh` to `rwxr-xr-x` (`755`).
    
4. Set permissions on `/tmp/ops_lab/opt/releases/v1.2/app.conf` to `rw-r--r--` (`644`).
    
5. Use `find` to locate all `.tmp` files inside `/tmp/ops_lab/opt/releases/v1.2` and pipe them into `rm -rf` via `xargs -I {}`.
    

### Phase 5: Archival, Shortcuts & Cleanup

1. Archive and gzip-compress `/tmp/ops_lab/var/log/app` into `/tmp/ops_lab/opt/releases/v1.2/backups/app_logs.tar.gz`.
    
2. Verify the archive exists and inspect its size using `ls -la`, then remove the entire `/tmp/ops_lab` directory cleanly once finished.
    
3. **Terminal Control Check:** Write down the exact shell shortcut for each scenario:
    
    - Rerun the last command with `sudo` without retyping it.
        
    - Halt a foreground process (`SIGINT`) vs. suspend it (`SIGTSTP`).
        
    - Reverse-search your command history for a previously executed command.
        
    - Move the cursor immediately to the start of the current command line, and delete the word immediately before the cursor.
