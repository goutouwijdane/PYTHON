groupe_A = {"Python", "C", "SQL", "Git"}
groupe_B = {"Python", "Java", "SQL", "Linux"}

# 1. Compétences communes
print("Compétences communes :", groupe_A.intersection(groupe_B))

# 2. Compétences propres au groupe A
print("Propres au groupe A :", groupe_A.difference(groupe_B))

# 3. Compétences propres au groupe B
print("Propres au groupe B :", groupe_B.difference(groupe_A))

# 4. Toutes les compétences disponibles
print("Toutes les compétences :", groupe_A.union(groupe_B))

# 5. Vérifier si le groupe A possède toutes les compétences du groupe B
print("Le groupe A possède toutes les compétences du groupe B :", groupe_A.issuperset(groupe_B))