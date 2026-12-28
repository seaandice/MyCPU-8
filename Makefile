PYTHON ?= python3
CC := /usr/bin/clang
CXX := /usr/bin/clang++
FLAGS := -Wall -Wextra -Wpedantic -g -O0

.PHONY: all test run c cpp
all: test

test:
	$(PYTHON) -m unittest discover -v

run:
	$(PYTHON) main.py

# 兼容 cpu 目录下的 C 和 C++ 单文件练习。

c: build/gates.c.out
	./$<
cpp: build/cpu.cpp.out
	./$<

build/%.c.out: cpu/%.c Makefile | build
	$(CC) -std=c17 $(FLAGS) "$<" -o "$@"

build/%.cpp.out: cpu/%.cpp Makefile | build
	$(CXX) -std=c++20 $(FLAGS) "$<" -o "$@"

build:
	mkdir -p build
