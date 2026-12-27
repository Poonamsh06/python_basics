# Sets are mutable. We can add new data. refernce will be same.

spice_mix = set()
print(f'Spicemix id is :', id(spice_mix))
spice_mix.add("Ginger")
spice_mix.add("Lemon")

print(f'Spicemix is :', spice_mix)
print(f'Spicemix id is :', id(spice_mix))