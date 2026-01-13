#different type of bitwise operator

# complement operator (~)

# 12 -> 00001100
# ~12 ->11110011
# Invert all bits (flip 0 ↔ 1): -> 00001100
# Add 1 to the result: -> 00001101

complement = ~12
print(complement) # -13

#bitwise and(&)

#bitwise or(|)

#bitwise xor(^)

bitwiseXOR = (13 ^ 12)
print(bitwiseXOR) # 1

#lef shift 

leftShift = 10 << 2
# step 1 - 10 -> 1010.0000
#step 2 -> 10 -> 101000.00 = 40

print(leftShift) # 40


#right shift 

rightShift = 10 >> 2
# step 1 - 10 -> 1010.0000
#step 2 -> 10 -> 10.1000 = 2
print(rightShift) # 2