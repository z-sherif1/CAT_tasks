# Remove Duplicates Task
# nums = [1,2,2,3,4,4,5,6]  #-> [1, 2, 3, 4, 5,6]



# law l rakam mesh mawgod f l unique num n defoh

def remove_duplicate(nums):
    unique_nums = []
    for num in nums:
        if num not in unique_nums:
            unique_nums.append(num)
    return unique_nums


nums = [1, 2, 2, 3, 4, 4, 5, 6]
print(remove_duplicate(nums))
