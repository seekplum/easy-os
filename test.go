package main

// https://studygolang.com/topics/11653
/*
#cgo LDFLAGS: -L ./ -ltest
#include "test.h"
 */
import "C"
import "fmt"

func main() {
   fmt.Println(C.Add(C.int(1),C.int(2)))

}:
