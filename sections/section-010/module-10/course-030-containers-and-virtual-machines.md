# Containers And Virtual Machines

Containers and virtual machines both let one computer run many separate workloads. They are often named together, and beginners often mix them up. This part compares the two side by side, so you can choose the right one for a task.

## What a virtual machine is

A virtual machine (VM) is a complete computer made in software. A program called a hypervisor, such as QEMU, KVM, VMware or Hyper-V, gives each VM virtual hardware: processors, memory, a disk and a network card. Each VM then boots its own operating system, with its own kernel, just like a real computer.

The labs of this course run in VMs. Each lab is a QEMU virtual machine with Ubuntu Linux, and Docker runs inside it. So you will use both ideas at once: containers inside a VM.

## The two side by side

The main difference is the kernel. Every VM has its own kernel. All containers on one host share the host's kernel.

![Diagram: on the left, a hypervisor runs two virtual machines, each with its own kernel and operating system; on the right, one host kernel runs two containers that hold only their app and libraries](images/container-vs-vm.svg)

The drawing shows the layers. On the left, the hypervisor runs two VMs, and each one carries a full operating system with its own kernel. On the right, one host kernel runs two containers, and each one carries only its application and the libraries it needs.

That one difference leads to the others:

| | Container | Virtual machine |
| --- | --- | --- |
| Kernel | Shares the host kernel | Has its own kernel |
| Start time | Under a second (starts a process) | Tens of seconds (boots an operating system) |
| Size on disk | Megabytes (app and libraries) | Gigabytes (full operating system) |
| Isolation | Namespaces and cgroups in one kernel | Separate virtual hardware |
| Other operating systems | Only programs for the host kernel (Linux containers need Linux) | Any operating system the hardware supports |

## Choosing one

Neither one is better in every case. Containers win when you want to start an application fast, run many copies of it, and ship it the same way to every machine. That covers most web applications, background workers and command-line tools.

A VM wins when you need a different kernel or operating system, for example Windows on a Linux server, or a test of a new Linux kernel. A VM also gives a stronger wall between workloads, because they do not share a kernel. A cloud provider that rents machines to strangers uses VMs for that reason.

In practice, the two work together. Most containers in the cloud run inside VMs. The VM separates customers, and the containers inside it run the applications. Docker Desktop on a laptop does the same in small: a Linux VM in the background runs your containers.

You now know how a container differs from a VM and when to use each one. The ideas of this module, isolated processes, images and a shared kernel, are the base for everything Docker does.

## Common pitfalls

> [!WARNING]
> - "Containers are lighter VMs" is a common but wrong summary. A container has no virtual hardware and no kernel of its own.
> - A Linux container cannot run on a Windows or macOS kernel directly. Docker Desktop runs a Linux VM to make it work.
> - A container is not automatically safer than a VM. The shared kernel makes its wall thinner, so do not run untrusted code in a container and call it fully isolated.
