def to_digits(number, base):
    if number == 0:
        return [0]
    digits = []
    while number > 0:
        digits.append(number % base)
        number //= base
    return digits[::-1]


def from_digits(digits, base):
    number = 0
    for digit in digits:
        number = number * base + digit
    return number


# ---------- Algorithm 1: addition ----------
def add(first, second, base):
    digit_count = len(first)
    result = [0] * (digit_count + 1)            
    carry = 0
    for j in range(digit_count - 1, -1, -1):    
        total = first[j] + second[j] + carry
        result[j + 1] = total % base
        carry = total // base
    result[0] = carry
    return result


# ---------- Algorithm 2: subtraction (first > second) ----------
def subtract(first, second, base):
    digit_count = len(first)
    result = [0] * digit_count
    borrow = 0                                   
    for j in range(digit_count - 1, -1, -1):
        value = first[j] - second[j] + borrow
        result[j] = value % base
        borrow = value // base                   
    return result


# ---------- Algorithm 3: column multiplication ----------
def multiply_column(first, second, base):
    first_len = len(first)
    second_len = len(second)
    result = [0] * (first_len + second_len)
    for j in range(second_len - 1, -1, -1):     
        if second[j] == 0:
            result[j] = 0
            continue
        carry = 0
        for i in range(first_len - 1, -1, -1):    
            total = first[i] * second[j] + result[i + j + 1] + carry
            result[i + j + 1] = total % base
            carry = total // base
        result[j] = carry
    return result


# ---------- Algorithm 4: fast column multiplication ----------
def multiply_fast(first, second, base):
    first_len = len(first)
    second_len = len(second)
    result = [0] * (first_len + second_len)
    running_sum = 0
    for s in range(first_len + second_len):    
        for i in range(s + 1):
            first_index = first_len - i - 1
            second_index = second_len - s + i - 1
            if 0 <= first_index < first_len and 0 <= second_index < second_len:
                running_sum += first[first_index] * second[second_index]
        result[first_len + second_len - s - 1] = running_sum % base
        running_sum //= base
    return result


# ---------- Algorithm 5: division ----------
def digit_at(number, position, base):
    return (number // base ** position) % base


def divide(dividend, divisor, base):
    n = len(dividend) - 1
    t = len(divisor) - 1
    remainder = from_digits(dividend, base)      
    divisor_value = from_digits(divisor, base)  
    quotient = [0] * (n - t + 1)                 

    shifted_divisor = divisor_value * base ** (n - t)
    while remainder >= shifted_divisor:
        quotient[n - t] += 1
        remainder -= shifted_divisor

    top_divisor_digit = digit_at(divisor_value, t, base)
    next_divisor_digit = digit_at(divisor_value, t - 1, base)
    for i in range(n, t, -1):
        digit_i = digit_at(remainder, i, base)
        digit_i1 = digit_at(remainder, i - 1, base)
        digit_i2 = digit_at(remainder, i - 2, base)

        if digit_i >= top_divisor_digit:
            guess = base - 1
        else:
            guess = (digit_i * base + digit_i1) // top_divisor_digit

        while guess * (top_divisor_digit * base + next_divisor_digit) > \
                digit_i * base ** 2 + digit_i1 * base + digit_i2:
            guess -= 1

        remainder -= guess * base ** (i - t - 1) * divisor_value

        if remainder < 0:
            remainder += divisor_value * base ** (i - t - 1)
            guess -= 1

        quotient[i - t - 1] = guess

    return quotient[::-1], to_digits(remainder, base)   

base = 10
u = [9, 8, 7, 6]          # 9876
v = [1, 2, 3, 4]          # 1234
print("add      ", add(u, v, base))
print("subtract ", subtract(u, v, base))
print("multiply ", multiply_column(u, v, base))
print("fast mult", multiply_fast(u, v, base))
print("divide   ", divide([9, 8, 7, 6, 5], [1, 2, 3], base))