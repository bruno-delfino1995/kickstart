from pyinfra.operations import brew

brew.packages(
    name="Install Fish",
    packages=["fish"],
)

brew.packages(
    name="Install shell prompt",
    packages=["starship"],
)
