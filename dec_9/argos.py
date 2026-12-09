
import argostranslate.package

# Update available language packages
argostranslate.package.update_package_index()

# Get available packages
available_packages = argostranslate.package.get_available_packages()

# Find English to Tamil package
package = next(
    (p for p in available_packages
     if p.from_code == "en" and p.to_code == "ta"),
    None
)

if package:
    # Download and install package
    download_path = package.download()
    argostranslate.package.install_from_path(download_path)
    print("English to Tamil model installed successfully!")
else:
    print("English to Tamil model not available.")
