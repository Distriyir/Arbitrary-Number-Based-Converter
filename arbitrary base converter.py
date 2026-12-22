COMMON_BASES = {
    2 : "01",
    3 : "012",
    4 : "0123",
    5 : "01234",
    6 : "012345",
    7 : "0123456",
    8 : "01234567",
    9 : "012345678",
    10 : "0123456789",
    11 : "0123456789A",
    12 : "0123456789AB",
    13 : "0123456789ABC",
    14 : "0123456789ABCD",
    15 : "0123456789ABCDE",
    16 : "0123456789ABCDEF",
    36 : "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ",
    62 : "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
}
# add bases under 36

# Convert a number into base 10
def to_base_10(input_number: str, input_base: int, alphabet: str = None):
    negative = '-' in input_number
    if input_base == 1: # handles base 1
        return -len(input_number) if negative else len(input_number) 
    
    if alphabet == None and input_base in COMMON_BASES:
        alphabet = COMMON_BASES[input_base]
    elif alphabet == None:
        return "Alphabet is missing"
    
    if input_base != len(alphabet):
        return "Not enough characters in alphabet" if input_base > len(alphabet) else "Too many characters in alphabet"
    
    values = list(range(len(alphabet)))
    num = 0
    input_number = input_number[:0:-1] if negative else input_number[::-1]

    for i in range(len(input_number)):
        num += values[alphabet.index(input_number[i])] * input_base ** i
    return -num if negative else num

# Convert a base 10 number into another base
def from_base_10(input_number: int, output_base: int, alphabet: str = None):
    negative = input_number < 0
    if output_base == 1:
            return '-' + abs(input_number) * '1' if negative else input_number * '1'

    if alphabet == None and output_base in COMMON_BASES:
        alphabet = COMMON_BASES[output_base]
    elif alphabet == None:
        return "Alphabet is missing"

    if output_base != len(alphabet):
        return "Not enough characters in alphabet" if output_base > len(alphabet) else "Too many characters in alphabet"

    num = []
    input_number = abs(input_number)

    max_exponent = 0
    while input_number > output_base ** max_exponent:
        max_exponent += 1
    max_exponent -= 1

    for i in range(max_exponent, -1, -1):
        for j in range(len(alphabet) - 1, -1, -1):
            if input_number >= j * output_base ** i:
                input_number -= j * output_base ** i
                num.insert(0, alphabet[j])
                break

    return '-' + ''.join(num[::-1]) if negative else ''.join(num[::-1])

def arbitrary_base_converter(input_number: str, input_base: int, output_base: int, input_alphabet: str = None, output_alphabet: str = None):
     return from_base_10(to_base_10(input_number, input_base, input_alphabet), output_base, output_alphabet)

input_number = input("What number do you want to convert: ")
input_base = int(input("What base is that number in: "))
output_base = int(input("What base do you want to convert the number into: "))
input_alphabet = input("What alphabet are you using for the input (leave blank if less than 36): ")
output_alphabet = input("What alphabet do you want for the output (leave blank if less than 36): ")
if input_alphabet == '':
    input_alphabet = None
if output_alphabet == '':
    output_alphabet = None
print(arbitrary_base_converter(input_number, input_base, output_base, input_alphabet, output_alphabet))