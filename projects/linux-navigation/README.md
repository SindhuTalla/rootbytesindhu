# 🐧 Linux System Navigation & Core Utilities Study

A structured technical study and practical analysis of core Linux command-line utilities. This project explores how system navigation tools interact with the Linux Virtual File System (VFS), system calls, inode metadata, and environment variables.

## Table of Contents
- [Overview](#-overview)
- [Core Utilities Overview](#-core-utilities-overview)
- [System Navigation Mechanics](#-system-navigation-mechanics)
  1. [Absolute vs. Relative Path Resolution](#1-absolute-vs-relative-path-resolution)
  2. [Symbolic Links vs. Hard Links](#2-symbolic-links-vs-hard-links)
  3. [Shell Environment Variables](#3-shell-environment-variables)
- [Practical Hands-On Exercise](#-practical-hands-on-exercise)

---

## 🔍 Overview

Navigating the Linux operating system efficiently requires an understanding of the underlying kernel and filesystem mechanics. This repository breaks down how common navigational commands interface with:

- The **Virtual File System (VFS)** hierarchy.
- System calls such as `chdir()`, `getdents()` / `getdents64()`, `lstat()`, and `getcwd()`.
- File metadata, directory structures, and **inodes**.
- Shell process state and environment variables.

---

## 🛠️ Core Utilities Overview

| Utility | Primary Function | Core System Mechanism | Key Flags |
| :--- | :--- | :--- | :--- |
| `pwd` | Print Working Directory | Reads shell logical state (`$PWD`) or resolves the current directory path to the VFS root (`/`) via `getcwd()` and inode matching. | `-P` (Physical path), `-L` (Logical path) |
| `cd` | Change Directory | Shell built-in that invokes the `chdir()` system call to update the current process working directory context. | `-` (Switch to `$OLDPWD`), `~` (Expand to `$HOME`) |
| `ls` | List Directory Contents | Reads directory entries (filename-to-inode mappings) via `getdents()` and queries metadata with `stat()` / `lstat()`. | `-a` (Show hidden), `-l` (Long format), `-h` (Human-readable sizes) |
| `tree` | Recursive Directory Visualizer | Recursively traverses directory trees (`opendir()` / `readdir()` / `lstat()`) to render a hierarchical tree view. | `-L <depth>` (Limit recursion depth), `-d` (Directories only) |
| `realpath` | Path Canonicalization | Resolves `.`, `..`, and symbolic links (`readlink()`) to produce a canonicalized path. | `-f` (Canonicalize all components, including non-existent trailing ones) |

---

## 🔬 System Navigation Mechanics

### 1. Absolute vs. Relative Path Resolution
- **Absolute Paths:** Evaluated top-down starting strictly from the VFS root directory (`/`). Resolution does not depend on your current working directory.
- **Relative Paths:** Evaluated relative to the current working directory (`.`). Resolution relies on special directory entries:
  - `.` refers to the current directory itself.
  - `..` refers to the parent directory in the filesystem tree (at `/`, `..` points back to `/`).

### 2. Symbolic Links vs. Hard Links
- **Hard Links:** Additional directory entries pointing directly to the same **inode** number as an existing file. They share the same underlying data blocks, permissions, and ownership. Hard links cannot span across different filesystems/mounts and generally cannot target directories (to prevent directory loops).
- **Symbolic (Soft) Links:** Separate files with their own inode that store a text string path pointing to a target file or directory. They can cross filesystem boundaries and link to directories, but become broken ("dangling") symlinks if the target is moved or deleted.

### 3. Shell Environment Variables
The shell tracks session and execution context using key environment variables:
- `$PWD`: Stores the logical current working directory path.
- `$OLDPWD`: Stores the previous working directory path (used by `cd -`).
- `$HOME`: Defines the path to the current user's home directory.
- `$PATH`: Colon-separated list of directories searched sequentially when resolving executable commands.

---

## 🧪 Practical Hands-On Exercise

Use a test directory in your lab environment to observe path resolution, links, and environment variables in action:

```bash
mkdir -p ~/linux-nav-lab/dir_a/dir_b
cd ~/linux-nav-lab/dir_a/dir_b
pwd -L
pwd -P

echo "inode test content" > sample.txt
ln sample.txt hard_sample.txt
ln -s sample.txt soft_sample.txt
ls -li

cd -
echo "PWD=$PWD \vert{} OLDPWD=$OLDPWD"
