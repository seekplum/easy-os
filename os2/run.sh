#!/bin/env bash

ROOT="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

cd ${ROOT}

echo 编译成汇编
nasm -o boot.bin boot.s

echo 删除原镜像文件
rm -f a.img a.img.lock

# echo fd模式创建虚拟磁盘映像
# bximage -mode=create -fd=1.44M -q a.img

echo hd模式创建虚拟磁盘映像
bximage -q -mode=create -hd=10 -sectsize=512 -imgmode=flat a.img

echo 并填充第一扇区
dd if=boot.bin of=a.img bs=512 count=1 conv=notrunc

echo 启动后输入 「c」
bochs -f bochs.properties -q
