import base64

def get_b64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

logo = get_b64(r"C:\Users\lucas\.gemini\antigravity\scratch\hazel-links\assets\logo-hazel.png")
assinatura = get_b64(r"C:\Users\lucas\.gemini\antigravity\scratch\hazel-links\assets\assinatura-hazel.png")

with open(r"C:\Users\lucas\.gemini\antigravity\scratch\hazel-links\b64_assets.txt", "w") as f:
    f.write(f"LOGO:data:image/png;base64,{logo}\n")
    f.write(f"ASSINATURA:data:image/png;base64,{assinatura}\n")
