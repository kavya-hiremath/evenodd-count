# even_odd_counter.py

def count_even_odd(numbers):
    even_count = 0
    odd_count = 0
    
    for num in numbers:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
            
    return even_count, odd_count

if __name__ == "__main__":
    # Example list of numbers
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    even_count, odd_count = count_even_odd(numbers)
    
    print(f"Count of even numbers: {even_count}")
    print(f"Count of odd numbers: {odd_count}")
