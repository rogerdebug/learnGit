package linkedlist

// ListNode is a node of a singly linked list.
type ListNode struct {
	Val  int
	Next *ListNode
}

// FromSlice builds a linked list from vals and returns its head.
func FromSlice(vals []int) *ListNode {
	dummy := &ListNode{}
	tail := dummy
	for _, v := range vals {
		tail.Next = &ListNode{Val: v}
		tail = tail.Next
	}
	return dummy.Next
}

// ToSlice converts a linked list to a slice.
func ToSlice(head *ListNode) []int {
	if head == nil {
		return nil
	}
	out := make([]int, 0)
	for cur := head; cur != nil; cur = cur.Next {
		out = append(out, cur.Val)
	}
	return out
}

// SortList sorts a singly linked list in ascending order.
//
// It uses merge sort which is well-suited for linked lists:
// - Time: O(n log n)
// - Extra space: O(log n) recursion stack
func SortList(head *ListNode) *ListNode {
	if head == nil || head.Next == nil {
		return head
	}

	left, right := splitMid(head)
	left = SortList(left)
	right = SortList(right)
	return mergeSorted(left, right)
}

// splitMid splits the list into two halves and returns (leftHead, rightHead).
// For even length, left is the first n/2 nodes, right is the rest.
func splitMid(head *ListNode) (*ListNode, *ListNode) {
	// slow will end at the node before the start of right half.
	slow := head
	fast := head.Next
	for fast != nil && fast.Next != nil {
		slow = slow.Next
		fast = fast.Next.Next
	}
	right := slow.Next
	slow.Next = nil
	return head, right
}

func mergeSorted(a, b *ListNode) *ListNode {
	dummy := &ListNode{}
	tail := dummy

	for a != nil && b != nil {
		// Use <= to keep the sort stable.
		if a.Val <= b.Val {
			tail.Next = a
			a = a.Next
		} else {
			tail.Next = b
			b = b.Next
		}
		tail = tail.Next
	}
	if a != nil {
		tail.Next = a
	} else {
		tail.Next = b
	}
	return dummy.Next
}

