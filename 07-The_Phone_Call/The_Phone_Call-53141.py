# Read the phone number from the input file and strip whitespace
with open(
    "07-The_Phone_Call/hyperskill-dataset-117432089.txt",
    "r",
) as file:
    phone_number = int(file.read().strip())

# MAX_32BIT is 2**32, the modulus used for 32-bit wrap-around
MAX_32BIT = 2**32


# is_phone_number_fit checks whether the number fits in an unsigned 32-bit range
def is_phone_number_fit(phone_number: int) -> bool:
    return 0 <= phone_number <= MAX_32BIT - 1


# convert_to_binary returns the binary representation for a non-negative integer
# if given a negative value it adjusts by adding 2**32 to treat it as unsigned
def convert_to_binary(phone_number: int) -> str:
    if phone_number < 0:
        phone_number += 2**32
    if phone_number == 0:
        return "0"
    converted = ""
    while phone_number > 0:
        converted = str(phone_number % 2) + converted
        phone_number //= 2
    return converted


# Subtract MAX_32BIT repeatedly until the number fits, counting overflows
overflows = 0
while not is_phone_number_fit(phone_number):
    overflows += 1
    phone_number -= MAX_32BIT

converted = convert_to_binary(phone_number)

# Debug flag: enable for development logs, disable for submission
DEBUG = False

if DEBUG:
    # developer-facing descriptive header
    print("Overflows, Phone Number in binary")
    # developer-facing detailed line
    print(f"Overflows: {overflows}, Phone Number in binary: {converted}")

# final grader output (required format)
print(f"{overflows},{converted}")
