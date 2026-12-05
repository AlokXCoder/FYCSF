# Practical No. 7: Implement Network File System (NFS)

## Aim

To mount and access a shared directory using NFS under Linux.

---

## Method 1: Single Machine (Server and Client on the same Ubuntu VM)

### Step 1: Install NFS packages

```bash
sudo apt update
sudo apt install nfs-kernel-server nfs-common -y
```

### Step 2: Create the shared directory

```bash
sudo mkdir -p /srv/nfs/share
sudo chmod 777 /srv/nfs/share
```

### Step 3: Create a test file

```bash
echo "Distributed file demo" | sudo tee /srv/nfs/share/test.txt
```

### Step 4: Export the directory

```bash
echo "/srv/nfs/share *(rw,sync,no_subtree_check)" | sudo tee -a /etc/exports
sudo exportfs -rav
sudo systemctl restart nfs-kernel-server
```

### Step 5: Mount the shared directory

```bash
sudo mkdir -p /mnt/nfs
sudo mount 127.0.0.1:/srv/nfs/share /mnt/nfs
```

### Step 6: Read the file through the mount

```bash
cat /mnt/nfs/test.txt
```

---

## Commands to Execute

| Machine | Command |
|---|---|
| Server | `sudo exportfs -rav` |
| Client | `sudo mount SERVER_IP:/srv/nfs/share /mnt/nfs` |
| Client | `cat /mnt/nfs/test.txt` |

## Output

```
Distributed file demo
```

---

## Conclusion

The NFS server exported a directory over the network, and the client mounted it and read `test.txt` as if it were a local file. This demonstrates transparent remote file access.