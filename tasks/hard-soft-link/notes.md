**1. What is the difference between a soft link and a hard link?**
- Soft link is a separate file containing a path to the target; hard link is another directory entry pointing to the same inode.
- Soft links can cross filesystems; hard links cannot.
- Soft links can point to directories; hard links cannot (prevents cycles).
- If the target is deleted, a soft link breaks; a hard link still works (data persists until all links are removed).
- Created with ln -s (soft) vs ln with no flag (hard).

**2. What does `ln -sfn` do?**
- Creates a symlink (-s), force-removing any existing destination (-f), and treats the destination as a plain file even if it's a symlink to a directory (-n) — so it replaces the link itself rather than creating a new link inside the target directory.
