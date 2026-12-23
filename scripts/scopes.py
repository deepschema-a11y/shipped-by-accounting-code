"""scopes.py - flags granted permissions that are broad."""
BROAD = ("readwrite.all", ".full", "full_access", "admin", "*",
         "https://mail.google.com/", "files.readwrite")

def broad(scopes):
    return sorted(s for s in scopes
                  if any(b == s.lower() or (b != "*" and b in s.lower()) for b in BROAD))

if __name__ == "__main__":
    print(broad(["Mail.Read", "Files.ReadWrite.All", "User.Read"]))
