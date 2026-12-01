# Summary

A program needs more than its own code. It depends on an interpreter or runtime, libraries, settings and files, all in the right versions. When any of them is missing or different on another computer, the program fails there, and "it works on my machine" is the result. A container solves this by packing the program and its dependencies into one image, so every machine starts the same files.

On Linux, a container is a normal process with its own view of the system. Namespaces decide what it sees: its own process list, network interfaces, file system and host name. Control groups (cgroups) decide how much memory, CPU time and processes it may use. The container engine creates both and starts the program with the files of the image as its root file system. When the main process ends, the container stops.

A virtual machine is a complete computer in software, with virtual hardware and its own kernel. A container shares the kernel of its host. So containers start in under a second and take megabytes, while virtual machines boot in seconds and take gigabytes. Virtual machines can run other operating systems and give a stronger wall between workloads. In practice the two work together: containers often run inside virtual machines.

Key facts to remember:

- An image is the package; a container is a running process started from it.
- Namespaces isolate a container; cgroups limit it.
- All containers on a host share the host's kernel; each virtual machine has its own.
- A Linux container needs a Linux kernel; Docker Desktop provides one in a small virtual machine.
