"""Finds how many searches pay back the work of sorting."""

searches = 0
unsorted = 0
in_order = 10000
while unsorted <= in_order:
    searches = searches + 1
    unsorted = unsorted + 500
    in_order = in_order + 10
print("after", searches, "searches:", unsorted, "looks against", in_order)
