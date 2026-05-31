import os
import shutil
from pathlib import Path

def main():
    autorun_path = shutil.which("autorun")

    if autorun_path:
        scripts_dir = str(Path(autorun_path).parent)
    else:
        print("Could not locate autorun executable.")
        return

    current_path = os.environ.get("PATH", "")

    if scripts_dir.lower() in current_path.lower():
        print("PATH already configured.")
        print(f"Location: {scripts_dir}")
        return

    import winreg

    try:
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Environment",
            0,
            winreg.KEY_READ | winreg.KEY_WRITE
        )

        old_path, _ = winreg.QueryValueEx(key, "Path")

        if scripts_dir.lower() not in old_path.lower():
            new_path = old_path + ";" + scripts_dir

            winreg.SetValueEx(
                key,
                "Path",
                0,
                winreg.REG_EXPAND_SZ,
                new_path
            )

        winreg.CloseKey(key)

        print("PATH updated successfully.")
        print(f"Added: {scripts_dir}")
        print("Restart your terminal.")

    except Exception as e:
        print("Setup failed:")
        print(e)