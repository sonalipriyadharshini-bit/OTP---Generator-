import random

print("🔢 OTP Generator 🔢")

# Ask user for OTP length
length = int(input("Enter OTP length (4-6): "))

if length < 4 or length > 6:
    print("❌ Please enter a length between 4 and 6.")
else:
    otp = ''.join(str(random.randint(0, 9)) for i in range(length))
    
    print("\n✅ Your OTP is:")
    print(otp)
