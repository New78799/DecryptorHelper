from collections import Counter
import RolesParser

RolesParser.load_roles("CustomRoles.cs", get_space=True)
role_bank = RolesParser.roles

cipher = input("Enter your role letters (Example: dcrp): ")
required_counts = Counter(cipher.lower())
filtered_roles = [
    role for role in role_bank
    if all(role.lower().count(char) >= count for char, count in required_counts.items())
]
print(f"Matches: {", ".join(filtered_roles)}.")