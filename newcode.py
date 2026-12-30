
print("================================")
print("       TEAM COLLABORATION")
print("================================")

team_name = input("Enter team name: ")

team_leader=input("Enter team leader name:")
print("KALANGI ABHI RAM IS TEAM LEADER")

members = []

n = int(input("Enter number of team members: "))

for i in range(n):
    name = input("Enter member name: ")
    members.append(name)

print("\n------ TEAM DETAILS ------")
print("Team Name:", team_name)

print("\nTeam Members:")

for member in members:
    print("-", member)

print("\nTotal Members:", len(members))

print("\nTogether We Code, Together We Grow!")
