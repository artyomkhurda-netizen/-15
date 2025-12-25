def find_max_index(arr):
    if not arr:
        return -1
    max_val = arr[0]
    max_idx = 0
    for i in range(1, len(arr)):
        if arr[i] > max_val:
            max_val = arr[i]
            max_idx = i
    return max_idx

def main():
    # Вхідний масив (можна змінити числа тут)
    arr = [12, 5, 0, 3, 4, 2, 0, 8, 25, 1]
    print(f"Початковий масив: {arr}")

    # 1. Номер максимального елемента (функція)
    max_idx = find_max_index(arr)
    print(f"Номер максимального елемента: {max_idx}")

    # 2. Добуток між першим і другим нулями
    zero_indices = [i for i, x in enumerate(arr) if x == 0]
    
    if len(zero_indices) >= 2:
        start = zero_indices[0]
        end = zero_indices[1]
        product = 1
        
        # Елементи між нулями
        sub_array = arr[start + 1 : end]
        
        if not sub_array:
            print("Між нулями немає елементів.")
        else:
            for x in sub_array:
                product *= x
            print(f"Добуток елементів між першим і другим нулем: {product}")
    else:
        print("У масиві менше двох нулів.")

    # 3. Перетворення масиву
    # Спочатку елементи з непарних позицій (індекси 1, 3...), потім з парних (0, 2...)
    odd_positions = arr[1::2]
    even_positions = arr[0::2]
    
    transformed_arr = odd_positions + even_positions
    print(f"Перетворений масив: {transformed_arr}")

if __name__ == "__main__":
    main()
