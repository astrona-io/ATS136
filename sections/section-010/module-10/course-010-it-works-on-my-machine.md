# It Works On My Machine

Every developer has heard the sentence "but it works on my machine". A program runs fine on the computer where it was written, and then fails on a test server or on a colleague's laptop. This part explains why that happens. Once you see the cause, the idea of a container follows almost by itself.

## A program needs more than its own code

A program is never alone. A small web application written in Python needs the Python interpreter, in a version the code was written for. It needs libraries, such as a web framework, again in the right versions. It may need system libraries from the operating system, environment variables with settings, and files in fixed folders.

All of these things together are the program's dependencies. On your own computer they are all there, because you installed them while you wrote the code. You may not even remember installing some of them.

Now copy only the code to another computer. That computer may have Python 3.10 instead of 3.14, an older version of the framework, or no framework at all. A setting may point to `/home/anna/data`, which does not exist there. The program fails, and the error message rarely says "you are on a different machine".

## The usual fixes do not scale

The classic answer is a long installation guide: "install Python 3.14, then these ten libraries in these versions, then set these variables". People follow it by hand, make small mistakes, and each machine ends up a little different. When two applications on the same server need two different versions of one library, the guide cannot help at all.

Another answer is to give every application its own full machine. This works, but a whole machine for one small program wastes memory, disk space and time.

## Ship the program together with what it needs

A container takes a different route. You put the program and all its dependencies into one package, called an image. The image holds the files the program needs: the interpreter, the libraries, the settings and the program itself. On any machine that can run containers, you start the program from that image, and it sees exactly the same files every time.

The machine that runs the container no longer needs Python or the framework installed. It only needs a container engine, the software that starts containers from images. Docker Engine is one such engine.

![Diagram: without containers the app depends on what each host has installed; with containers the app and its dependencies travel together in an image](images/works-on-my-machine.svg)

The drawing shows the same application on two hosts. Without containers, the result depends on what each host has. With containers, both hosts start the same image, so both see the same files.

You now know why the same code can fail on another computer: its dependencies are missing or different there. A container solves this by packing the dependencies with the program. The question still open is what a container is on the machine that runs it.

## Common pitfalls

> [!WARNING]
> - A container does not make bad code work. It makes the environment the same, so a bug shows up on every machine, not only on some.
> - The image must hold every dependency. A program that reads a file from the host, outside the image, can still fail on another machine.
> - "Same files" is not "same hardware". A container built for one processor type (for example `amd64`) does not run on another (`arm64`) unless the image is built for both.
