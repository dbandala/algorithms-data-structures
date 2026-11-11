# Problem Interview - S

# a = "a$#ok"
# output = "k$#oa"

def reverse(input_str: str) -> str:
    result = list(input_str)
    left, right = 0, len(input_str) - 1

    while left < right:
        char_l = input_str[left]
        char_r = input_str[right]
        if not char_l.isalnum():
            left += 1
        elif not char_r.isalnum():
            right -= 1
        else:
            result[left], result[right] = result[right], result[left]
            left += 1
            right -= 1
        
    return "".join(result)


# Test cases
print(reverse("a$#ok"))