package linkedlist

import (
	"reflect"
	"testing"
)

func TestSortList(t *testing.T) {
	tests := []struct {
		name string
		in   []int
		want []int
	}{
		{name: "nil", in: nil, want: nil},
		{name: "single", in: []int{1}, want: []int{1}},
		{name: "already_sorted", in: []int{1, 2, 3}, want: []int{1, 2, 3}},
		{name: "reverse_sorted", in: []int{3, 2, 1}, want: []int{1, 2, 3}},
		{name: "duplicates", in: []int{4, 2, 2, 3, 1}, want: []int{1, 2, 2, 3, 4}},
		{name: "negatives", in: []int{0, -1, 5, -3, 2}, want: []int{-3, -1, 0, 2, 5}},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			head := FromSlice(tt.in)
			got := ToSlice(SortList(head))
			if !reflect.DeepEqual(got, tt.want) {
				t.Fatalf("SortList(%v) = %v, want %v", tt.in, got, tt.want)
			}
		})
	}
}

