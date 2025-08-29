from pathlib import Path
package = Path("package_pkg")
package.mkdir(exist_ok=True)
file_path = package / "__init__.py"
file_path
