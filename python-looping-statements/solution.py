def countdown_with_skip(start: int) -> list:
    result = []
    i = start

    while i >= 1:
        if i == 3:
            i -= 1
            continue

        result.append(i)
        i -= 1

    return result
        


def find_first_negative(numbers: list) -> int | None:
    i = 0

    while i < len(numbers):
        if numbers[i] < 0:
            result = numbers[i]
            break

        i += 1

    else:
        return None

    return result
            
        
        


def sum_with_index(numbers: list) -> dict:
    """
    Using a for loop with enumerate(), build and return a
    dictionary mapping each index to the running sum of all
    numbers up to and including that index.

    Example: sum_with_index([10, 20, 30])
    -> {0: 10, 1: 30, 2: 60}
    """
    result = {}
    running_sum = 0

    for i, num in enumerate(numbers):
        running_sum += num
        result[i] = running_sum

    return result


def manual_iteration_trace(items: list) -> list:
    result = []
    iterator = iter(items)

    while True:
        try:
            element = next(iterator)
            result.append(element)

        except StopIteration:
            break

    return result
