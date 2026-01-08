package main

import (
	"fmt"

	"learnGit/linkedlist"
)

func main() {
	head := linkedlist.FromSlice([]int{4, 2, 1, 3, 2})
	fmt.Println("before:", linkedlist.ToSlice(head))

	head = linkedlist.SortList(head)
	fmt.Println("after: ", linkedlist.ToSlice(head))
}

