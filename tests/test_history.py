import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from history import save_password, check_password_reuse

save_password("admin", "Test123")

print(check_password_reuse("admin", "Test123"))