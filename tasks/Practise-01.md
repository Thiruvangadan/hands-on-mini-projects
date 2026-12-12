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
    
2. Navigate into `/tmp/ops_lab/opt/releases/v1.2`, print your current working directory to confirm your location, and return to your previous directory without typing its path.
    
3. Extract `/tmp/ops_lab/release-v1.2.tar.gz` directly into `/tmp/ops_lab/opt/releases/v1.2` without changing your current directory.
    
4. Create a symbolic link at `/tmp/ops_lab/opt/releases/active` pointing to `/tmp/ops_lab/opt/releases/v1.2`.
    
5. List all files inside `/tmp/ops_lab/opt/releases/v1.2` (including hidden files, permissions, and ownership).
    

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
