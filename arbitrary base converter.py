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
    if input_base == 1: # handles base 1
            return len(input_number)
    
    if alphabet == None and input_base in COMMON_BASES.keys():
        alphabet = COMMON_BASES[input_base]
    else:
        return "Alphabet is missing"
    
    if input_base != len(alphabet):
        return "Not enough characters in alphabet" if input_base > len(alphabet) else "Too many characters in alphabet"
    
    values = list(range(len(alphabet)))
    num = 0
    negative = '-' in input_number
    input_number = input_number[:0:-1] if negative else input_number[::-1]

    for i in range(len(input_number)):
        num += values[alphabet.index(input_number[i])] * input_base ** i
    return -num if negative else num

'''
n = "ABCD"
#b, a = 1, "1"
b, a = 36, COMMON_BASES[36]

print(to_base_10(n,b,a))
'''

def from_base_10(input_number: int, output_base: int, alphabet: str = None):
     pass