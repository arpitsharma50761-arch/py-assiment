def analyze_list(numbers):
    even_count = 0
    odd_sum = 0

    for num in numbers:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_sum += num

    return even_count, odd_sum

nums = [1, 2, 3, 4, 5, 6]
even_count, odd_sum = analyze_list(nums)

print("Even Count:", even_count)
print("Sum of Odd Numbers:", odd_sum)