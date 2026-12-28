import importlib.metadata
packages = [
    "deepeval",
    "langchain_mongodb",
    "transformers",
"sentence-transformers",
    "einops"
    ]
for pkg in packages:
    try:
        version = importlib.metadata.version(pkg)
        print(f"{pkg}=={version}")
    except importlib.metadata.PackageNotFoundError:
        print(f"{pkg} (not installed)")