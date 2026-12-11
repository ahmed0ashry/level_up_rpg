print("========================")
print("      LEVEL UP RPG")
print("========================")

name = input("Enter your name: ")

xp = 0
level = 1

print("\nWelcome,", name)
print("Your current level:", level)
print("Your XP:", xp)

print("\n===== DAILY MISSIONS =====")
print("1. Study Python")
print("2. Learn Russian")
print("3. Finish school homework")

choice = input("\nChoose your mission (1-3): ")

if choice == "1":
    xp = xp + 10
    print("Python mission completed!")

elif choice == "2":
    xp = xp + 10
    print("Russian mission completed!")

elif choice == "3":
    xp = xp + 10
    print("Homework mission completed!")

else:
    print("Invalid mission!")

if xp >= 10:
    level = level + 1

print("\n===== YOUR PROFILE =====")
print("Player:", name)
print("Level:", level)
print("XP:", xp)

print("\nKeep leveling up!")
