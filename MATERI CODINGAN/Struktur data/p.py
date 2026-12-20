kejadian = [
    "Dibully oleh Bayu",
    "Dibully oleh Alfan"
]

print("Data awal:", kejadian)

# 1. append()
kejadian.append("Melapor ke YHT")
print("\nappend():", kejadian)

# 2. extend()
kejadian.extend(["Bertemu Bpk Lutfi", "Membuat laporan"])
print("extend():", kejadian)

# 3. insert()
kejadian.insert(0, "Hari Sabtu")
print("insert():", kejadian)

# 4. remove()
kejadian.remove("Membuat laporan")
print("remove():", kejadian)

# 5. pop()
data_pop = kejadian.pop()
print("pop():", data_pop)
print("Setelah pop:", kejadian)

# 6. copy()
salinan = kejadian.copy()
print("copy():", salinan)

# 7. index()
print("index() Hari Sabtu:", kejadian.index("Hari Sabtu"))

# 8. count()
kejadian.append("Dibully oleh Bayu")
print("count() Dibully oleh Bayu:", kejadian.count("Dibully oleh Bayu"))

# 9. sort()
kejadian.sort()
print("sort():", kejadian)

# 10. reverse()
kejadian.reverse()
print("reverse():", kejadian)

# 11. clear()
salinan.clear()
print("clear():", salinan)