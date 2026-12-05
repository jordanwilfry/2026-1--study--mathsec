from math import gcd

def find_order(base, prime):
    order = 1
    power = base % prime
    while power != 1:
        power = power * base % prime
        order += 1
    return order

def pollard_dlog(prime, base, target, order=None,
                 start_base_exp=2, start_target_exp=2, show=False):
    if order is None:
        order = find_order(base, prime)

    def next_value(value, base_exp, target_exp):
        if value < prime // 2:                      
            return value * base % prime, (base_exp + 1) % order, target_exp
        else:                                       
            return value * target % prime, base_exp, (target_exp + 1) % order

    
    slow_value = (pow(base, start_base_exp, prime)
                  * pow(target, start_target_exp, prime) % prime)
    slow_base_exp = start_base_exp % order          
    slow_target_exp = start_target_exp % order

    fast_value = slow_value                         
    fast_base_exp = slow_base_exp
    fast_target_exp = slow_target_exp

    step_number = 0
    if show:
        print(step_number, slow_value, f"{slow_base_exp}+{slow_target_exp}x",
              fast_value, f"{fast_base_exp}+{fast_target_exp}x")

    
    while True:
        step_number += 1
        slow_value, slow_base_exp, slow_target_exp = next_value(
            slow_value, slow_base_exp, slow_target_exp)
        fast_value, fast_base_exp, fast_target_exp = next_value(
            fast_value, fast_base_exp, fast_target_exp)
        fast_value, fast_base_exp, fast_target_exp = next_value(
            fast_value, fast_base_exp, fast_target_exp)
        if show:
            print(step_number, slow_value, f"{slow_base_exp}+{slow_target_exp}x",
                  fast_value, f"{fast_base_exp}+{fast_target_exp}x")
        if slow_value == fast_value:
            break

    
    coefficient = (slow_target_exp - fast_target_exp) % order
    constant = (fast_base_exp - slow_base_exp) % order

    common_divisor = gcd(coefficient, order)
    if common_divisor == order:                     
        return None
    if constant % common_divisor != 0:              
        return None

    coefficient //= common_divisor
    constant //= common_divisor
    reduced_order = order // common_divisor
    first_solution = constant * pow(coefficient, -1, reduced_order) % reduced_order

    for k in range(common_divisor):                 
        candidate = first_solution + k * reduced_order
        if pow(base, candidate, prime) == target:   
            return candidate
    return None


def solve_dlog(prime , base, target):
    order = find_order(base, prime)
    for start_base_exp in range(1, order):
        for start_target_exp in range (1, order):
            result = pollard_dlog(prime, base, target, order, start_base_exp, start_target_exp)
            
            if result is not None:
                return result
    
    return None


# lab example
print("step slow_value log(slow) fast_value log(fast)")
x = pollard_dlog(107, 10, 64, show = True)
print("\nx = ", x)
print(f"check: 10^x mod 107 = {pow(10, x, 107)}")

# task 2
prime , base, target = 107, 10, 64
print (f"\nlog_{base}({target}) mod {prime} = {solve_dlog(prime, base, target)}")